# Verification Center source (/verify)

Builds `verify/index.html` as one self-contained file.

    npm i react@18 react-dom@18 jsqr esbuild
    node build.mjs ../../verify

- The public achievement registry is not live. `lookup()` in `verify.jsx` checks the reference format only and answers "Cannot be confirmed yet" for every well-formed reference. No fictional records are shown as real; the result card before a check is labelled as a specimen.
- When a registry endpoint exists, replace `lookup()` with a call to it and set `REGISTRY_LIVE`.
- QR codes are read in the browser with jsQR (PNG or JPEG upload on every screen, camera on screens under 760px). Images are never uploaded.
- `/verify/<reference>/` is routed to this page by `vercel.json`, so badge links open with the reference already checked.
- `emblem.jsx`, `herobg.js` and `sv.css` come from the Verified Achievements design source.
