"""Daily-idea alphas (docs/daily_ideas/), built in themed batches from 2026-12-13.

One module per batch/theme; each idea is registered with a small robustness grid fixed in
advance (lookbacks x transform, names ``dx_<idea>`` for the base and
``dx_<idea>__<variant>`` for grid cells). A module here that fails to import is skipped
with a warning instead of breaking the whole library."""
