# Brief: test the strongest round-5 ideas

*2026-12-22. The owner approved testing 18 of the 77 ideas: L-01 to L-04, W-01, M-01, M-02, P5-01 to P5-03, S-01 to S-03, E-01, E-02,
F-01, F-02, R-01. The full rule, control and forecast of each is in `talks/<pair>/theses.md`; the overlaps are in `ideas.md`.
`intraday3/testing_rules.md` and `data_card.md` still bind; the code conventions are those of `src/veyra/research/intraday/rules/`.*

## The order of work

1. **Write the rule** as the thesis states it: the main variant, the control named in the thesis, and at most a handful of variants
   that answer a question. The forecast and the bar stand in the thesis; copy them into the module's docstring.
2. **Run the check most likely to kill the idea first** (each thesis has "Refuted by"). An idea that fails its own control is reported as
   failed. Don't look for a version that survives.
3. **Look at 2012-2017 only** (`r5_run early`). Choices are allowed here, and every variant tried is counted.
4. **Hand back.** The main session reads the rules, commits them, and only then runs `r5_run judge`, which prices 2018-2021. You never run
   `judge`, and you never price, count or plot any return of 2018-2021 for these ideas in another way. The older result tables you may meet in
   `talks/` that include those years are marked there as "no clean years"; don't use them to choose.

## Hard limits

- Never 2022-2023 or later: no `allow_cf`, no `VEYRA_HOLDOUT`, no `r3_run` (it runs all of 2012-2021 and writes the ledger).
- **Do not open** `live_trading/`, `docs/PROJECT_CONTEXT.md`, `intraday4/merge.md`, `intraday4/overlap_with_book.md`,
  `intraday3/check*_2022_2023.md`, `intraday3/book_2012_2023.md`, `intraday3/summary_second_batch.md`, `r3_confirm.py`, `r3_book.py`,
  `data/research/intraday/r3/book*`, the git history, or `cf` rows of the ledger.
- No downloads, purchases, paid APIs or web requests. Never read or print `.env`. No headline, article or filing text in code, logs or reports.
- No trained models (trees, networks, ridge). Averages, shrunken means, betas and fixed weights are fine.
- No git command that changes anything. Edit only files you created. Report bugs in shared code; don't fix them.
- **Memory.** Another project agent and a long download run on this PC. Every Python job that loads data goes through `slot.py`, one at a time per
  agent, under 5 GB. Never stop a process you did not start, and never by name.

## What changed since the pairs ran

- Limit-on-close fills are hedged at the fund's own close (`Spec.loc_hedge="close"`, the default). The pairs' private hedge repairs aren't needed.
- `Data.retail_ok` (D, N): the name's retail marks can be trusted that session. **Every rule that reads retail data uses it**, and runs once without it
  as a variant. `Data.locked(t)`: under Rule 201 at minute t, where trade signs don't say who was in a hurry; leave those out of flow signals.
- Ownership data (managers wrongly thrown out) and the opening auctions of 28 March to 22 April 2016 are repaired, so numbers can differ a little from the pairs'.
- "All flow less retail" mixes two ways of signing and leans against retail by arithmetic. Don't build on it.
- Opening orders must be in by 09:28: decide at 09:25.

## Code

- One module per family, `rules/f3NN_short_name.py` (numbers in your message); helpers of your own in `rules/_name.py`, built tables under
  `data/research/intraday/r5/tables/`, each with a `known` time. The pairs' code is in `data/research/intraday/r5_pairs/<pair>/`; copy
  what you need, never import from there.
- `VARIANTS` as before, thesis = the idea's id (`"L-04"`), names in plain words, controls called "control: ...".
  `DIFFS = [("L-02 top fifth", "L-02 bottom fifth"), ...]` lists pairs whose difference decides an idea.
- The look-ahead test cannot see tables read from outside `D`. Read that code a second time and say that you did.

```
S=<the scratchpad folder given in your message>
uv run --no-sync ruff check src/veyra/research/intraday/rules/f3NN_*.py ; uv run --no-sync ruff format <your files>
uv run --no-sync python $S/slot.py python -W ignore -m veyra.research.intraday.r5_run check f3NN_x
uv run --no-sync python $S/slot.py python -W ignore -m veyra.research.intraday.r5_run early f3NN_x ["variant text" ...]
```

`early` prints one line of JSON per variant (trades, gross, t, cost, mean without the six best days, median, sides, years, ranks) and per
difference. Use a background run for jobs over nine minutes; waiting for a slot can take a while, so write code meanwhile.
Absurd returns or counts are bugs until shown otherwise. First reproduce the pair's own number; explain a gap of more than a fifth.

## Report

Under 700 words, plain text, no 2018-2021 figures. The files you made. For each idea: main variant (trades, gross, t, cost, without the six best
days, weakest year), its control and the difference with its t, whether you reproduced the pair, what is fixed for the judge (main variant, bar, control's
bar), and how many variants you tried. Then: failed ideas, bugs, doubts about look-ahead.
State results that failed as plainly as those that worked.
