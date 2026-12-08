// Shared helpers for the Dodo Payments functions. The secret key and product IDs live in Vercel
// environment variables (DODO_PAYMENTS_API_KEY, DODO_PRODUCTS), never in the repository.
const PLANS = ["founder", "pro", "business"];
const INTERVALS = ["monthly", "yearly"];

function config() {
  const key = process.env.DODO_PAYMENTS_API_KEY || "";
  let products = {};
  try { products = JSON.parse(process.env.DODO_PRODUCTS || "{}"); } catch (e) { products = {}; }
  const base = key.startsWith("dodo_test") ? "https://test.dodopayments.com" : "https://live.dodopayments.com";
  return { key, products, base, mode: base.includes("test.") ? "test" : "live" };
}

async function dodo(path, init = {}) {
  const { key, base } = config();
  const r = await fetch(base + path, { ...init, headers: { "Authorization": "Bearer " + key, "Content-Type": "application/json", ...(init.headers || {}) } });
  const text = await r.text();
  let body = null; try { body = JSON.parse(text); } catch (e) { body = { raw: text.slice(0, 300) }; }
  return { ok: r.ok, status: r.status, body };
}

function send(res, status, obj) {
  res.statusCode = status;
  res.setHeader("Content-Type", "application/json");
  res.setHeader("Cache-Control", "no-store");
  res.end(JSON.stringify(obj));
}

module.exports = { PLANS, INTERVALS, config, dodo, send };
