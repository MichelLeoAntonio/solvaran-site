# Designing a new solvaran.com page

Read this before designing or building any page for this site. A page that is drawn from scratch will not match the others, even when it uses the right colours and fonts.

## Where the design lives

Every page on this site is exported from one design canvas: the Claude Design artifact **"Solvaran — Brand & Product UI Foundation"** (`https://claude.ai/artifact/4v4FCiDCfgzwGWcG4Nboze`, owned by the founder).

- Each route has three page frames on the canvas: desktop 1440, tablet 834 and phone 390 (for example `DevDesktop`, `DevTablet`, `DevMobile`). They become `_d.html`, `_t.html` and `_m.html` here.
- A page frame contains only `<dc-import>`s of section components. Sections are named by page and width: `D01Hero` (desktop), `DT01Hero` (tablet), `DM01Hero` (phone).
- Every page ends with the shared `V15CTA` and `V16Footer` (tablet `VT…`, phone `VM…`). Never redraw the nav, the call to action or the footer.
- The visual rules are the board `Z0VisualRules` on the "Website · visual rules" page. The visual library is `Z1VisualLibrary`.

## How to make a new page

1. Read `Z0VisualRules` and look at two or three live pages that are closest to the new one (screenshots in the project files, or the live site).
2. Pick existing sections to start from and copy them, keeping their `<helmet>` CSS exactly. Change only the words and the focal object inside each card. Good starting points:
   - Hero with the orange dot horizon and a product window: `D01Hero`, `DT01Hero`, `DM01Hero`.
   - Two large cards with one focal object each: `D06Local` and its tablet and phone versions.
   - Six principle tiles, a swipe row on phone: `V14Trust`, `VT14Trust`, `VM14Trust`.
   - "What ships today" and "Not yet": `D07Scope` and its versions.
   - FAQ: `D08FAQ`. Form page: `QContactD01`.
3. Add a page entry and the three frames to `project/canvas.json`, with a title note and a sticky that says what is a placeholder.
4. Check all three widths before showing anyone: no horizontal overflow, headings two lines at most on phone, and the same section rhythm as the live pages.
5. Show the canvas page for review. Only after approval is it exported to `<route>/_d.html`, `_t.html`, `_m.html` and `index.html` here.

The canvas holds at most 512 files. Combine a new page's sections into as few files as the CSS allows, and remove abandoned drafts when space runs out.

## Visual rules (copied from `Z0VisualRules`)

1. **Two colours.** Black surfaces (`#0B0B0D`, `#141518`) and brand orange (`#FF5500`, `#FF8A4C`). Status is white (`#E8E8E2`) for good and orange for a problem. Never green, red or blue.
2. **Dots are the atmosphere.** The dot horizon closes large panels; soft dot fields warm the top of a card; text-heavy cards get a dot band above the title. Never behind text. No blur, glow, halo or ring.
3. **One focal object.** Each card holds one real product fragment or the logo tile. The title and one line of copy sit bottom-left.
4. **Three layouts.** A (tiles) for principles, B (bento) for capabilities, C (showcase) for one feature shown in several states.
5. **Flat, contained windows.** No tilt, no crop, centred in their space. Example data is synthetic and says so.
6. **Quiet type.** Headings are one line of white with an optional grey second line. No pills or boxes around body copy. Section eyebrows use the mono pill with the orange mark.

**Never:** blurred blobs, glows and halos, concentric rings, green, red or blue, tilted or cropped windows, pills around body text, free-floating captions, dots behind text, scanning or sweeping animations, real company names in examples.

### Phone and tablet

- **M1 Swipe, don't stack.** Four or more items become one horizontal row of 284px cards, with the next card peeking in.
- **M2 One card system.** Every swipe card is a 260×140 dot tile with one icon or one flow, then number, title and one line.
- **M3 Icon-only tabs.** Tab rows drop their labels on phone. Tiles are solid, never see-through to the dots.
- **M4 Equal windows.** Every state of a showcase uses the same window height, centred, with nothing cut off.
- **M5 Short headings.** Section headings 28px with a 15px intro; titles inside panels 22px. Two lines at most.
- **M6 Labelled rows.** Meta such as "License · Announced at launch" sits in one hairline row, never as a floating caption.

## Content rules

- Claims are factual. Mark planned work as planned. No invented customers, logos, metrics or testimonials.
- Personal or company facts that are not known yet are shown as orange `[bracketed]` placeholders and listed in the canvas sticky, never made up.
- Pages stay `noindex` while the site is in testing.
- Deploys are manual and need the founder's approval (see `README.md`).
