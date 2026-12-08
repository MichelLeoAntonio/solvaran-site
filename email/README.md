# Solvaran email design system

Version 0.3.0. One layout, one component set and one token file for every Solvaran email.
This folder only designs and previews emails. It does not send anything, and it is not wired to any product events.

## Layout

| Path | What it is |
| --- | --- |
| `src/tokens.json` | Design tokens: colours (light, dark, brand), type, spacing, radius, button. The only place values live. |
| `build.py` | Layout and components. Turns tokens and template content into email HTML. No dependencies. |
| `src/templates/*.json` | Template content only: subject, preheader, eyebrow and an ordered list of blocks. |
| `data/*.json` | Synthetic preview data. Fictional people, `.example` domains and documentation IP ranges. |
| `dist/*.html` | Compiled templates with `{{variables}}` left in place. |
| `previews/` | Compiled templates filled with synthetic data, forced-light copies and `index.html`, a gallery to review them. |
| `assets/` | `mark-orange@2x.png` (mark), `band-dots@2x.png` (dot band) and `hero-dome@2x.png` (welcome hero). |

Build: `python3 build.py`

## Templates (initial set)

1. `01-welcome` - Welcome to Solvaran
2. `02-workspace-invitation` - Workspace invitation
3. `03-invitation-accepted` - Workspace invitation accepted (to the inviter)
4. `04-security-notification` - Security notification (generic: title, summary, details; preview shows a new sign-in)
5. `05-account-deleted` - Account deletion confirmation

Billing (added in 0.3.0, after the pricing and checkout design):

6. `06-plan-active` - Plan active (Dodo Payments sends no customer email when a subscription starts)
7. `07-renewal-failed` - Renewal failed (use with Dodo's Payment Failed and Subscription Renewal Failed emails off, their default)

Dodo Payments, as merchant of record, already sends: Payment Succeeded (receipt with invoice), Subscription Plan Changed, Refund Successful, Upcoming Renewal Reminder, Subscription Cancelled, Subscription Set to Cancel, Paused and Resumed. Solvaran does not duplicate these.

Out of scope for now: incident, recovery, evidence and agent governance templates. They follow once those product interfaces and notification contracts exist.

## Components

`header` (mark, wordmark, eyebrow pill) · `heading` (two-tone: ink, then muted) · `para` · `details` (label/value panel) · `steps` (numbered list) · `callout` (orange rule) · `button` (bulletproof, VML for Outlook) · `fallback` (plain link) · `small` · `hero` (image, welcome only) · `footer` (reason, mark and wordmark, links).

A new template is a new JSON file in `src/templates/` that uses these blocks, plus a synthetic data file in `data/`. Change the look in `tokens.json` or `build.py`, never in a template.

## Rules

- Dark is the default (`defaultScheme` in tokens) and is written inline, so every client shows black surfaces and orange, as the visual rules require. A light layer applies where the client supports `prefers-color-scheme: light`. Switching `defaultScheme` to `light` flips this and adds Outlook `[data-ogsc]` rules.
- Dots are the atmosphere: a dot band warms the top of every card, the dome on Welcome. Never behind text.
- Every text pair meets WCAG AA in both modes. The lowest is subtle labels on a panel: 4.95:1 in dark, 4.45:1 in light. Button text is near-black on orange (6.1:1). White on orange fails and is not used.
- 560px max width, table layout, hidden preheader, 25px headline on phones, full-width button on phones, label/value rows stack on phones.
- No SVG, no background images, no JavaScript, no web-only CSS that breaks layout when stripped. Web fonts load where supported (Apple Mail, iOS) and fall back to the system font.
- English is the default language. Copy lives in the template JSON, so translations can be added as parallel files later.

## Before any real sending (not done)

- Variables such as `{{workspace_name}}` are preview placeholders, not event schemas. The real notification contracts will define the data.
- Host `assets/` and set `asset_base_url`. Choose the sender address, reply-to and any legal footer.
- Test in a rendering service (Litmus or Email on Acid) across Gmail, Outlook, Apple Mail and Yahoo.
- `email/` is excluded from the website deploy by `.vercelignore`.
