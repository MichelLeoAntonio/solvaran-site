// GET /api/status?subscription_id=sub_... (or payment_id=pay_...) -> {kind, status, plan}
// Lets the success page confirm the outcome with Dodo instead of trusting the URL.
const { config, dodo, send } = require("./_dodo");

module.exports = async (req, res) => {
  const q = req.query || {};
  const sub = q.subscription_id || "", pay = q.payment_id || "";
  if (!config().key) return send(res, 503, { error: "Not configured." });
  let r, kind;
  if (/^sub_[A-Za-z0-9]{6,64}$/.test(sub)) { kind = "subscription"; r = await dodo("/subscriptions/" + sub); }
  else if (/^pay_[A-Za-z0-9]{6,64}$/.test(pay)) { kind = "payment"; r = await dodo("/payments/" + pay); }
  else return send(res, 400, { error: "Missing id." });
  if (!r.ok) return send(res, r.status === 404 ? 404 : 502, { error: "Not found." });
  const b = r.body, products = (() => { try { return JSON.parse(process.env.DODO_PRODUCTS || "{}"); } catch (e) { return {}; } })();
  const pid = b.product_id || (b.product_cart && b.product_cart[0] && b.product_cart[0].product_id);
  const plan = Object.keys(products).find((k) => products[k] === pid) || null;
  return send(res, 200, { kind, status: b.status || null, plan, nextBilling: b.next_billing_date || null });
};
