// POST /api/checkout {plan, interval} -> {checkoutUrl, mode}
// Creates a Dodo Payments checkout session for one of the six Solvaran Cloud products.
const { PLANS, INTERVALS, config, dodo, send, resolveProducts } = require("./_dodo");

const THEME = { theme: "dark", theme_config: { radius: "6px", dark: {
  bg_primary: "#0D0D0D", bg_secondary: "#141518", border_primary: "#2A2F36", border_secondary: "#23262B",
  text_primary: "#F5F5F0", text_secondary: "#B4B4AC", text_placeholder: "#6E6E68",
  button_primary: "#FF5500", button_primary_hover: "#FF6A1F", button_text_primary: "#0B0B0D",
  button_secondary: "#1A1B1F", button_secondary_hover: "#23262B", button_text_secondary: "#F5F5F0",
  input_focus_border: "#FF8A4C" } } };

module.exports = async (req, res) => {
  if (req.method !== "POST") return send(res, 405, { error: "Use POST." });
  let body = req.body;
  if (typeof body === "string") { try { body = JSON.parse(body); } catch (e) { body = {}; } }
  const plan = body && body.plan, interval = body && body.interval;
  if (!PLANS.includes(plan) || !INTERVALS.includes(interval)) return send(res, 400, { error: "Unknown plan or billing interval." });
  const { key, mode } = config();
  const products = key ? await resolveProducts() : {};
  const productId = products[`${plan}_${interval}`];
  if (!key || !productId) return send(res, 503, { error: "Checkout is not configured yet." });
  const site = "https://solvaran.com";
  const payload = {
    product_cart: [{ product_id: productId, quantity: 1 }],
    return_url: `${site}/checkout/success/?plan=${plan}&interval=${interval}`,
    cancel_url: `${site}/pricing/`,
    metadata: { plan, interval, source: "solvaran.com/pricing" },
    customization: THEME,
  };
  let r = await dodo("/checkouts", { method: "POST", body: JSON.stringify(payload) });
  if (!r.ok && r.status === 422) {  // theme rejected: fall back to the plain dark theme
    payload.customization = { theme: "dark" };
    r = await dodo("/checkouts", { method: "POST", body: JSON.stringify(payload) });
  }
  if (!r.ok || !r.body.checkout_url) {
    console.error("dodo checkout failed", r.status, JSON.stringify(r.body).slice(0, 500));
    return send(res, 502, { error: "Checkout could not be started. Please try again." });
  }
  return send(res, 200, { checkoutUrl: r.body.checkout_url, mode });
};
