# Implementing round-2 alphas: how an agent works through a thesis

You turn one thesis from a catalogue (`docs/alpha_research/ideas/<catalogue>.md`) into working alphas. Use your judgement throughout. The idea is only half of an alpha; the other half is how it is expressed. The same thesis can score a Sharpe of 0.5 or 2 depending on that, so finding a good expression is the job.

## Binding rules
- `decisions.md` overrides everything here, the cards, the briefs and the catalogues. Read it first.
- **Timing (decision 1):** a score for session t is known at 15:30 ET and traded at the close of t.
  - Day t is seen only through the 15:30 snapshot fields on `Ctx`.
  - Earlier days use full daily bars.
  - `open[t]` and `r_on[t]` are usable.
  - Never rebuild the close of t from `q_1530` (it is `last_1530 / close`). The leak test catches it (since 2026-12-17).
- **Windows (decision 9):** explore on `ex` (2012-2021). Check your chosen expressions on `cf` (2022-2023) only once your choice is made, and only for the few you pick. Every `cf` run is logged. Never touch 2024+.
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
- **Conditioning:** apply or strengthen the signal where the mechanism should be strongest, using the catalogue's conditioners: liquidity, attention, volatility regime, and so on.
- **Blends:** two expressions of the same thesis that each catch something different.

## Practical notes
- Look at an existing alpha first: `src/veyra/research/alphas/reversal.py` and `momentum.py`, `alphas/base.py` (Alpha, Ctx, the snapshot accessors), and `research/evaluate.py`.
- Run each new alpha through `veyra.research.leak.assert_no_same_day_leak` (on `leak.synthetic`) before evaluating it.
- Evaluate with `veyra.research.library.run(names, window="ex", workers=1)`. Batch several names in one call so the panel loads once. Read results with `evaluate.summary("ex")` (the latest row per alpha; `summary_ex.parquet` keeps every evaluation, re-runs included) and the returned evaluations. Every evaluation counts as a trial (`evaluate.trial_counts`).
- **Memory is limited.** Run one evaluation process at a time. Before each run, check that PowerShell `(Get-Counter '\Memory\Available MBytes').CounterSamples[0].CookedValue` is at least 7000; if not, wait and check again.
- Always use `uv run --no-sync`. Do not edit the harness (`evaluate.py`, `library.py`, `panel.py`, `risk.py`, `backtest.py`, `leak.py`, `snapshot.py`). If it cannot express something you need, say so in the report.

## Known data issues (2026-12-16 audit; fixes pending)
- Some split days carry wrong returns (fake moves of ±30-120%), and delisted names earn 0 after their last bar. Short-horizon reversal is most exposed. Treat suspiciously large single-name contributions as possible data errors and mention them.
- Fixed 2026-12-17: the evaluator neutralises the weights of t to the style exposures of t-1, sizes `scale="vol"` by the volatility of t-1, and the cost model uses t-1; smoothed scores expire after two half-lives without a score.

## Thesis report (`docs/alpha_research/reports/<catalogue>/<thesis id>.md`)
1. **Mechanism:** what you set out to capture.
2. **Expressions tried:** a table with name, what is different, why you tried it, and the `ex` headline numbers both ways (gross Sharpe, IC, turnover, net Sharpe).
3. **What you learned:** the diagnosis behind each change of direction.
4. **Robustness** of the chosen ones.
5. **`cf` result** of the main expression and runners-up.
6. **Recommendation:** the main expression, runners-up, how many expressions were tried in total, and anything the user should judge.
7. **Harness gaps or data problems** you hit.
