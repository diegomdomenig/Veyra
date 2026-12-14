# Research drivers (archived 2026-12-13)

These are the scripts that produced the intraday in-sample results (rounds 1 and 2, the bundle re-checks, Jev scoring, and the ix daily set) summarised in `reports/intraday/`. They are copied verbatim from the session scratch folder so the numbers in `reports/intraday/finalists.md` stay reproducible.

They are not yet runnable from here, for three reasons:
- Many paths point to the old scratch folder.
- Some scripts read caches that lived there.
- Scripts were written per experiment, so there is no shared entry point.

Before the 2020-21 pseudo-holdout run, the finalists' drivers are ported into the package behind one window argument and checked to reproduce their in-sample numbers exactly. The plan for that is in `reports/intraday/ph_plan.md`.
