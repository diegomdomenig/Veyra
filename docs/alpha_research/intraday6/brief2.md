# Round 6, second wave: what the first tests taught

*2026-12-23. For six idea pairs and their critics. Read `brief.md` first: its hard limits, cost table and format hold here too. This page adds to it.*

The first wave gave 266 ideas; about 60 were tested on 2012-2017 (`results6_2012_2017.tsv`, 492 variants; ideas in `ideas_taken_6.md`; tested rules with
their verdicts in the docstrings of `src/veyra/research/intraday/rules/f401_*` to `f455_*`). You know what they didn't. Use it: **8 to 12 ideas per area,
each following from a number below or in the tables**, not another broad list. All numbers here are 2012-2017, gross bp / t / cost bp.

**More things you must not open:** `intraday6/results.md` and `data/research/intraday/r5/judged*`: they show later years. If a docstring states a bar for
2018-2021, that is a line drawn beforehand, not a result.

## What the tests showed

1. **Who spoke, and when, decides the night.** A name whose results or call came *today* goes on overnight (12.0 / 15.4 / 3.7, auction to auction); after
   another word of the company 4.7; after somebody else's word 2.9; without any 0.5; when results came the *evening before* and no call today it turns
   back (-4.3 / -3.9).
2. **Calls.** Following a call that agrees with the day, from minute 30: 32.7 / 5.2 / 10.5; the nod of peers adds nothing. Against the drift before a call by a resting order:
   24.7 / 5.1 / 9.9. Company flow in the afternoon after a call: nothing.
3. **Falls inside the session.** No news, -8%: 39.1 / 3.2 / 13.5. Fourth or later faller of a sector 57.5 against 34.1 for the first three; five or more
   earlier fallers in the market 62.9 against 25.3. The seller's flow, a lock under Rule 201, an insider's purchase before: no help. Day two: nothing.
4. **Rises.** Up 8% yesterday and 2% higher this morning, sold open to close: 93.8 / 3.6 / 5.6, rising with the gap (3 / 15 / 50 / 112), no mirror for falls.
   Up 5% and three deviations in the session without news, sold: 34.2 / 5.2 / 13.1.
5. **Deep opening gaps go on falling, only where retail trades much:** by thirds of the retail share of the last 20 sessions -2 / 11 / 68 (cost 5).
   Gaps up don't. The obvious story (retail overpays for movers) failed its mirror test: nobody knows why.
6. **Forms read during the session.** Insider purchase, a minute later to the close 21.0 / 5.5 / 8.6; closing auction to the next 22.6 / 4.8 / 5.0. Not 13Ds; not
   sellers who fall silent; not the insider's own price as a limit.
7. **After a halt** a jump of 3% is faded for 30 minutes 104 / 2.1 / 24 (160 trades). A quiet half hour after a 10% gap (a cash bid): 10:30 to the close
   17.2 / 4.6, to the third close 27.2 / 2.4, some 30 a year. Dips in pinned targets: nothing; opening-auction bids under them 13.2 / 9.7 / 2.4, tiny.
8. **Pairs.** Parted twins 11.8 / 5.3 / 5.4. Which leg was pushed can't be read from flow or sweeps. Parted from two twins at once 14.5 against 8.0.
   Customers' jumps reach suppliers over three sessions (23.2 / 2.1 / 9.9), in the closing auction as well as at once.
9. **The night list** (seven slow habits, limit-on-close to the open) pays 10.1 / 3.3 where the spread is dear for the stock's volatility, 5.4 where it is cheap.
   Limit-on-close on both sides pays only when the index stood still (6.0 / 3.7 against 0.0).
10. **Heavy closing auctions** come back the next morning only where the night hasn't repaid them (13.4 / 4.2 / 6.7 to 10:30).
11. **Costs.** Just after a 6-8% fall real spreads are 1.7-2 times normal. A second spread for an exit during the session is hardly ever earned back:
    in almost every family the closing auction beat an exit after 30 or 60 minutes.

## What we want now

- **Explain first.** The best numbers above have no proven cause (1, 4, 5, 9). An idea that would *tell two causes apart* and trade on the answer is worth more
  than a new cut.
- **Then go where the cause points:** other events, hours, linked names or instruments (sector funds, peers, customers) where the same cause must act.
- Cheap doors are welcome: auctions on both ends (1.2 a side) or one end. The owner still wants trades *inside* the day; at least a third of the ideas
  should start or end between 09:35 and 15:55.
- One idea in four may be wild, if its test is cheap.
- Say for each idea which result of the list it follows from, and which result it would contradict if it failed.
