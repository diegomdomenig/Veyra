# Intraday round 4: new ideas from what we learned

*2026-12-22. For the agents of this round. Owner's request: be maximally ambitious; use what the tests of round 3 taught us to find more intraday alpha, in new trades, in better versions of what we have, in new features from our data, and in data we could get.*

## Where we are

Round 3 tested 323 theses (2,086 variants) on 2012-2021. The strongest: peers of evening reporters, insider purchases, guidance and rating changes, thinly traded pre-open news, dividend changes. In short:

1. Information travels slowly between linked companies and in names few people follow.
2. Moves with news go on, moves without news come back. Intraday reversal is real in every year, but 1 to 4 bp against a cost of 5 to 9.
3. Entering in an auction (about 1 bp) often decides whether a trade survives. The spread is the enemy.
4. Resting limits suffer adverse selection.
5. Signed order flow, round numbers, time-of-day patterns and macro signals alone gave little.
6. 90 variants of 35 theses are clear (t of 4 or more) and yet earn less than their cost.

`digest_2012_2021.md` lists the clearest variant of each thesis by size group, side and half of the period. `../intraday3/results_2012_2021.md` has every variant.

## What to write

Three parts. No quota and no upper limit; depth and distinctness count. As a guide, 40 good theses is a thin catalogue and 100 a rich one. **Think long before writing.** Aim for ideas that need our particular mix of data, that combine two or three sources, or that follow from an unexpected result, not textbook rules with other thresholds.

**A. New theses.** Mechanisms nobody here has tested. Start from surprises: what did the results contradict, and what would have to be true about the market for that to happen? Where did a placebo or control work as well as the idea? What did you notice while testing and had no time to follow?

**B. Better trades from edges that are real but too small or too costly.** For each, say which lever and why it should raise the edge or cut the cost: a subset where the mechanism is stronger (size, spread, price, volatility, sector, coverage), time of day, day type, market state, an auction instead of the open market, a longer hold, fewer and stronger trades, a second signal that must agree, the tradable leg only, netting several small edges into one score traded once a day (at the close or the open), or using an edge only to time trades we make anyway. A mask needs a reason that could have been written before seeing the table. Say so plainly when it could not.

**C. Features and data.** New features from data we hold and barely use (list below), with the theses they serve. Then data worth acquiring: what it is, who sells it and from which year, rough size, the smallest extract that would do, and the two or three theses that justify it.

Barely used so far: 1-second fields and trade conditions of the tick summaries; after-hours and pre-market bars; article bodies and revision times; 8-K, 10-K and 10-Q text; 13F and monthly fund (N-PORT) holdings and flows; Form 4 footnotes and holdings; 13D/13G persons; merger terms; fails to deliver; short interest and daily short volume; FDA, patents, defence contracts, Wikipedia views, app and web data under `data/clean/alt`. Check what is really there and from when before relying on it.

## Rules

- **Learn from 2012-2021 only.** Do not open anything that shows 2022-2023 results: `intraday3/check_2022_2023.md`, `check2_2022_2023.md`, `book_2012_2023.md`, `summary_*.md`, `docs/PROJECT_CONTEXT.md`, the git log, or `cf` rows and files of the ledger. If you know any such result already, do not use it and say so. That window is the fair test for this round. 2024-2026 is sealed.
- **No new statistics on returns in this phase.** The ledger, the digest and what you saw while testing are allowed. You may check that a field exists, its coverage, its timing and how often a trigger fires, on 2012-2021. Keep any process under 4 GB of memory, one at a time.
- **Name the parents.** A thesis that comes from a round-3 result names it (family, thesis, what it showed). Round-3 trades already checked on 2022-2023 cannot be checked there again, so a mere re-tuning of one of these can never be confirmed: LL25, LL21, EV110, EV111, EV122, TS27, FL26, EV21, EV12, LL58, EV39, LL77, FL95, EV34, EV129, EV130, EV60. This list says nothing about how they did. Their mechanism in other events, names, legs or instruments is welcome.
- **Test plan for every thesis:** thresholds are fixed from the text, before results. Ideas with a choice to make (a mask, a cut-off, a weight) choose on 2012-2017 and are judged on 2018-2021. At most four variants plus a control that should fail if the story is right.
- **Look-ahead is the one fatal error.** Every input has a minute at which it became public (`../intraday3/data_card.md`, `testing_rules.md`).
- Web search for papers is welcome (published before 2024 for effects; any date for what data vendors offer). Never put project, owner or result details in a search or a request. No downloads, no paid calls, no `.env`. Never quote news text.
- Write only your own output file. Don't commit.

## Output

`docs/alpha_research/intraday4/ideas/<your lens>.md`: first your half page of lessons (what surprised you, what it implies), then parts A, B and C. One block per thesis:

```
#### <PREFIX><n> · short title
- **Story:** who trades, why, and why the profit is not already gone (1-3 sentences).
- **From:** new | round-3 parent and what it showed | paper
- **Rule:** universe, inputs with the time they are known, trigger, entry, exit, hedge.
- **Variants and control:** up to four, and the placebo.
- **Expected:** gross bp a trade, trades a day, cost and the lever; where it should be strongest; what would refute it.
- **Data:** have | to build (what, size) | to buy.
- **Priority:** A | B | C, with the reason.
```

End with a table `id | title | part | priority | data | expected bp / cost | parent`, and the ten you would test first, in order.

**Report back** (under 500 words): counts by part and priority, your top ten in a line each, the data you would buy, and anything that looks like a fault in round-3 results.
