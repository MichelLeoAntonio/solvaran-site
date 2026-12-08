// POST /api/dodo-webhook: Dodo Payments webhook. On subscription.active it sends our welcome email
// (email design 08-subscription-started) through Resend. Dodo keeps sending the receipt and invoice.
//
// The signing secret is read from Dodo's API with the site's own key, so no extra secret is needed.
// GET /api/dodo-webhook?setup=1 registers this endpoint in Dodo (idempotent) and reports the state.
const crypto = require("crypto");
const { config, dodo, send, resolveProducts } = require("./_dodo");
const W = require("./_welcome");

const URL_SELF = "https://solvaran.com/api/dodo-webhook";
const FROM = "Solvaran <accounts@notify.solvaran.com>";
const REPLY_TO = "support@solvaran.com";
const ASSETS = "https://solvaran.com/assets/email";
const NAMES = { founder: "Founder", pro: "Pro", business: "Business" };
let secretCache = null;

async function findHook() {
  const r = await dodo("/webhooks?limit=100");
  const items = (r.ok && r.body && (r.body.data || r.body.items)) || [];
  return items.find((w) => w.url === URL_SELF) || null;
}

async function ensureHook() {
  let hook = await findHook();
  if (!hook) {
    const r = await dodo("/webhooks", { method: "POST", body: JSON.stringify({
      url: URL_SELF, description: "solvaran.com: welcome email on new subscription",
      filter_types: ["subscription.active"] }) });
    if (!r.ok) return { error: r.status, detail: JSON.stringify(r.body).slice(0, 300) };
    hook = r.body;
  }
  return { hook };
}

async function secret() {
  if (process.env.DODO_WEBHOOK_SECRET) return process.env.DODO_WEBHOOK_SECRET;
  if (secretCache) return secretCache;
  const hook = await findHook();
  if (!hook) return null;
  const r = await dodo(`/webhooks/${hook.id}/secret`);
  secretCache = (r.ok && r.body && r.body.secret) || null;
  return secretCache;
}

function verify(sec, id, ts, raw, header) {
  if (!sec || !id || !ts || !header) return false;
  if (Math.abs(Date.now() / 1000 - Number(ts)) > 300) return false;
  const key = Buffer.from(sec.replace(/^whsec_/, ""), "base64");
  const expected = crypto.createHmac("sha256", key).update(`${id}.${ts}.${raw}`).digest();
  return header.split(" ").some((part) => {
    const sig = part.split(",")[1];
    if (!sig) return false;
    const got = Buffer.from(sig, "base64");
    return got.length === expected.length && crypto.timingSafeEqual(got, expected);
  });
}

function rawBody(req) {
  return new Promise((resolve, reject) => {
    const chunks = [];
    req.on("data", (c) => chunks.push(Buffer.isBuffer(c) ? c : Buffer.from(c)));
    req.on("end", () => resolve(Buffer.concat(chunks).toString("utf8")));
    req.on("error", reject);
  });
}

const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const day = (iso) => { const d = new Date(iso); return isNaN(d) ? "" : d.toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" }); };

async function welcome(sub, eventId) {
  const email = sub.customer && sub.customer.email;
  if (!email) return { skipped: "no email" };
  const products = await resolveProducts();
  const key = (sub.metadata && sub.metadata.plan && sub.metadata.interval) ? `${sub.metadata.plan}_${sub.metadata.interval}`
    : Object.keys(products).find((k) => products[k] === sub.product_id) || "";
  const [plan, interval] = key.split("_");
  const vars = {
    asset_base_url: ASSETS,
    plan_name: NAMES[plan] || "Solvaran",
    billing_cycle: interval || "",
    started_at: day(sub.created_at || Date.now()),
    renews_at: day(sub.next_billing_date),
    reference: sub.subscription_id || "",
    recipient_email: email,
  };
  const text = [
    `You're on ${vars.plan_name}. Thanks for subscribing.`, "",
    `Your Solvaran ${vars.plan_name} subscription is active. Solvaran Cloud is in early access, so we set up each workspace together with you. We'll email you to get yours ready.`, "",
    `Plan: ${vars.plan_name} (${vars.billing_cycle})`, `Started: ${vars.started_at}`, `Next renewal: ${vars.renews_at}`, `Reference: ${vars.reference}`, "",
    "In the meantime, the docs show how Solvaran checks that a business outcome actually completed, and how to connect your first system:",
    "https://docs.solvaran.com/", "",
    "Dodo Payments, our merchant of record, emails your receipt and invoice separately. Questions about your plan? Just reply to this email.", "",
    "Solvaran", "https://solvaran.com/",
  ].join("\n");
  const fill = (s) => s.replace(/\{\{\s*([a-z_]+)\s*\}\}/g, (_, k) => esc(vars[k] == null ? "" : vars[k]));
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { "Authorization": "Bearer " + process.env.RESEND_API_KEY, "Content-Type": "application/json", "Idempotency-Key": "dodo-" + eventId },
    body: JSON.stringify({ from: FROM, to: [email], reply_to: REPLY_TO, subject: fill(W.subject).replace(/&amp;/g, "&"), html: fill(W.html), text,
      tags: [{ name: "type", value: "subscription_started" }] }),
  });
  if (!r.ok) throw new Error("resend " + r.status + " " + (await r.text()).slice(0, 200));
  return { sent: true };
}

module.exports = async (req, res) => {
  const { key, mode } = config();
  if (req.method === "GET") {
    if (!(req.query && req.query.setup === "1")) return send(res, 405, { error: "Use POST." });
    if (!key) return send(res, 503, { error: "Not configured." });
    const h = await ensureHook();
    return send(res, 200, { mode, webhook: h.hook ? "registered" : h, signing: !!(await secret()), email: !!process.env.RESEND_API_KEY });
  }
  if (req.method !== "POST") return send(res, 405, { error: "Use POST." });
  const raw = await rawBody(req);
  const id = req.headers["webhook-id"], ts = req.headers["webhook-timestamp"], sig = req.headers["webhook-signature"];
  if (!verify(await secret(), id, ts, raw, sig)) return send(res, 401, { error: "Bad signature." });
  let evt; try { evt = JSON.parse(raw); } catch (e) { return send(res, 400, { error: "Bad JSON." }); }
  if (evt.type !== "subscription.active") return send(res, 200, { ignored: evt.type });
  if (!process.env.RESEND_API_KEY) { console.error("welcome email skipped: RESEND_API_KEY missing"); return send(res, 200, { skipped: "email not configured" }); }
  try {
    return send(res, 200, await welcome(evt.data || {}, id));
  } catch (e) {
    console.error("welcome email failed", e.message);
    return send(res, 500, { error: "Email failed." });  // Dodo retries
  }
};

module.exports.config = { api: { bodyParser: false } };
