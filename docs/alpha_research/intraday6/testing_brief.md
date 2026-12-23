# Brief: test ideas of round 6

*2026-12-22. For the agents that turn a surviving idea into a tested rule. `docs/alpha_research/intraday3/testing_rules.md` and
`data_card.md` still bind; the code conventions are those of `src/veyra/research/intraday/rules/`.*

## The order of work

1. Read your family in `docs/alpha_research/intraday6/queue.md`, then each idea in `talks/<area>/theses.md` and both critiques beside it. **You are the editor
   of your family:** ideas that trade the same thing become one module with the versions as variants; a critic's repair replaces the thesis's rule where you find
   it right; where critics disagree you decide and say why. Order your ideas by what could matter most (gain over cost, trades a year, how clean the test is).
2. **Write the rule**: the main variant, the control that would refute the story, and at most four more variants fixed by the thesis or the critics.
   Put story, rule, control, forecast and the number that kills it in the module's docstring **before** you price anything.
3. **Count first.** Trades a year, ranks, hours, coverage by year, and the cost the model will charge. Stop and report if there are under 150 trades in six years or
   if the cost is far above the forecast.
4. **Price 2012-2017 only** (`r5_run early`). Main and control together. An idea that fails its own control or stays below cost is reported as failed. One round
   of repair is allowed if the numbers say *why* it failed and the repair follows from the story; say how many variants you priced in all.
5. **Set the bar** for 2018-2021 (main variant and control) in the docstring, with the words "after 2012-2017 had been seen", then hand back. The main session reads
   the rule, commits it, and only then prices 2018-2021. You never run `judge` and never look at a return of 2018-2021 in any other way.

## Hard limits

- Never 2022 or later: no `allow_cf`, no `VEYRA_HOLDOUT`, no `r3_run`.
- Don't open the files forbidden in `docs/alpha_research/intraday6/brief.md` (section "Hard limits"). Its ban on back-tests doesn't apply to you.
- No downloads, purchases, paid APIs or web requests. Never read or print `.env`. No headline, article or filing text in code, logs or reports.
- No trained models. Averages, shrunken means, betas, ranks and fixed weights are fine.
- No git command that changes anything. Edit only files you created. Report bugs in shared code; don't fix them.
- **Memory is the bottleneck.** Every Python job that loads data goes through `slot.py`, one at a time per agent, under 5 GB. A slot can take an hour: run in the
  background, write the next rule meanwhile. Never stop a process you did not start, and never by name.

## Batches

Work on your **best six to eight ideas first**, a module at a time, and hand back when they are done. The main session answers with the next batch. A family's
common base trade (for example PF45 for the falls, PF23 for the fades) is priced once, first, as the yardstick: a cut that does not beat its base is no idea.

## Traps that cost us time

- **Our cost model is too kind to a stock that has just fallen hard.** Quoted half-spreads five minutes after a fall of 6-8% were 1.7-2 times the modelled ones
  (`talks/fades/theses.md`, point 4). For trades of that kind give the cost of the model and a second one with 1-5 bp added.
- Many ideas quote pooled numbers of 2012-2021 from the round-4 idea files. Don't use them as evidence, and don't let them set your bar.

- Bucket k of the 5-minute panel is known at t = 5(k + 1); minute i at t = i + 1. Give the entry one more minute if the decision needs a full bucket.
- `D.at_open` and `D.after` are raw: use `D.opening(x, t)`, and `D.after` only for later sessions' decisions.
- Tables of your own need a `known` time; the look-ahead test can't see them. Read that code twice and say that you did.
- `D.retail_ok` for every rule with retail marks; `D.locked(t)` where trade signs mean little.
- Limit orders: the bar must trade through the limit. Report the share filled and what the unfilled ones did.
- First-touch triggers select local extremes. Compare with a fixed clock.
- A mean carried by a few days: look at `no_6_best_days`, the median and the years.
- Rule keys: `partial` with different positional arguments of the same function can collide; pass arguments as keywords.

## Commands

```
S=C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad
uv run --no-sync ruff check <files> ; uv run --no-sync ruff format <files>
uv run --no-sync python $S/slot.py python -W ignore -m veyra.research.intraday.r5_run check f4NN_x
uv run --no-sync python $S/slot.py python -W ignore -m veyra.research.intraday.r5_run early f4NN_x ["variant text" ...]
```

One module per family, `rules/f4NN_short_name.py` (number in your message), helpers in `rules/_name6.py`, tables under
`data/research/intraday/r6/tables/`. `VARIANTS`: thesis = the idea's id, names in plain words, controls called "control: ...";
`DIFFS` lists the pairs whose difference decides.

## Report (under 300 words)

Per idea: trades, gross / t / cost of main and control on 2012-2017, without the six best days, weakest year, verdict (alive / dead / undecided), the bar,
variants priced, doubts. Then the files that are final.
