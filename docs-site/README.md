# docs.solvaran.com

Static documentation, built from `content/*.md` by `build.py` into `../_docs/` (committed, because the site deploys without a build step).

Serving: the existing `solvaran-site` Vercel project. `vercel.json` rewrites every request on host `docs.solvaran.com` to `/_docs/...`, and redirects `solvaran.com/_docs/...` to the docs host. No separate project, service or build pipeline.

Rules: document only commands, interfaces and capabilities that exist in the current build of the core repository. Mark everything else with `status: planned` or `status: partial`, and never present planned behaviour as operational.

Rebuild: `python3 docs-site/build.py`.
