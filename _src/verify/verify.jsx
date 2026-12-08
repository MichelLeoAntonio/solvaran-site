import React, { useState, useRef, useEffect } from 'react';
import { createRoot } from 'react-dom/client';
import jsQR from 'jsqr';
import { Emblem, byId } from './emblem.jsx';
import { HERO_BG, HERO_BG_M } from './herobg.js';

/*
  Solvaran Verification Center, solvaran.com/verify
  The public achievement registry is not live yet. This page never shows a record as real:
  a well-formed reference returns "cannot be confirmed yet", and everything else is labelled as a specimen.
  When the registry endpoint exists, replace lookup() with a call to it; nothing else needs to change.
*/
const REGISTRY_LIVE = false;
const DIR = 'hallmark';
const ALPHA = '[2-9A-HJ-NP-Z]';
const RX = new RegExp(`^SV-${ALPHA}{4}-${ALPHA}{4}$`);
const FIND = new RegExp(`SV[-\\s]?(${ALPHA}{4})[-\\s]?(${ALPHA}{4})`, 'i');

export function normalize(raw) {
  let s = String(raw || '').trim().toUpperCase().replace(/^HTTPS?:\/\/[^/]+\/VERIFY\//, '').replace(/[\s_.\-–—/]/g, '');
  if (s.startsWith('SV')) s = s.slice(2);
  return s.length === 8 ? `SV-${s.slice(0, 4)}-${s.slice(4)}` : 'SV-' + s;
}
function lookup(raw) {
  const ref = normalize(raw);
  if (!String(raw || '').trim()) return { kind: 'empty', ref: '' };
  if (!RX.test(ref)) {
    if (/[01IO]/.test(ref.slice(3))) return { kind: 'format', ref, why: 'References never use 0, 1, I or O, so they cannot be misread.' };
    return { kind: 'format', ref, why: 'A reference looks like SV-7K2Q-9HFD: SV, then two groups of four letters and digits.' };
  }
  return { kind: 'notlive', ref };
}
function verdict(res) {
  if (res.kind === 'empty') return ['warn', 'Enter a reference first.', 'It is printed on the badge, card or certificate, and looks like SV-7K2Q-9HFD.'];
  if (res.kind === 'format') return ['warn', 'That is not a valid reference.', res.why];
  if (res.kind === 'noqr') return ['warn', res.title, res.why];
  return ['na', 'Cannot be confirmed yet.', 'The public registry is not live, so no achievement can be confirmed today. Do not rely on a badge or certificate that claims to be verified by Solvaran until it resolves here.'];
}

const Logo = ({ s = 26 }) => <svg width={s} height={s} viewBox="0 0 64 64" aria-hidden="true"><path fill="#FF5500" d="M21 3 H60 L52 18 H31 L28 24 H47 L28 61 H4 L12 46 H33 L36 40 H17 Z" /></svg>;
const Eb = ({ children }) => <div className="ebp"><svg width="11" height="8" viewBox="0 0 30 20" aria-hidden="true"><polygon points="10.6,0 30,0 19.4,20 0,20" fill="#FF5500" /></svg><span>{children}</span></div>;
const Sd = ({ k }) => <i className={'sd ' + k} aria-hidden="true" />;
const DotBand = () => <div className="band" aria-hidden="true"><div /></div>;

/* ---------- QR reading, entirely in the browser ---------- */
function decode(source, w, h) {
  const max = 1600, s = Math.min(1, max / Math.max(w, h));
  const W = Math.max(1, Math.round(w * s)), H = Math.max(1, Math.round(h * s));
  const c = document.createElement('canvas'); c.width = W; c.height = H;
  const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(source, 0, 0, W, H);
  const d = x.getImageData(0, 0, W, H);
  const q = jsQR(d.data, W, H, { inversionAttempts: 'attemptBoth' });
  return q ? q.data : null;
}
function fromQr(text) {
  if (text == null) return { kind: 'noqr', ref: '', title: 'No QR code found.', why: 'Try a sharper or larger image, or type the reference printed next to the code.' };
  const m = FIND.exec(String(text).toUpperCase());
  if (!m) return { kind: 'noqr', ref: '', title: 'This QR code has no Solvaran reference.', why: 'Solvaran codes carry only a reference such as SV-7K2Q-9HFD. Anything else is not a Solvaran achievement.' };
  return lookup(`SV-${m[1]}-${m[2]}`);
}
function readFile(file) {
  return new Promise(resolve => {
    if (!/^image\/(png|jpeg)$/.test(file.type)) { resolve({ kind: 'noqr', ref: '', title: 'That file type is not supported.', why: 'Use a PNG or JPEG image of the badge, card or certificate.' }); return; }
    const url = URL.createObjectURL(file), img = new Image();
    img.onload = () => { let r; try { r = fromQr(decode(img, img.naturalWidth, img.naturalHeight)); } catch (e) { r = fromQr(null); } URL.revokeObjectURL(url); resolve(r); };
    img.onerror = () => { URL.revokeObjectURL(url); resolve({ kind: 'noqr', ref: '', title: 'That image could not be opened.', why: 'Use a PNG or JPEG image of the badge, card or certificate.' }); };
    img.src = url;
  });
}

/* ---------- record window ---------- */
function RecordWindow({ res, example }) {
  if (example) {
    const rows = [
      ['Record', <><Sd k="on" />Authentic</>, 'Found in the registry'],
      ['Live monitoring', <><Sd k="on" />Active</>, 'Evaluated recently'],
      ['Milestone', '100,000 verified outcomes', ''],
      ['Achieved', 'The date it was earned', ''],
      ['Scope', 'What the company chose to publish', ''],
      ['Provenance', 'Solvaran Cloud', 'Independently verified'],
    ];
    return (
      <div className="win">
        <div className="wh"><Sd k="hist" /><span>Specimen layout</span><span className="wr mn cap spec">Not a real record</span></div>
        <div className="wid">
          <Emblem a={byId('excellence')} dir={DIR} theme="dark" size={72} title="Specimen emblem" />
          <div><b>Outcome Excellence</b><span>Company name appears here</span></div>
        </div>
        <div className="wrows">{rows.map(([k, v, n]) => <div className="wrow" key={k}><span>{k}</span><span>{v}</span><span>{n}</span></div>)}</div>
      </div>
    );
  }
  const head = res.kind === 'notlive' ? ['na', 'Registry not live yet'] : res.kind === 'noqr' ? ['warn', 'Nothing to check'] : ['warn', 'Reference not recognised'];
  const body = res.kind === 'notlive' ? 'Well formed, but the registry cannot answer yet.' : res.kind === 'noqr' ? 'No reference was read from the image.' : res.kind === 'empty' ? 'No reference entered.' : 'Not a reference format.';
  return (
    <div className="win">
      <div className="wh"><Sd k={head[0]} /><span>{head[1]}</span>{res.ref ? <span className="wr mn">{res.ref}</span> : null}</div>
      <div className="wempty">{res.ref ? <span className="mn">{res.ref}</span> : null}<p>{body}</p></div>
      {res.kind === 'notlive' ? (
        <div className="wrows">
          <div className="wrow"><span>Record</span><span><Sd k="na" />Unknown</span><span>Registry not live</span></div>
          <div className="wrow"><span>Live monitoring</span><span><Sd k="na" />Unknown</span><span>Nothing published</span></div>
        </div>
      ) : null}
    </div>
  );
}

/* ---------- camera, phones only ---------- */
function Camera({ onResult }) {
  const [on, setOn] = useState(false);
  const [err, setErr] = useState('');
  const video = useRef(null), stream = useRef(null), raf = useRef(0), last = useRef(0);
  function stop() { cancelAnimationFrame(raf.current); if (stream.current) stream.current.getTracks().forEach(t => t.stop()); stream.current = null; setOn(false); }
  useEffect(() => stop, []);
  async function start() {
    setErr('');
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) { setErr('This browser cannot use the camera here. Upload a photo instead.'); return; }
    try {
      const s = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'environment' }, audio: false });
      stream.current = s; setOn(true);
      const v = video.current; v.srcObject = s; v.setAttribute('playsinline', ''); await v.play();
      const tick = t => {
        if (!stream.current) return;
        if (t - last.current > 180 && v.videoWidth) {
          last.current = t;
          let text = null; try { text = decode(v, v.videoWidth, v.videoHeight); } catch (e) { text = null; }
          if (text != null) { stop(); onResult(fromQr(text)); return; }
        }
        raf.current = requestAnimationFrame(tick);
      };
      raf.current = requestAnimationFrame(tick);
    } catch (e) { stop(); setErr('The camera was not allowed or is not available. Upload a photo instead.'); }
  }
  return (
    <div className="split">
      <div className="well vf">
        <video ref={video} className={'cam' + (on ? ' on' : '')} muted playsInline aria-label="Camera preview" />
        <i className="k c1" /><i className="k c2" /><i className="k c3" /><i className="k c4" />
        {on ? null : <p>The camera starts only when you ask.</p>}
      </div>
      <div className="side">
        <p>The code carries only the reference. The answer comes from the registry.</p>
        {on ? <button type="button" className="bs" onClick={stop}>Stop camera</button> : <button type="button" className="bp" onClick={start}>Use camera</button>}
        <p className="whint" role={err ? 'alert' : undefined}>{err || 'Video stays on this device.'}</p>
      </div>
    </div>
  );
}

/* ---------- the page ---------- */
const NAV = [['Product', '/post-fix-verification/'], ['Solutions', '/solutions/'], ['Developers', '/developers/'], ['Resources', '/developers/'], ['Cloud', '/#cloud']];
const FOOT = [
  ['Product', [['Post-Fix Verification', '/post-fix-verification/'], ['Outcome Contracts', '/contracts/'], ['Verified Recovery', '/recovery/'], ['Historical Impact', '/impact/'], ['Outcome Graph', '/graph/'], ['Assurance', '/assurance/']]],
  ['Solutions', [['AI credits', '/solutions/'], ['Subscriptions', '/solutions/'], ['Digital fulfilment', '/solutions/'], ['Agent execution', '/solutions/']]],
  ['Developers', [['Documentation', 'https://docs.solvaran.com/'], ['CLI', '/developers/'], ['TypeScript SDK', '/developers/'], ['MCP tools', '/developers/'], ['Packs', '/contracts/']]],
  ['Company', [['About', '#'], ['Changelog', '#'], ['Product principles', '#'], ['Careers', '#'], ['Contact', '/contact/']]],
  ['Legal', [['Privacy', '/privacy/'], ['Terms', '/terms/'], ['Responsible disclosure', '/disclosure/']]],
];
function initialRef() {
  const m = /^\/verify\/([^/?#]+)/i.exec(location.pathname);
  const q = new URLSearchParams(location.search).get('ref');
  const v = m ? decodeURIComponent(m[1]) : q || '';
  return v.trim();
}

function VerifyCenter() {
  const first = useRef(initialRef());
  const [tab, setTab] = useState('scan');
  const [busyAt, setBusyAt] = useState('');
  const [val, setVal] = useState(first.current ? normalize(first.current) : '');
  const [busy, setBusy] = useState('');
  const [res, setRes] = useState(() => (first.current ? lookup(first.current) : null));
  const [file, setFile] = useState('');
  const [arrive, setArrive] = useState(first.current ? 'Opened from a link to this reference.' : '');
  const timer = useRef(null), waysRef = useRef(null), resRef = useRef(null), root = useRef(null);
  const [narrow, setNarrow] = useState(() => innerWidth < 760);
  const example = !res;

  useEffect(() => {
    const el = root.current;
    const ro = new ResizeObserver(() => setNarrow(el.clientWidth < 760)); ro.observe(el);
    if (!document.querySelector('script[src="/assets/menu/menu.js"]')) { const s = document.createElement('script'); s.src = '/assets/menu/menu.js'; document.body.appendChild(s); }
    if (first.current && resRef.current) setTimeout(() => resRef.current.scrollIntoView({ block: 'start' }), 60);
    return () => { ro.disconnect(); clearTimeout(timer.current); };
  }, []);

  function show(next, how, at, from) {
    clearTimeout(timer.current); setArrive(from || ''); setBusyAt(at); setBusy(how || 'Checking the registry');
    timer.current = setTimeout(() => {
      setBusy(''); setRes(next);
      if (next.ref && next.kind === 'notlive') history.replaceState(null, '', `/verify/${next.ref}/`);
      else if (location.pathname !== '/verify/') history.replaceState(null, '', '/verify/');
      if (resRef.current) resRef.current.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }, 450);
  }
  async function onFile(f) {
    if (!f) return;
    setFile(f.name); setBusyAt('ways'); setBusy('Reading the QR code in your browser');
    const r = await readFile(f);
    if (r.ref) setVal(r.ref);
    show(r, 'Code read. Checking the registry', 'ways', r.ref ? `Read from ${f.name}` : '');
  }

  const [vk, vt, vd] = example ? ['hist', 'Specimen. Not a real record.', 'This is the layout a registry answer will use. Solvaran has not published any achievement records yet.'] : verdict(res);
  const tabs = narrow ? [['scan', 'Scan'], ['upload', 'Upload'], ['badge', 'Badge']] : [['upload', 'Upload a file'], ['badge', 'Embedded badge']];
  const tabNow = !narrow && tab === 'scan' ? 'upload' : tab;

  return (
    <div className={'sv' + (narrow ? ' nw' : '')} ref={root}>
      <section className="svHero" aria-label="Verification Center">
        <div className="rise bgw"><svg className="bgimg" viewBox={narrow ? '0 0 390 832' : '0 0 1440 1070'} preserveAspectRatio="xMidYMid slice" aria-hidden="true" dangerouslySetInnerHTML={{ __html: narrow ? HERO_BG_M : HERO_BG }} /></div>
        <header className="svnav">
          <a href="/" aria-label="Solvaran home" className="brand"><Logo /><span>Solvaran</span></a>
          {narrow ? null : <nav aria-label="Primary" className="navL">{NAV.map(([l, h]) => <a key={l} className="nl" href={h}>{l}</a>)}</nav>}
          <div className="navR"><a className="nl" href="#signin">Sign in</a>{narrow ? <button type="button" className="menuB" aria-label="Open menu" aria-expanded="false"><svg width="16" height="12" viewBox="0 0 16 12" aria-hidden="true"><path d="M0 1h16M0 6h16M0 11h16" stroke="currentColor" strokeWidth="1.5" /></svg></button> : <a className="bp sm" href="/contact/">Request access</a>}</div>
        </header>
        <div className="heroIn">
          <div className="hx-in d1"><Eb>Verification Center</Eb></div>
          <h1 className="h1x hx-in d2">Check any badge,<br /><span>against the registry.</span></h1>
          <p className="lede hx-in d3">Enter a reference from a badge, card or certificate. No account, no payment.</p>
          <div className="ctas hx-in d4"><button type="button" className="bp" onClick={() => { const el = document.getElementById('svRef'); if (el) el.focus(); }}>Verify a reference {narrow ? null : <span aria-hidden="true">→</span>}</button><button type="button" className="bs" onClick={() => { if (waysRef.current) waysRef.current.scrollIntoView({ behavior: 'smooth', block: 'start' }); }}>{narrow ? 'Scan or upload instead' : 'Upload a card instead'}</button></div>
          <div className="hwin win hx-in d4">
            <div className="wh"><Sd k="or" /><span>Registry lookup</span><span className="wr mn cap">Public</span></div>
            <form className="hform" onSubmit={e => { e.preventDefault(); show(lookup(val), null, 'hero'); }}>
              <label htmlFor="svRef" className="sr">Achievement reference</label>
              <input id="svRef" className="mn" value={val} placeholder="SV-7K2Q-9HFD" autoComplete="off" autoCapitalize="characters" spellCheck="false" maxLength={60} onChange={e => setVal(e.target.value)} />
              <button type="submit" className="bp">Verify</button>
            </form>
            <div className="wrows hrows">
              <div className="wrow"><span>Registry</span><span>Opening soon</span><span className="mn cap">Not live</span></div>
              <div className="wrow"><span>Account</span><span>Not required</span><span className="mn cap">Free</span></div>
              <div className="wrow"><span>Images</span><span>Read on this device</span><span className="mn cap">Private</span></div>
            </div>
            {busy && busyAt === 'hero' ? <div className="wbusy" role="status"><Sd k="hist" />{busy}…</div> : null}
          </div>
        </div>
      </section>

      <section className="vsec" ref={resRef}>
        <div className="wrap">
          <div className="secHead">
            <Eb>{example ? 'Specimen' : 'Result'}</Eb>
            <h2 className="h2v">{example ? <>What a check will return.<br /><span className="g">One record, read from the registry.</span></> : res.ref ? <>The registry’s answer.<br /><span className="g mn2">{res.ref}</span></> : <>The registry’s answer.<br /><span className="g">Nothing to look up yet.</span></>}</h2>
          </div>
          {arrive && !example ? <div className="arrive">{arrive}</div> : null}
          <div className="ycard result" aria-live="polite">
            <DotBand />
            <div className="ywin"><RecordWindow res={res} example={example} /></div>
            <div className="yfoot">
              <div><div className="ytitle"><Sd k={vk} />{vt}</div><div className="ydesc">{vd}</div></div>
              {!example && res.kind === 'notlive' ? <div className="yact"><a className="bs" href="/contact/">Ask to be told when it opens</a></div> : null}
            </div>
          </div>
        </div>
      </section>

      <section className="vsec" ref={waysRef}>
        <div className="wrap">
          <div className="secHead"><Eb>Other ways to check</Eb><h2 className="h2v">No reference to hand?<br /><span className="g">{narrow ? 'Scan it, upload it or click it.' : 'Upload it or click it.'}</span></h2></div>
          <div className="ycard">
            <DotBand />
            <div className="ywin">
              <div className="win lookup">
                <div className="wh"><Sd k="or" /><span>Find the reference</span><span className="wr">Read in your browser</span></div>
                <div className="wtabs" role="tablist" aria-label="How to check">
                  {tabs.map(([id, l]) => <button key={id} type="button" role="tab" id={'svt-' + id} aria-selected={tabNow === id} aria-controls="sv-panel" className={tabNow === id ? 'on' : ''} onClick={() => setTab(id)}>{l}</button>)}
                </div>
                <div className="wbody" id="sv-panel" role="tabpanel" aria-labelledby={'svt-' + tabNow}>
                  {tabNow === 'scan' ? <Camera onResult={r => { if (r.ref) setVal(r.ref); show(r, 'Code found. Checking the registry', 'ways', r.ref ? 'Read with your camera' : ''); }} /> : null}
                  {tabNow === 'upload' ? (
                    <div className="split">
                      <label className="well drop" htmlFor="svFile" onDragOver={e => e.preventDefault()} onDrop={e => { e.preventDefault(); onFile(e.dataTransfer.files[0]); }}>
                        <b>{narrow ? 'Choose a photo of the code' : 'Drop a card or certificate'}</b><span>PNG or JPEG{narrow ? '' : ', or choose a file'}</span>{file ? <span className="mn fname">{file}</span> : null}
                      </label>
                      <input id="svFile" type="file" accept="image/png,image/jpeg" className="sr" onChange={e => { onFile(e.target.files[0]); e.target.value = ''; }} />
                      <div className="side">
                        <p>Read in your browser, then discarded. Nothing is uploaded, and the image is never treated as proof.</p>
                        <label htmlFor="svFile" className="bs" role="button" tabIndex={0} onKeyDown={e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); document.getElementById('svFile').click(); } }}>Choose a file</label>
                      </div>
                    </div>
                  ) : null}
                  {tabNow === 'badge' ? (
                    <div className="badgeTab">
                      <div className="win wmini linkWin">
                        <div className="wh"><Sd k="or" /><span>Badge link</span></div>
                        <div className="wrows"><div className="wrow two"><span>Opens</span><span className="mn">solvaran.com/verify/SV-····-····</span></div></div>
                      </div>
                      <p>Every embedded badge links to its own record here. Clicking one opens this page with its reference already checked.</p>
                    </div>
                  ) : null}
                </div>
                {busy && busyAt === 'ways' ? <div className="wbusy" role="status"><Sd k="hist" />{busy}…</div> : null}
              </div>
            </div>
            <div className="yfoot"><div><div className="ytitle">The image is never the proof</div><div className="ydesc">Only the reference is read from it. The answer always comes from the registry.</div></div></div>
          </div>
        </div>
      </section>

      <section className="vsec tight">
        <div className="wrap">
          <div className="secHead"><Eb>How it works</Eb><h2 className="h2v">The badge carries a reference.<br /><span className="g">The registry gives the answer.</span></h2></div>
          <div className="tiles">
            <div className="ycard tile3"><DotBand /><div className="tfo"><div className="wmini win"><div className="wh"><Sd k="on" /><span>Sign-in</span><span className="wr">Not required</span></div></div></div><div className="ttxt"><div className="ytitle">No account, no payment</div><div className="ydesc">Anyone can check any reference, as often as they like.</div></div></div>
            <div className="ycard tile3"><DotBand /><div className="tfo"><div className="wmini win"><div className="wrows"><div className="wrow diff two"><span>Card</span><span>1,000,000</span></div><div className="wrow two"><span>Registry</span><span>100,000</span></div></div></div></div><div className="ttxt"><div className="ytitle">The registry decides</div><div className="ydesc">Cards and images only carry a reference. They are never proof.</div></div></div>
            <div className="ycard tile3"><DotBand /><div className="tfo"><Emblem a={byId('excellence')} dir={DIR} theme="dark" size={84} /></div><div className="ttxt"><div className="ytitle">Only what was published</div><div className="ydesc">A record shows the milestone and scope the company chose to share.</div></div></div>
          </div>
        </div>
      </section>

      <footer className="sfoot">
        <div className="wrap"><div className="fbox">
          <div className="fline" />
          <div className="fgrid">
            <div className="fbrand"><a href="/" className="brand"><Logo /><span>Solvaran</span></a><p>Business outcome infrastructure. Evidence before assertion.</p><div className="fbtns"><a href="https://docs.solvaran.com/" className="fb1">Read the docs</a><a href="#" className="fb2">Synthetic demo</a></div></div>
            <nav aria-label="Footer" className="fnav">
              {FOOT.map(([h, ls]) => (
                <div key={h}><div className="fh">{h}</div><ul>{ls.map(([l, href]) => <li key={l}><a href={href} className="fl">{l}</a></li>)}</ul></div>
              ))}
            </nav>
          </div>
          <div className="fbar2"><span>© 2026 Solvaran</span><i /><span>Private alpha</span><i /><span>The achievement registry is not live yet</span><span className="fr">Time is explicit. Unknown is an answer.</span></div>
        </div></div>
      </footer>
    </div>
  );
}

if (REGISTRY_LIVE) throw new Error('Wire lookup() to the registry before setting REGISTRY_LIVE.');
createRoot(document.getElementById('root')).render(<VerifyCenter />);
