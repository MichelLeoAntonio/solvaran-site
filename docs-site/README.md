# docs.solvaran.com

Static documentation, built from `content/*.md` by `build.py` into `../_docs/` (committed, because the site deploys without a build step).

Serving: the existing `solvaran-site` Vercel project. `vercel.json` routes every request on host `docs.solvaran.com` to `/_docs/...` before the filesystem check (plain rewrites run after it, so site files such as `/security/` would win), and redirects `solvaran.com/_docs/...` to the docs host. The same rules apply to the `docs-site` branch preview alias for testing. No separate project, service or build pipeline.

Rules: document only commands, interfaces and capabilities that exist in the current build of the core repository. Mark everything else with `status: planned` or `status: partial`, and never present planned behaviour as operational.

Rebuild: `python3 docs-site/build.py`.
