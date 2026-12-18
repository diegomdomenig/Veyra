# Implementing round-2 alphas: how an agent works through a thesis

You turn one thesis from a catalogue (`docs/alpha_research/ideas/<catalogue>.md`) into working alphas. Use your judgement throughout. The idea is only half of an alpha; the other half is how it is expressed. The same thesis can score a Sharpe of 0.5 or 2 depending on that, so finding a good expression is the job.

## Binding rules
- `decisions.md` overrides everything here, the cards, the briefs and the catalogues. Read it first.
- **Timing (decision 1):** a score for session t is known at 15:30 ET and traded at the close of t.
  - The harness trades row t of your score at the close of t and adds **no lag of its own**, whatever a catalogue says. Building the timing into the score is your job.
  - Day t is seen only through the 15:30 snapshot fields on `Ctx`.
  - Earlier days use full daily bars. A catalogue formula written on "bars up to u = t−1" (or `[D]`) must read data through t−1 in code: delay every close-based panel (`ctx.lr`, `ctx.beta`, `ctx.vol63`, ...) by one row.
  - `open[t]` and `r_on[t]` are usable.
  - Never rebuild the close of t from `q_1530` (it is `last_1530 / close`). The leak test catches it (since 2026-12-17).
- **Look-back cap (decision 12):** no score reads data more than 4 years back: 1,008 sessions, 48 months or 16 quarters, on any data (prices, fundamentals, filings, insiders, links).
  - A catalogue thesis written for 5 years, 60 months or 20 quarters runs as its 4-year, 48-month or 16-quarter version.
  - No expanding windows "from the start of the panel" and no all-history statistics: the panel starts only 4 years before the first evaluated session (2008 for `ex`).
  - An EWMA keeps a small weight on every past row (`max_gap` does not cap it: it only drops history after a gap). Up to a half-life of about 40 sessions the weight 4 years back is below 1e-7 and the check passes; for longer ones use a hard window.
- **Precision (decision 12):** the panel and the context's shared panels are float32. Work in float32:
  - `ops` helpers return float32 for float32 inputs (their sums run in float64 inside).
  - Allocate with the input's type: `np.full_like(x, np.nan)` or `np.full(shape, np.nan, dtype=x.dtype)`, not `np.full(shape, np.nan)` or `np.zeros(shape)`, which are float64 and silently upcast everything after them. Same for `.astype(np.float64)` on a whole panel.
  - Take float64 locally where precision matters: a long cumulative sum (`np.cumsum(x, axis=0, dtype=np.float64)`), a rolling sum by cumulative-sum differences, a regression. Round the result back to float32 (`.astype(np.float32)`) when you keep it.
  - `ctx.get(key, fn)` keeps a (T, N) float64 result as float32; pass `double=True` for a cached cumulative sum whose differences you take later.
  - A float64 alpha still works; it uses about twice the memory.
- **Windows (decision 9):** explore on `ex` (2012-2021). Never touch 2024+.
  - **`cf` rule:** after choosing on `ex`, run the main expression and up to 2 runners-up on `cf` (2022-2023), once each. Every `cf` run is logged (`summary_cf.parquet`). Anything else that shows 2022-2023 (an `is` evaluation, whose by-year rows include 2022 and 2023, a relations screen, the combiner or strategies on `is`, the `is` library report) is also logged as a view in `registry/cf_views.jsonl` (`veyra.research.views`), so stay on `ex`. `veyra alpha eval` and `library.run` default to `ex`.
- **Data readiness:** check [`data_readiness.md`](data_readiness.md) before choosing theses. Don't pick a thesis whose source is "not ready"; say so in the report if a "partial" source limits it.
- **Naming (decision 7):** `r2_<thesis id lower-case>_<snake_name>`, with variants as `r2_<id>_<name>__<variant>`. One module per catalogue in `src/veyra/research/alphas/r2/<catalogue>.py`; modules are registered on import.
- **Never drop.** Keep every expression you write in the registry. Nothing is removed for a weak result, and the user judges. Judge on gross returns; when costs eat an edge, list the levers, don't write it off.
- **Two-way evaluation** is automatic for `r2_` names: `industry+style` and `industry`. Mark style theses with `style_thesis=True`.

## Process
1. **Understand the thesis.** Read its block, the data card for its source (`cards/`), and the conditioners listed for its catalogue. Write down in one or two sentences what mechanism you are trying to capture.
2. **Plan expressions before seeing results.** Write 5-10 or more genuinely different expressions, each with one line on why it might capture the mechanism better. Different means a different reading of the idea, not the same formula with lookback 20 vs 21.
3. **Run them on `ex`.**
4. **Diagnose; don't just rank.** For each weak or odd result, ask why:
   - Is the edge concentrated in small or illiquid names, or in one industry?
   - Does it decay faster or slower than the holding implied?
   - Is it one era (2012-14 vs 2015-19 vs 2020-21)?
   - Is it all on the long or the short side?
   - Is it eaten by turnover, or driven by a few extreme scores?

   Let the diagnosis suggest the next expressions, and try them. There is no fixed limit: 10 or 15 expressions is fine for a thesis that keeps teaching you something. Stop when new expressions stop being informative, not after a set number.
5. **Check robustness** of the promising ones:
   - the same sign across nearby lookbacks and parameters (a plateau, not a spike);
   - sub-periods;
   - both neutralisations;
   - size buckets where relevant.
6. **Pick** a main expression and up to two runners-up that are genuinely different. Run only those on `cf`.
7. **Write the thesis report** (format below).

## Expression menu (pick with judgement; it is not a checklist)
- **Raw measure:** which number carries the idea. Use a well-behaved form: E/P not P/E (P/E blows up near zero and flips sign for losses); log changes; surprise vs level; per-share vs total.
- **Peer group:** the whole universe, within industry, within size bucket, or vs the stock's own history (a time-series z-score: "cheap for this company").
- **Cross-sectional shape:** rank (the evaluator's default `transform="rank"`), winsorised z (`transform="z"`), tails only (score NaN outside the top and bottom x%), halves (sign), or non-linear (squash, emphasise extremes, or emphasise the middle). Score NaN means no position.
- **Timing:** formation window, skip period, holding horizon, event decay shape and speed, and the entry delay after an event.
- **Smoothing:** an EMA or average of the score over days. It usually keeps the edge and cuts turnover. The evaluator also reports several half-lives.
- **Sizing:** `scale="rank"` vs `scale="vol"` (risk-equalised).
- **Conditioning:** apply or strengthen the signal where the mechanism should be strongest, using the catalogue's conditioners: liquidity, attention, volatility regime, and so on. See "Conditioning on a subset" below.
- **Blends:** two expressions of the same thesis that each catch something different.

## Conditioning on a subset
- Restrict a score with `ops.gate(score, mask, hold=k)` and register the alpha with `gated=True`:
  ```python
  @alpha("r2_pr3_..._rise", "PR", "PR3", "...", gated=True)
  def f(p, ctx):
      return ops.gate(score, rising_mask, hold=5)
  ```
- `mask` must be known at the decision, like the score.
- `gated=True`: names outside the subset get a neutral score (0 after the transform), not NaN.
  - Unsmoothed, they hold zero weight, and the subset's names are ranked and neutralised among themselves, exactly as with NaN.
  - Smoothed, a name that leaves fades out with the EWMA. With NaN it would be held at full strength for two half-lives and then dropped.
- `hold=k` keeps a name in for k sessions after it leaves the subset, at its last score. Use it against churn at short half-lives.
  - Neither option removes the churn that comes from the subset itself changing every day. A pilot's NaN-gated score had turnover 0.37 at h0.
  - Hold the subset longer, or smooth more.
- Keep subsets large: at least about 50 names a session. Below about 13 names the style neutralisation skips the day.
- For a gated alpha, read `ic_event_*` (the IC over the subset). The all-names IC also ranks the zeros.

## Practical notes
- Look at an existing alpha first: `src/veyra/research/alphas/reversal.py` and `momentum.py`, `alphas/base.py` (Alpha, Ctx, the snapshot accessors), and `research/evaluate.py`.
- Before evaluating a new alpha, run it through both checks (synthetic data):
  - `veyra.research.leak.assert_no_same_day_leak` (on `leak.synthetic()`): the 15:30 rule;
  - `veyra.research.leak.assert_lookback_cap` (on `leak.synthetic(T=1300)`, longer than the 1,008-session cap): the 4-year look-back cap. Seed inputs the alpha reads from disk through `ctx.get` with `seed={key: array}`, as for the leak test.
- Evaluate with `veyra.research.library.run(names, window="ex", workers=1)`. Batch an idea's expressions in one call: the panel and shared intermediates load once.
  - Each alpha is recorded as soon as it finishes, so a killed run keeps its finished alphas.
  - Every evaluation counts as a trial (`evaluate.trial_counts`).
- **Read results as data with `evaluate.load(name, "ex")`.** Don't write your own JSON dumps. It returns:
  - `.summary`: the summary row;
  - `.head` (the headline version) and `.versions["styled" | "plain"]`, each with `by_halflife`, `by_year`, `decay`, `by_size`, `factors` (style correlations) and `attribution` (polars frames and dicts);
  - `.pnl`: the daily P&L.

  `evaluate.summary("ex")` gives the latest row of every alpha (`summary_ex.parquet` keeps every evaluation, re-runs included).
- **Where output goes.** `library.run` writes:
  - tear sheets to `reports/alphas/<window>/<alpha>.md` (one per window, so `cf` never overwrites `ex`);
  - scores and the registry to the research directory under `data/`.

  Both are expected and allowed. Your own scripts and diagnostics go in your scratch folder, never in the repo root or the working directory.
- **Speed and memory.**
  - One evaluation takes about 40-110 s two-way on `ex`. Before decision 12 it peaked at about 4.5-7 GB; on the 2008 float32 panel it should peak at about 2-3 GB for an alpha written in float32 (more for one that upcasts to float64). A batch first spends a few minutes on shared setup.
  - The machine runs at most 2 evaluation processes (slots) at once.
  - Before each run, check that PowerShell `(Get-Counter '\Memory\Available MBytes').CounterSamples[0].CookedValue` is at least 7000; if not, wait and check again.
- Always use `uv run --no-sync`. Do not edit the harness (`evaluate.py`, `library.py`, `panel.py`, `risk.py`, `backtest.py`, `leak.py`, `snapshot.py`, `mrfactors.py`). If it cannot express something you need, say so in the report.

## Reading an evaluation
- **Headline: gross Sharpe at h0, unsmoothed** (`sharpe_gross_h0`; decision 14). Choose the main expression on it, and run `cf` on that basis. Report the best-gross half-life (`sharpe_gross_best`, at `halflife_gross`) beside it as a secondary column: it shows how slow the signal is, not how good it is.
  - The alphas are features for a combined model, and smoothing belongs to the strategy, where signals can partly cancel. Don't add smoothing inside a score (EWMA, rolling means, long decay or hold windows) to cut turnover or to lift a slow half-life. Light smoothing is fine where it is part of the signal, such as an event's information lasting a few days that an event study supports; say why in the report. Where an event's horizon matters, register a short-hold expression and a longer-hold variant rather than one long one.
  - The summary's `sharpe_gross_best` column keeps its name; until the tear sheet changes, read h0 from `sharpe_gross_h0`.
  - The half-lives are 0, 2, 5, 10, 20, 40 and 60.
  - `halflife`, `sharpe_gross` and `sharpe_net` are the best-net columns, kept as before.
- **After momentum and reversal** (decision 11):
  - `mr_resid_sharpe` (best-gross half-life) and `mr_resid_sharpe_h0`: the gross Sharpe left after regressing the daily gross P&L on two factor books, 12-1 momentum and 5-day reversal.
  - The factor books are rank long-short, unsmoothed, with the same neutralisation as the version.
  - `mr_beta_mom` and `mr_beta_rev` are their betas (1 = moves one for one with the factor book), and `mr_r2` is the R².
  - A momentum-like idea is worth what its residual Sharpe is.
- **Attribution** (`load(...).head.attribution["best_gross" | "h0"]`, and the tear sheet):
  - `names`: the top 10 names by contribution.
  - `name_days`: the 10 largest name-day contributions, with weight, return and `suspect` flag. **Check these for bad bars**, and mention any.
  - `top1pct_share`: the share of gross P&L from the top 1% of name-days; `top10_names_share` is the same for the top 10 names. A large share means a few names carry the result.
    - Signed shares are unstable when the gross P&L is near zero. `top1pct_abs_share` (the share of absolute contributions) is not.
  - `sides`: the long and short sides, each measured against the equal-weighted market, so they add up to the gross P&L.
    - A side is positive when it made money: the long side when its names beat the market, the short side when its names lagged it.
    - The summary's `long_leg_ann` and `short_leg_ann` (best-net half-life) use the same convention.
  - `size`: P&L by liquidity tercile.
  - `clipped`: the Sharpe with daily returns winsorised at ±30% (`sharpe_gross_clip30` in the summary). A big drop means a few extreme moves drive the result.
- **By year:** gross and net at the best-gross half-life (`*_bg`), at h0 (`*_h0`) and at the best-net half-life.

## Known data notes (2026-12-17, after the fixes)
- Since the decision-12 rebuild the panel starts in January 2008 (4 years before `ex`), its columns are the securities that are members on some session from then on, and its float fields are float32 (`logp` stays float64).
- Distributions without a value are NaN, not 0.
- Identity breaks (a ticker reused by another company) are blanked.
- Delisting returns are booked on the first missing session (decision 10).
- The session VWAP (`vwap`, `r_vwap`) is partly a daily-bar fallback until the tick trades finish downloading, mostly for ranks 1,001-2,000 (see `data_readiness.md`).
- Since 2026-12-17:
  - the evaluator neutralises the weights of t to the style exposures of t-1;
  - it sizes `scale="vol"` by the volatility of t-1;
  - the cost model uses t-1;
  - smoothed scores expire after two half-lives without a score.

## Thesis report (`docs/alpha_research/reports/<catalogue>/<thesis id>.md`)
1. **Mechanism:** what you set out to capture.
2. **Expressions tried:** a table with name, what is different, why you tried it, and the `ex` headline numbers both ways: gross Sharpe at h0 (the headline) and at the best-gross half-life, the residual Sharpe after momentum and reversal, IC, turnover, net Sharpe.
3. **What you learned:** the diagnosis behind each change of direction.
4. **Robustness** of the chosen ones.
5. **`cf` result** of the main expression and runners-up.
6. **Recommendation:** the main expression, runners-up, how many expressions were tried in total, and anything the user should judge.
7. **Harness gaps or data problems** you hit.
