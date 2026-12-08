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

// Test mode: the six products are found in the test account by their metadata, and created there on
// first use if missing, so a dodo_test key is all that's needed. Live mode uses DODO_PRODUCTS only.
const PRICES = { founder: [3900, 39000], pro: [9900, 99000], business: [24900, 249000] };
const NAMES = { founder: "Founder", pro: "Pro", business: "Business" };
let cache = null;

async function listTest() {
  const map = {};
  for (let page = 0; page < 5; page++) {
    const r = await dodo(`/products?page_size=100&page_number=${page}`);
    const items = (r.ok && r.body && r.body.items) || [];
    for (const p of items) {
      const m = p.metadata || {};
      let k = `${m.solvaran_plan}_${m.billing_cadence}`;
      if (!(PLANS.includes(m.solvaran_plan) && INTERVALS.includes(m.billing_cadence))) {
        const n = /^Solvaran (Founder|Pro|Business) (Monthly|Yearly)$/.exec(p.name || "");
        if (!n) continue;
        k = `${n[1].toLowerCase()}_${n[2].toLowerCase()}`;
      }
      if (!map[k]) map[k] = p.product_id;
    }
    if (items.length < 100) break;
  }
  return map;
}

async function resolveProducts() {
  const c = config();
  if (c.mode === "live") return c.products;
  if (cache) return cache;
  const map = await listTest();
  for (const plan of PLANS) for (const interval of INTERVALS) {
    const k = `${plan}_${interval}`;
    if (map[k]) continue;
    const y = interval === "yearly";
    const r = await dodo("/products", { method: "POST", body: JSON.stringify({
      name: `Solvaran ${NAMES[plan]} ${y ? "Yearly" : "Monthly"}`,
      description: `Solvaran ${NAMES[plan]}: managed Solvaran Cloud subscription. Billed ${interval}. Test mode.`,
      tax_category: "saas",
      price: { type: "recurring_price", price: PRICES[plan][y ? 1 : 0], currency: "USD", discount: 0, tax_inclusive: false,
        purchasing_power_parity: false, payment_frequency_count: 1, payment_frequency_interval: y ? "Year" : "Month",
        subscription_period_count: 20, subscription_period_interval: "Year", trial_period_days: 0 },
      metadata: { solvaran_plan: plan, billing_cadence: interval, catalog_status: "test_mode" },
    }) });
    if (r.ok && r.body && r.body.product_id) map[k] = r.body.product_id;
  }
  if (Object.keys(map).length === 6) cache = map;
  return map;
}

function send(res, status, obj) {
  res.statusCode = status;
  res.setHeader("Content-Type", "application/json");
  res.setHeader("Cache-Control", "no-store");
  res.end(JSON.stringify(obj));
}

module.exports = { PLANS, INTERVALS, config, dodo, send, resolveProducts };
