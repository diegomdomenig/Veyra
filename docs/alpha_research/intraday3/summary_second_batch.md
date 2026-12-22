# Intraday round 3: the second batch of 121 families (2012-2021)

*2026-12-22. Every number is in `results_2012_2021.md`; this page picks out what matters. All results
are backtests on 2012-2021. Five trades were then checked once on 2022-2023. The outcome is only in
`check2_2022_2023.md`, so that agents looking for ideas can read this page. 2024-2026 is sealed.*

**Tested:** 121 of the 126 families left after the first batch, as 1,481 variants of 235 ideas. Together
with the first batch that is 2,085 variants of 323 ideas. None of these families holds a top-priority
idea, so fewer good results were expected: 14 variants are clear (t of 4 or more, at least 200 trades)
and earn more than their cost, against 23 of 604 in the first batch.

Numbers are average gross basis points (0.01%) per dollar traded, hedged with SPY or the sector ETF.
"Cost" is the modelled cost of the same trade at $25,000. "Without best days" leaves out the ten best
days.

## Trades that held up when checked

| Trade | Trades | Gross | t | Without best days | 2012-16 / 2017-21 | Positive years | Cost |
|---|---|---|---|---|---|---|---|
| **Unexplained spike in the closing auction** (FL95): 8 times the normal volume without news; fade it from the next open, 3 sessions | 12,722 | 20.7 | 4.6 | 13.8 | 16.7 / 23.2 | 9/10 | 4.5 |
| **Dividend changes** (EV34): raises of 10% or more, first dividends, cuts; with them, 3 sessions | 2,598 | 42.5 | 4.3 | 28.3 | 45.7 / 38.8 | 9/10 | 13.8 |
| **First coverage at hold or sell on a stock few analysts follow** (EV129): short at the open, 3 sessions | 1,146 | 67.6 | 4.7 | 43.1 | 45.1 / 93.7 | 9/10 | 5.7 |
| **Rating change on an industry leader** (EV130): with it in peers the same broker covers, 3 sessions | 1,902 | 38.8 | 4.1 | 26.4 | 45.6 / 29.8 | 8/10 | 10.5 |

- **Overlap with the nine-trade book is small.** Daily correlations with each of the nine are between
  -0.26 and 0.10. At most 15% of entries are in the same stock, on the same side and day as one of its trades
  (EV130 with the two peer trades).
- **FL95** has a clean control: the same rule after normal auctions earns 1.0 bp.
- **EV34** is partly the drift after results: without results news it earns 27 bp (t 2.6).
- **EV129** is small in size: 84% of its trades hit the size limit.

## Weaker, or not what the idea said

| Trade | Trades | Gross | t | Without best days | Cost | Why it is weaker |
|---|---|---|---|---|---|---|
| Yield over 1%, short on the ex-dividend day, open to close (FL61) | 4,252 | 17.7 | 5.0 | 12.6 | 4.8 | The idea was to buy: this is the reverse, found in the same data |
| Move after evening results followed from the open to 10:00 (EV60) | 3,656 | 36.2 | 5.9 | 28.7 | 10.3 | The idea was to fade it: again the reverse |
| Two informed events that agree, 5 sessions (EV157) | 7,895 | 24.6 | 3.3 | 16.2 | 13.5 | Hardly above cost; partly insider purchases, already in the book |
| Large officer sales outside a plan, short 5 sessions (EV117) | 12,808 | 13.7 | 3.6 | 10.4 | 11.4 | Below cost without the best days |
| Small stocks that gap up 10% on news, short to 11:00 (TS39) | 646 | 78.1 | 2.6 | 49.5 | 18.8 | Few trades, noisy, hard to borrow |
| Downgrade to sell, short, same day (EV133) | 4,504 | 15.7 | 3.5 | 10.6 | 4.8 | The median trade earns nothing; close to the rating trade in the book |
| Large stocks that overshot after a fast market fall, faded 60 minutes (LL64) | 4,191 | 12.9 | 4.2 | 6.5 | 6.5 | Only covers its cost without the best days |
| Crowded shorts that are down, sold from close to open (TS87) | 21,673 | 7.0 | 5.1 | 4.8 | 5.3 | Below cost without the best days |
| High-beta ETFs against defensive ones, held overnight (LL72) | 12,453 | 3.4 | 5.7 | 2.8 | 2.5 | Mostly the market's own rise at night: the version in stocks is zero once beta neutral |
| HYG and LQD at 11:00, followed to the next close (TS17) | 1,346 | 7.8 | 3.8 | 4.4 | 2.0 | Best days are all in March 2020 |

## Looked good, did not hold

- **Pairs in the same industry, same close (LL57):** 12.8 bp becomes 3.9 without the best days (cost
  6.6). The best days are in March 2020.
- **All crowded shorts after they beat SPY by 11:00 (LL50):** 24.5 becomes 1.9; 59 days in all.
- **Results released during the session (EV62):** 28.6 to the close becomes 9.0.
- **Late openings faded (FL30, TS34):** 15 to 44 bp, but 5 to 10 without the best days, which are
  24 August 2015 and March 2020.
- **After a group unwind (LL71), index reconstitution (FL45, FL43), trading pauses (F45):** large averages
  from about ten dates or fewer. No evidence either way.

## What did not work

- **Price patterns alone:** intraday moves do come back (F26, F30, F35), clearly and in nearly every
  year, but by 1 to 4 bp against a cost of 5 to 9.
- **Order flow** (odd lots, sweeps, blocks, off-exchange prints; F82-F87, F90): about 2 bp or less.
- **Macro and cross-asset signals** (F150-F156): little beyond the general drift of the market.
- **Bought at the open, S&P 500 additions** lose 60 bp (t -3.5) and early-close sessions 14 bp
  (t -3.3).
- **Resting limit orders lose or earn nothing** (figures after the engine fix below). They fill
  mostly when the price is about to go through the limit:

| Where the order rests | Gross | t |
|---|---|---|
| Two normal moves away, just after news (EV160, 7 versions) | -10 to -27 | -4 to -8 |
| Inside the opening range (TS102, main) | -5.5 | -34 |
| At round prices (FL80, main) | -4.4 | -7.6 |
| At yesterday's high or low (FL81) | -2.8 / -3.2 | -17 / -19 |
| At the last price, to fade a move or follow a forecast (FL85, TS44, LL9) | -0.4 to -1.8 | -0.5 to -3.2 |

  Round prices do no worse than levels moved by $2 (-4.2), so the level itself carries nothing.

## Corrections made while testing

- **Limit orders and profit targets that the price had already passed** were filled at their own price,
  worse than the market. Fixed in the engine; every variant of either batch with a resting limit or a
  target was run again. The nine trades of the book use neither.
- **FL61** picked stocks by a yield over the ex-day's own close, known only later. Fixed: 24.2 bp became
  17.7.
- Three smaller leaks in F66, F72 and F75, without effect on the results that count.
- The look-ahead test does not see tables a rule reads by itself; those were checked by reading
  the code.

## Read these with care

- **The best of many tries.** Among 1,481 variants, two or so reach t = 3 by luck alone, and the averages
  above are what is left after choosing. Expect less later.
- **Look-ahead cover is thinner for rare rules:** some rare variants of F75, F147, F152, F158, F159, F175,
  F176 and F185 never decided a trade in the sessions tested.

## Not tested

- **F106** needs AI reading; **F56** and **F96** need quotes; **F95** needs one-minute order flow; **F141** has no
  usable lock-up dates.
- Single ideas left out for lack of data: LL36, FL83, FL90, TS100, TS82, EV109.
- **F71, F105, F125** wait for the AI-reading budget.
