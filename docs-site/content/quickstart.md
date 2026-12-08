title: Quickstart
nav: Quickstart
group: Start
status: prerelease
desc: From an empty directory to a first finding, then to your own first verified outcome.
---
> The `@solvaran/core` package is not published to npm yet, and the repository is private. The commands below are the real commands of the current pre-release build. They work for anyone who has a build tarball or a checkout. Public install instructions will replace this note at release.

## 1. Install

You need Node.js 22 LTS. From a package tarball:

```sh
npm install ./solvaran-core-0.1.0.tgz
```

From a checkout of the repository, with pnpm 10:

```sh
pnpm install
```

## 2. Run the synthetic quickstart

```sh
npx solvaran quickstart
```

From a checkout, use `pnpm quickstart`. Add `--pack ai-credits` to try another built-in contract pack.

The quickstart creates a **new**, clearly labelled synthetic project under `./.solvaran/quickstart-<id>/` and runs the real setup steps in-process: `init`, `packs install`, `source add --binding`, `events import`, `evaluate`, `coverage import`, `evaluate` and `unresolved`. Each step is timed, and the transcript can be replayed. It never overwrites an existing project.

## 3. Read the result

The quickstart produces one obligation completed on time, one completed late and one with a missing completion. Watch the missing one:

- Before coverage is declared it is `UNKNOWN`. Absence of evidence is not proof.
- After a complete coverage declaration it becomes `OVERDUE`.

That is Solvaran's core rule: it never concludes that something is missing unless the evidence covers the window.

## 4. Check readiness for your own data

```sh
npx solvaran readiness --project <printed-project-directory>
```

Readiness reports, per contract definition, which evidence dependencies are `SUPPORTED`, `NEEDS_MAPPING`, `UNKNOWN` or `UNSUPPORTED`, and lists the next steps.

## 5. Your first real outcome

Repeat the replayable transcript with your own exports instead of the synthetic files in `<project>/synthetic-input/`:

```sh
npx solvaran init "My project"
npx solvaran source add billing --events payment.succeeded --binding local
npx solvaran source add subscription-ops --events subscription.activated --binding local
npx solvaran packs install subscription
npx solvaran events import billing payments.json
npx solvaran events import subscription-ops activations.json
npx solvaran coverage import coverage.json
npx solvaran evaluate
npx solvaran unresolved
```

Event files are JSON arrays of objects with `id`, `type`, ISO `occurredAt` and `data`. See [Integrations](/integrations/) for the event and coverage formats, and [Post-Fix Verification](/post-fix-verification/) to verify that a fix actually restored the affected outcomes.

No account, credit card or Cloud connection is needed at any step.
