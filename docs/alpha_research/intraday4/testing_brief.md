# Brief: test the round-4 families

The rules of round 3 still bind: `docs/alpha_research/intraday3/testing_rules.md`, `data_card.md`, and the
code conventions of `src/veyra/research/intraday/rules/`. Your theses are in `ideas/*.md` of this folder
(search the id). This page says what is new.

## Hard limits

- 2012-2021 only. Never `allow_cf`, never 2022-2023 or later data, never `VEYRA_HOLDOUT`.
- **Do not open** `intraday4/merge.md`, `intraday3/check*_2022_2023.md`, `intraday3/book_2012_2023.md`,
  `intraday3/summary_second_batch.md`, `docs/PROJECT_CONTEXT.md`, `r3_confirm.py`, `r3_book.py`, or the
  `cf` rows of the ledger. They would tell you what happened in 2022-2023 and spoil the choice.
- No purchases, no paid APIs, no downloads. Never read or print `.env`. No headline or article text in
  code, logs or reports (matching keywords in code is fine).
- No git commands that change anything. Do not edit files you did not create; report bugs in shared code.
- No trained models (trees, networks, ridge). Averages, shrunken means, betas and fixed weights are fine.

## Windows

Write the main variant from the thesis before you see any result. Thresholds, masks, weights and event signs
that you do choose are chosen on 2012-2017 and then left alone; report 2012-2017 and 2018-2021 separately.
No second round of thresholds after seeing 2018-2021. Say which ideas took their sign or subset from the
round-3 table: for those, 2018-2021 is not a clean judge.

## What to build

- One module per family: `rules/fNNN_short_name.py` (several files per number are allowed), helpers of your
  own in `rules/_name.py` or `src/veyra/research/intraday/r4_name.py`; built tables under
  `data/research/intraday/r4/`, each with a `known` time. The look-ahead test cannot see tables read from
  outside `D`: re-read that code yourself and say that you did.
- Merge theses that are one idea into one main variant plus 2-5 informative variants. **Every family has the
  control named in its thesis**, run in the same way. Aim for 6-15 variants per family.
- Netted scores: report the best single part next to the score. If the score is no better, say so.
- Overnight trades of high-beta names: use an overnight beta in the `beta` column, not 1.
- A trade needs its price: opening and closing auctions cost least; entering with the spread after 09:35 in
  ranks 1001-2000 costs 13-20 bp.
- Short theses: note where Rule 201 or borrow would bite.

## Run

```
S=<the scratchpad folder given in your message>
uv run --no-sync ruff check src/veyra/research/intraday/rules/fNNN_*.py
uv run --no-sync python $S/slot.py python -W ignore -m veyra.research.intraday.r3_run --check fNNN_x
uv run --no-sync python $S/slot.py python -W ignore -m veyra.research.intraday.r3_run fNNN_x
uv run --no-sync python $S/slot.py python -W ignore $S/conc.py fNNN_x "variant text"
```

**Every python job that loads data goes through `slot.py`**: it waits for one of three slots and for 8 GB of
free memory. One job at a time per agent; a job must stay under 6 GB (work year by year). Use a background
run for jobs over nine minutes. Do not stop processes you did not start.

A result with t above 3 is not finished before `conc.py` has been run on it (best days, halves, sides) and its
control has been looked at. Absurd returns or counts are bugs until shown otherwise.

## Report

Under 900 words, plain text. For each family: what was built, the main variant (trades, gross, t, cost,
2012-2017, 2018-2021, positive years), its control, and your verdict: real and above cost, real but below
cost, nothing, or untested. Then: ideas contradicted by the data, bugs, doubts about look-ahead, and what you
would test next. State results that failed as plainly as those that worked.
