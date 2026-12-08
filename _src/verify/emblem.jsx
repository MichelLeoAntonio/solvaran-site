import React, { useId } from 'react';

/* ---------- Brand constants (from the Brand & Product UI Foundation canvas) ---------- */
export const OR = '#FF5500';
export const S_D = 'M21 3H60L52 18H31L28 24H47L28 61H4L12 46H33L36 40H17Z';
const S_PTS = [[21,3],[60,3],[52,18],[31,18],[28,24],[47,24],[28,61],[4,61],[12,46],[33,46],[36,40],[17,40]];
export const FONT = "'Hanken Grotesk','General Sans',system-ui,sans-serif";
export const MONO = "'JetBrains Mono',ui-monospace,monospace";

export const THEMES = {
  dark:  { bg:'#0B0B0D', surf:'#141518', card:'#111214', line:'rgba(245,245,240,.10)', ink:'#F5F5F0', ink2:'#B4B4AC', ink3:'#94948C', warn:'#FF8A4C', g:'#6E6E68', pill:'#111214', pillLine:'#2A2F36', pillInk:'#C9C9C1', dot:'#F5F5F0' },
  light: { bg:'#FFFFFF', surf:'#F5F5F0', card:'#FFFFFF', line:'rgba(11,11,13,.11)', ink:'#0B0B0D', ink2:'#3A3B3F', ink3:'#66665F', warn:'#B83D00', g:'#8A8A83', pill:'#F5F5F0', pillLine:'#DADAD3', pillInk:'#3A3B3F', dot:'#0B0B0D' },
};

/* Metals are confined to the emblem. They are desaturated so orange keeps the meaning. */
export const METALS = {
  bronze:   { name:'Refined bronze',    hi:'#E9C3A0', mid:'#B7825A', lo:'#6E452A', deep:'#3A2416', ink:'#2B1A0F' },
  silver:   { name:'Premium silver',    hi:'#F4F4F1', mid:'#BDBEBA', lo:'#7A7C79', deep:'#3E403F', ink:'#1F2021' },
  gold:     { name:'Elegant gold',      hi:'#F3DFA6', mid:'#CDA95C', lo:'#86662A', deep:'#43320F', ink:'#2A1F0A' },
  platinum: { name:'Exclusive platinum',hi:'#FCFCFA', mid:'#DCDCD7', lo:'#9C9D99', deep:'#4E4F51', ink:'#141518' },
  graphite: { name:'Graphite',          hi:'#666A72', mid:'#3B3E44', lo:'#25272C', deep:'#141518', ink:'#F5F5F0' },
  muted:    { name:'Inactive',          hi:'#8E8E8A', mid:'#5E5F5D', lo:'#3D3E3D', deep:'#232425', ink:'#C9C9C1' },
};

export const TIERS = [
  { id:'pioneer',      kind:'tier', name:'Outcome Pioneer',      n:1e3, exp:3, metal:'bronze',   box:[10,10,90,90], ch:[19,0,19,0],  bevel:0, markH:34, markY:44, tickY:70,
    geometry:'Two-cut plate. The cuts follow the slant of the Solvaran mark.', engraving:'One engraved keyline.', detail:'Three magnitude marks.', material:'Flat refined bronze.' },
  { id:'professional', kind:'tier', name:'Outcome Professional', n:1e4, exp:4, metal:'silver',   box:[10,10,90,90], ch:[19,7,19,7],  bevel:4, markH:31, markY:44, tickY:70,
    geometry:'Four cuts, long and short, still leaning with the mark.', engraving:'Bevelled edge, lit from the upper left.', detail:'Four magnitude marks.', material:'Premium silver.' },
  { id:'excellence',   kind:'tier', name:'Outcome Excellence',   n:1e5, exp:5, metal:'gold',     box:[10,10,90,90], ch:[21,21,21,21],bevel:5, markH:29, markY:43, tickY:69,
    geometry:'Even octagon: the plate settles and becomes symmetric.', engraving:'Bevel plus an engraved dot dome on the face.', detail:'Five magnitude marks.', material:'Elegant gold.' },
  { id:'elite',        kind:'tier', name:'Outcome Elite',        n:1e6, exp:6, metal:'platinum', box:[17,17,83,83], ch:[17,17,17,17],bevel:4, markH:23, markY:44, tickY:66,
    bezel:{ box:[5,5,95,95], ch:[25,25,25,25] },
    geometry:'The octagon is set in a dark bezel with a milled edge.', engraving:'Bevel, dot dome and milling.', detail:'Six magnitude marks. The mark is inlaid in Solvaran orange.', material:'Exclusive platinum with an orange inlay.' },
];

const FAM = { kind:'family', metal:'graphite', box:[10,10,90,90], ch:[19,7,19,7], bevel:4 };
export const FAMILIES = [
  { ...FAM, id:'first',      name:'First Verified Outcome', glyph:'first',    n:1,   desc:'The first outcome Solvaran verifies for a workspace.' },
  { ...FAM, id:'a30',        name:'Continuous Assurance',   glyph:'assure', days:30,  fill:1,  n:30,  desc:'30 days with every monitored contract under verification.' },
  { ...FAM, id:'a90',        name:'Continuous Assurance',   glyph:'assure', days:90,  fill:3,  n:90,  desc:'90 days, unbroken.' },
  { ...FAM, id:'a365',       name:'Continuous Assurance',   glyph:'assure', days:365, fill:12, n:365, desc:'A full year, unbroken.' },
  { ...FAM, id:'recovery',   name:'Verified Recovery',      glyph:'recovery', n:25,   desc:'Recoveries a person approved and Solvaran re-observed as resolved.' },
  { ...FAM, id:'resolution', name:'Verified Resolution',    glyph:'resolution', n:50, desc:'Incidents closed with a verified outcome after the fix.' },
  { ...FAM, id:'contract',   name:'Contract Architect',     glyph:'contract', n:12,   desc:'Outcome contracts authored and running in production.' },
  { ...FAM, id:'agent',      name:'Agent Guardian',         glyph:'agent',    n:5000, desc:'Agent actions whose business outcome was verified.' },
  { ...FAM, id:'founding',   name:'Founding Member',        glyph:'founding', n:42,   desc:'Joined Solvaran in its founding cohort.' },
];
export const ALL = [...TIERS, ...FAMILIES];
export const byId = id => ALL.find(a => a.id === id) || TIERS[2];

/* ---------- number and copy helpers ---------- */
export const fmt = n => Math.round(Number(n) || 0).toLocaleString('en-US');
export function short(n) {
  n = Number(n) || 0;
  if (n >= 1e6) return (n / 1e6).toFixed(n % 1e6 === 0 ? 0 : 1).replace(/\.0$/, '') + 'M';
  if (n >= 1e3) return (n / 1e3).toFixed(n % 1e3 === 0 || n >= 1e5 ? 0 : 1).replace(/\.0$/, '') + 'K';
  return String(Math.round(n));
}
export function copyFor(a, n) {
  if (a.kind === 'tier') return { title:a.name, line:`${fmt(n)} verified outcomes`, short:`${short(n)} verified outcomes`, mini:`${short(n)} verified`, big:fmt(n), unit:'verified outcomes' };
  switch (a.glyph) {
    case 'first':      return { title:a.name, line:'First outcome verified', short:'First outcome verified', mini:'First verified', big:'First', unit:'verified outcome' };
    case 'assure':     return { title:`${a.name} · ${a.days} days`, line:`${a.days} days of continuous verification`, short:`${a.days} days continuous`, mini:`${a.days}-day assurance`, big:`${a.days} days`, unit:'continuous verification' };
    case 'recovery':   return { title:a.name, line:`${fmt(n)} recoveries verified`, short:`${short(n)} recoveries verified`, mini:`${short(n)} recoveries`, big:fmt(n), unit:'recoveries verified' };
    case 'resolution': return { title:a.name, line:`${fmt(n)} resolutions verified`, short:`${short(n)} resolutions verified`, mini:`${short(n)} resolutions`, big:fmt(n), unit:'resolutions verified' };
    case 'contract':   return { title:a.name, line:`${fmt(n)} contracts in production`, short:`${short(n)} contracts in production`, mini:`${short(n)} contracts`, big:fmt(n), unit:'contracts in production' };
    case 'agent':      return { title:a.name, line:`${fmt(n)} agent actions verified`, short:`${short(n)} agent actions verified`, mini:`${short(n)} agent actions`, big:fmt(n), unit:'agent actions verified' };
    case 'founding':   return { title:a.name, line:`Founding member No. ${String(Math.round(n)).padStart(3,'0')}`, short:`Founding No. ${String(Math.round(n)).padStart(3,'0')}`, mini:`No. ${String(Math.round(n)).padStart(3,'0')}`, big:`No. ${String(Math.round(n)).padStart(3,'0')}`, unit:'founding member' };
  }
  return { title:a.name, line:'', short:'', mini:'', big:'', unit:'' };
}
export function refFor(company, id, date) {
  let h = 2166136261;
  for (const c of `${company}|${id}|${date}`) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619) >>> 0; }
  const A = '23456789ABCDEFGHJKMNPQRSTUVWXYZ';
  let s = ''; let x = h;
  for (let i = 0; i < 8; i++) { s += A[x % A.length]; x = Math.floor(x / A.length) ^ (i * 2654435761 >>> 0); x >>>= 0; }
  return `SV-${s.slice(0,4)}-${s.slice(4)}`;
}
const MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
export function fmtDate(iso) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || '');
  if (!m) return iso || '';
  return `${Number(m[3])} ${MON[Number(m[2]) - 1]} ${m[1]}`;
}

/* ---------- geometry ---------- */
const cham = ([x0,y0,x1,y1],[a,b,d,e]) => [[x0+a,y0],[x1-b,y0],[x1,y0+b],[x1,y1-d],[x1-d,y1],[x0+e,y1],[x0,y1-e],[x0,y0+a]];
const insetP = ([x0,y0,x1,y1], ch, w) => cham([x0+w,y0+w,x1-w,y1-w], ch.map(c => Math.max(0, c - w * 0.4142)));
const P = pts => pts.map(p => p[0].toFixed(2) + ',' + p[1].toFixed(2)).join(' ');
function hex(h) { const n = parseInt(h.slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; }
export function mix(a, b, t) { const A = hex(a), B = hex(b); return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * t).toString(16).padStart(2, '0')).join(''); }
function inPoly(x, y, pts) {
  let c = false;
  for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) {
    const [xi, yi] = pts[i], [xj, yj] = pts[j];
    if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c;
  }
  return c;
}
function facets(outer, inner, m) {
  const L = [-0.6, -0.8];
  return outer.map((p, i) => {
    const q = outer[(i + 1) % outer.length];
    const dx = q[0] - p[0], dy = q[1] - p[1], len = Math.hypot(dx, dy);
    if (len < 0.01) return null;
    const n = [dy / len, -dx / len];
    const k = n[0] * L[0] + n[1] * L[1];
    const col = k >= 0 ? mix(m.mid, m.hi, Math.min(1, k * 1.05)) : mix(m.mid, m.lo, Math.min(1, -k * 1.05));
    return <polygon key={i} points={P([p, q, inner[(i + 1) % inner.length], inner[i]])} fill={col} />;
  });
}
function markT(cx, cy, h) { const s = h / 58; return `translate(${(cx - 32 * s).toFixed(2)} ${(cy - 32 * s).toFixed(2)}) scale(${s.toFixed(4)})`; }
function ticks(n, cy, color, { scale = 1, outline = false, sw = 0.6 } = {}) {
  const w = 3.6 * scale, h = 6 * scale, s = 1.7 * scale, g = 2.3 * scale;
  const total = n * w + (n - 1) * g + s;
  let x = 50 - total / 2; const y = cy - h / 2; const out = [];
  for (let i = 0; i < n; i++) {
    out.push(<polygon key={i} points={P([[x + s, y], [x + s + w, y], [x + w, y + h], [x, y + h]])} fill={outline ? 'none' : color} stroke={outline ? color : 'none'} strokeWidth={sw} />);
    x += w + g;
  }
  return out;
}
function milled(pts, color, len = 1.8, step = 3.1) {
  const out = [];
  pts.forEach((p, i) => {
    const q = pts[(i + 1) % pts.length];
    const dx = q[0] - p[0], dy = q[1] - p[1], L = Math.hypot(dx, dy);
    if (L < 1) return;
    const n = [-dy / L, dx / L]; // inward for clockwise order
    const k = Math.floor(L / step);
    for (let j = 1; j < k; j++) {
      const t = j / k, x = p[0] + dx * t, y = p[1] + dy * t;
      out.push(`M${(x + n[0] * 0.6).toFixed(2)} ${(y + n[1] * 0.6).toFixed(2)}L${(x + n[0] * (0.6 + len)).toFixed(2)} ${(y + n[1] * (0.6 + len)).toFixed(2)}`);
    }
  });
  return <path d={out.join('')} stroke={color} strokeWidth="0.55" fill="none" />;
}
function dotDome(face, color, { cx = 50, cy = 24, r = 44, gap = 3.3, rad = 0.5, max = 0.55, avoid } = {}) {
  const out = [];
  for (let y = 12; y < 90; y += gap) for (let x = 12 + ((Math.round(y / gap) % 2) * gap) / 2; x < 90; x += gap) {
    if (!inPoly(x, y, face)) continue;
    if (avoid && inPoly(x, y, avoid)) continue;
    const d = Math.hypot(x - cx, (y - cy) * 1.15) / r;
    const o = max * (1 - d);
    if (o > 0.04) out.push(<circle key={x + '_' + y} cx={x.toFixed(2)} cy={y.toFixed(2)} r={rad} fill={color} fillOpacity={o.toFixed(2)} />);
  }
  return out;
}

/* ---------- family glyphs (drawn in the 100-unit emblem space) ---------- */
function Glyph({ a, ink, accent, lod }) {
  const sw = lod === 0 ? 4.4 : 3.2;
  const st = { stroke: ink, strokeWidth: sw, fill: 'none', strokeLinejoin: 'miter', strokeLinecap: 'square' };
  switch (a.glyph) {
    case 'first': return <g><circle cx="50" cy="42" r="7.5" fill={accent} /><path d="M33 58H67" {...st} /></g>;
    case 'assure': {
      const out = [];
      for (let i = 0; i < 12; i++) {
        const r = Math.floor(i / 4), c = i % 4, x = 33 + c * 9, y = 31 + r * 10;
        const on = i < a.fill;
        out.push(<polygon key={i} points={P([[x + 2.2, y], [x + 7, y], [x + 4.8, y + 7], [x, y + 7]])} fill={on ? accent : 'none'} stroke={on ? 'none' : ink} strokeWidth={1.1} strokeOpacity={0.55} />);
      }
      return <g>{out}</g>;
    }
    case 'recovery': return <g><path d="M31 34L43 55L55 38" {...st} /><path d="M55 38H70" {...st} stroke={accent} /><path d="M31 61H70" stroke={ink} strokeOpacity=".35" strokeWidth="1.2" strokeDasharray="2 2.4" fill="none" /></g>;
    case 'resolution': return <g><path d="M31 31L48 45M31 59L48 45" {...st} /><path d="M48 45H69" {...st} stroke={accent} /><rect x="45.5" y="42.5" width="5" height="5" fill={ink} /></g>;
    case 'contract': return <g><path d="M34 29H66V61H34Z" {...st} strokeWidth={lod === 0 ? 3.6 : 2.2} /><path d="M40 38H60M40 45H55M40 52H49" stroke={ink} strokeWidth={lod === 0 ? 3.2 : 2} /><rect x="51.5" y="49.5" width="5" height="5" fill={accent} /></g>;
    case 'agent': return <g><path d="M33 33L45 45L33 57" {...st} /><path d="M51 57H67" {...st} stroke={accent} /><path d="M27 31V27H31M73 31V27H69M27 59V63H31M73 59V63H69" stroke={ink} strokeOpacity=".55" strokeWidth="1.3" fill="none" /></g>;
    case 'founding': return <path d={S_D} transform={markT(50, 45, 34)} fill={accent} />;
  }
  return null;
}

/* ---------- the emblem ---------- */
// dir: 'hallmark' (recommended) | 'precision' | 'prestige' | 'evidence'
export function Emblem({ a, dir = 'hallmark', size = 96, x, y, theme = 'dark', muted = false, title }) {
  const raw = useId().replace(/[^a-zA-Z0-9]/g, '');
  const id = 'e' + raw;
  const m = METALS[muted ? 'muted' : a.metal];
  const T = THEMES[theme];
  const lod = size < 44 ? 0 : size < 88 ? 1 : 2;
  const fam = a.kind === 'family';
  const outer = cham(a.box, a.ch);
  const face = a.bevel ? insetP(a.box, a.ch, a.bevel) : outer;
  const sMark = fam ? null : S_PTS.map(([px, py]) => { const s = a.markH / 58; return [50 - 32 * s + px * s, a.markY - 32 * s + py * s]; });
  const accent = muted ? m.ink : OR;
  const markFill = a.id === 'elite' ? accent : m.ink;
  const nTicks = fam ? 0 : a.exp;
  const tickScale = a.id === 'elite' ? 0.82 : 1;
  const parts = [];

  if (dir === 'precision') {
    const line = theme === 'dark' ? m.mid : mix(m.lo, m.deep, 0.4);
    const ink = fam ? T.ink : line;
    const sw = lod === 0 ? 3.2 : lod === 1 ? 2 : 1.5;
    if (a.bezel) {
      const bz = cham(a.bezel.box, a.bezel.ch);
      parts.push(<polygon key="bz" points={P(bz)} fill="none" stroke={line} strokeWidth={sw * 0.55} strokeDasharray={lod ? '1.2 1.6' : 'none'} />);
      if (lod) [[5, 5], [95, 5], [95, 95], [5, 95]].forEach(([cx, cy], i) => parts.push(<path key={'rg' + i} d={`M${cx - 3} ${cy}H${cx + 3}M${cx} ${cy - 3}V${cy + 3}`} stroke={line} strokeWidth=".7" />));
    }
    parts.push(<polygon key="o" points={P(outer)} fill={line} fillOpacity={theme === 'dark' ? 0.09 : 0.12} stroke={line} strokeWidth={sw} strokeLinejoin="miter" />);
    if (a.bevel && lod) parts.push(<polygon key="i" points={P(face)} fill="none" stroke={line} strokeWidth=".7" strokeOpacity=".7" />);
    if (lod === 2 && !fam) {
      const [x0, , x1] = face.reduce((acc, p) => [Math.min(acc[0], p[0]), 0, Math.max(acc[2], p[0])], [99, 0, 0]);
      parts.push(<path key="ax" d={`M${x0 + 1} ${a.markY}H${50 - a.markH * 0.62}M${50 + a.markH * 0.62} ${a.markY}H${x1 - 1}`} stroke={line} strokeWidth=".45" strokeDasharray="1 1.4" strokeOpacity=".8" />);
      if (a.exp >= 5) parts.push(<path key="ay" d={`M50 ${a.box[1] + a.bevel + 1}V${a.markY - a.markH * 0.62}`} stroke={line} strokeWidth=".45" strokeDasharray="1 1.4" strokeOpacity=".8" />);
    }
    if (fam) parts.push(<Glyph key="g" a={a} ink={ink} accent={accent} lod={lod} />);
    else parts.push(<path key="s" d={S_D} transform={markT(50, a.markY, a.markH)} fill={a.id === 'elite' ? accent : line} />);
    if (nTicks && lod) parts.push(<g key="t">{ticks(nTicks, a.tickY, line, { scale: tickScale, outline: a.exp < 5, sw: 0.7 })}</g>);
  }

  else if (dir === 'evidence') {
    const gap = fam ? 5 : [5.6, 4.9, 4.2, 3.6][a.exp - 3];
    const g = lod === 0 ? gap * 1.3 : gap;
    const region = a.bezel ? cham(a.bezel.box, a.bezel.ch) : outer;
    const base = theme === 'dark' ? m.mid : mix(m.lo, m.deep, 0.4);
    const dots = [];
    const steps = Math.floor(44 / g);
    for (let iy = -steps; iy <= steps; iy++) for (let ix = -steps; ix <= steps; ix++) {
      const px = 50 + ix * g, py = 50 + iy * g;
      if (!inPoly(px, py, region)) continue;
      const inMark = sMark && inPoly(px, py, sMark);
      const inPlate = inPoly(px, py, outer);
      if (inMark) dots.push(<rect key={ix + '_' + iy} x={(px - g * 0.36).toFixed(2)} y={(py - g * 0.36).toFixed(2)} width={(g * 0.72).toFixed(2)} height={(g * 0.72).toFixed(2)} fill={a.id === 'elite' ? accent : (theme === 'dark' ? m.hi : m.deep)} />);
      else dots.push(<circle key={ix + '_' + iy} cx={px.toFixed(2)} cy={py.toFixed(2)} r={(g * (lod === 0 ? 0.24 : 0.17)).toFixed(2)} fill={base} fillOpacity={inPlate ? (fam ? 0.45 : 0.8) : 0.35} />);
    }
    parts.push(<g key="d">{dots}</g>);
    if (lod) {
      const [x0, y0, x1, y1] = [3, 3, 97, 97];
      parts.push(<path key="br" d={`M${x0} ${y0 + 8}V${y0}H${x0 + 8}M${x1 - 8} ${y0}H${x1}V${y0 + 8}M${x1} ${y1 - 8}V${y1}H${x1 - 8}M${x0 + 8} ${y1}H${x0}V${y1 - 8}`} stroke={base} strokeWidth={lod === 1 ? 1.6 : 1} fill="none" />);
    }
    if (fam) parts.push(<Glyph key="g" a={a} ink={T.ink} accent={accent} lod={lod} />);
    if (nTicks && lod) { // magnitude as an evidence chain under the plate
      const n = nTicks, w = 3, gp = 2.2, tot = n * w + (n - 1) * gp; let sx = 50 - tot / 2;
      const sq = []; for (let i = 0; i < n; i++) { sq.push(<rect key={i} x={sx.toFixed(2)} y="93.2" width={w} height={w} fill={base} />); sx += w + gp; }
      parts.push(<g key="ch">{sq}</g>);
    }
  }

  else { // hallmark + prestige share the solid plate
    const prestige = dir === 'prestige';
    if (a.bezel) {
      const bz = cham(a.bezel.box, a.bezel.ch);
      parts.push(<polygon key="bz" points={P(bz)} fill={prestige ? `url(#${id}bz)` : m.deep} />);
      if (lod) parts.push(<g key="bzf">{facets(bz, insetP(a.bezel.box, a.bezel.ch, 1.6), { hi: mix(m.deep, m.hi, 0.45), mid: m.deep, lo: mix(m.deep, '#000000', 0.5) })}</g>);
      if (lod) parts.push(<g key="mil">{milled(insetP(a.bezel.box, a.bezel.ch, 1.6), mix(m.deep, m.hi, 0.5), 2.2, lod === 1 ? 4.2 : 3)}</g>);
    }
    if (a.bevel) parts.push(<g key="f">{facets(outer, face, m)}</g>);
    const faceFill = prestige ? `url(#${id}pf)` : `url(#${id}hf)`;
    parts.push(<polygon key="face" points={P(face)} fill={faceFill} />);
    if (!a.bevel) parts.push(<polygon key="edge" points={P(outer)} fill="none" stroke={m.lo} strokeWidth=".8" />);
    if (prestige && lod === 2) parts.push(<rect key="br" x="0" y="0" width="100" height="100" fill={`url(#${id}bp)`} clipPath={`url(#${id}c)`} />);
    if (prestige && lod) parts.push(<polygon key="sp" points="0,62 62,0 78,0 0,78" fill="#FFFFFF" fillOpacity=".13" clipPath={`url(#${id}c)`} />);
    if (lod) {
      const kl = a.bevel ? insetP(a.box, a.ch, a.bevel + 2.4) : insetP(a.box, a.ch, 3.2);
      if (!fam && (prestige || !a.bevel)) parts.push(<polygon key="kl" points={P(kl)} fill="none" stroke={m.deep} strokeOpacity={prestige ? 0.5 : 0.4} strokeWidth=".55" />);
    }
    if (!prestige && lod === 2 && !fam && a.exp >= 5) parts.push(<g key="dd">{dotDome(face, m.deep, { avoid: sMark })}</g>);
    if (fam && lod === 2) parts.push(<g key="fd">{dotDome(face, m.hi, { max: 0.35, cy: 18 })}</g>);
    if (fam) {
      parts.push(<Glyph key="g" a={a} ink={m.ink} accent={accent} lod={lod} />);
      if (lod === 2 && a.glyph !== 'founding') parts.push(<path key="sm" d={S_D} transform={markT(50, 76.5, 7)} fill={mix(m.mid, m.hi, 0.7)} />);
    } else {
      if (lod) parts.push(<path key="sh" d={S_D} transform={`translate(.45 .6) ${markT(50, a.markY, a.markH)}`} fill={m.hi} fillOpacity={prestige ? 0.75 : 0.5} />);
      parts.push(<path key="s" d={S_D} transform={markT(50, a.markY, a.markH)} fill={markFill} />);
      if (lod) parts.push(<g key="t">{ticks(nTicks, a.tickY, m.ink, { scale: tickScale })}</g>);
    }
  }

  return (
    <svg x={x} y={y} width={size} height={size} viewBox="0 0 100 100" role={title ? 'img' : undefined} aria-label={title} aria-hidden={title ? undefined : 'true'}>
      <defs>
        <clipPath id={`${id}c`}><polygon points={P(face)} /></clipPath>
        <linearGradient id={`${id}hf`} x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor={mix(m.mid, m.hi, 0.42)} /><stop offset="1" stopColor={mix(m.mid, m.lo, 0.12)} /></linearGradient>
        <linearGradient id={`${id}pf`} x1="0.1" y1="0" x2="0.9" y2="1"><stop offset="0" stopColor={m.hi} /><stop offset=".48" stopColor={m.mid} /><stop offset=".52" stopColor={mix(m.mid, m.lo, 0.2)} /><stop offset="1" stopColor={m.lo} /></linearGradient>
        <linearGradient id={`${id}bz`} x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor={mix(m.deep, m.hi, 0.25)} /><stop offset="1" stopColor={mix(m.deep, '#000000', 0.3)} /></linearGradient>
        <pattern id={`${id}bp`} width="100" height="1.3" patternUnits="userSpaceOnUse"><rect width="100" height=".45" fill={m.deep} fillOpacity=".07" /></pattern>
      </defs>
      {parts}
    </svg>
  );
}

export const DIRECTIONS = [
  { id:'precision', no:'01', name:'Precision', line:'Drawn, not cast. Hairline plates, construction axes and registration marks.',
    made:['Outline plates on the surface colour','Construction axes through the mark','Magnitude marks as hairline slashes','Registration crosses at the Elite tier'] },
  { id:'prestige', no:'02', name:'Prestige', line:'Cast metal. Polished faces, a brushed grain, engraved keylines and a milled bezel.',
    made:['Three-stop polished face','Brushed grain and one specular plane','Debossed mark with a lit edge','Milled bezel at the Elite tier'] },
  { id:'evidence', no:'03', name:'Evidence', line:'Made of observations. The plate is a dot matrix and the mark is the dense part of it.',
    made:['Grid density rises with each tier','Mark drawn from square evidence cells','Bracketed like a captured record','Magnitude as a chain of cells'] },
  { id:'hallmark', no:'R', name:'Hallmark', line:'A struck plate from 02, drawn with the restraint of 01, with the dots of 03 engraved into it.',
    made:['Flat two-tone bevel, no shine','Dot dome engraved on the upper tiers','Magnitude marks: one per order of ten','Orange only for the Elite inlay'] },
];
