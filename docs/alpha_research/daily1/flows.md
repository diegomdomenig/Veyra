# flows: who trades when, and what it leaves behind in prices

Gross Sharpe, 2012-2023, unless said. "Own analysis": a script of mine with a quick copy of the lab's book (rank book, neutral to industry, beta, volatility, size) or an event table of residual returns. Looks there don't count in the lab; I count them here.
Top-K book: 150 stocks long and 150 short at equal weight out of the more liquid two thirds, costs of the closing auction for $1 million (the owner's size since 2027-01-02, 11:00; before that the assignment said $100,000).

## What I believe now (2027-01-02, after six cycles; 27 tests in the lab, about 700 looks of my own)

1. **Forced trades on a known day leave a mark; flow in general does not.** What worked has three things together: a rule everybody can read, a day known long before, and one large side in the closing auction. Signed flow as such, in any cut, says nothing that the price does not say.
2. **The quarterly index day is the best place** (third Friday of March, June, September, December). Before it companies with new shares rise, on it the moves of the week are pushed too far, after it the winners of the quarter come back. One book of the three: **#1027, 1.80**, every year above zero, controls at or below zero. For the winners I saw the sale itself in the trades: this one I am sure of. For the share counts half to fairly sure.
3. **Reversal is paid on few days.** Plain 5-day reversal makes 45% of its P&L on 7% of the days. On the 202 known days the fade earns 1.5, on the others almost nothing. It is over after one day and two thirds of it sits in the least liquid stocks.
4. **The moves of the last 15 minutes, summed over two months, come back** (#1028, 1.37, 2020-23 1.51). Alike in both halves, and unrelated to our other reversal alphas. Three of my four explanations were wrong, so I know that it works and not why.
5. **Dividends move the stock around the pay day** (#1038, 1.62), up before and down after, but by less than the trade costs.
6. Money: the cheapest forms of the index days make about 0.8 after costs at $1M, 1.3 to 1.7% a year, because they are in the market on 20 to 57 days a year only. They are pieces for a larger book, none is a business of its own. These net numbers are from my own copy of the lab's book and were looked for among 30 variants; the lab's own net for all 2000 stocks is 0.33 to 0.67.

**Not proven yet:** the lab's look-ahead check is pending for every one of these. I checked the calendar shifts by hand (days, counters, delay of share counts, end of today's move at 15:45); nobody has rebuilt the results independently.

**Next questions:** (a) S&P additions for size fall 141 bp between the first day after the news and the day the funds buy (64 cases, t -3.4): does that hold for S&P 400 and 600 changes, where there are many more? (b) Who buys some stocks for months in the last 15 minutes: compare with funds' holdings or flows into funds; without an answer #1028 stays a pattern. (c) The sale of the winners: does it grow with the money in equal-weight funds, and does the weight really needed (from the price since the last change) beat the plain return?

**Faults:** my own kit called the liquid third "liquid two thirds" in the tables of cycles 1 to 3 (marked there). The lab's look-ahead check can't judge alphas on the 15-minute table with no date column (#506, #507: "untestable"). The cost model takes an ordinary auction; on index days it is 1.6 to 6 times larger, so the cost there is overstated.

## Plan of questions, written before the first look (2027-01-02)

| | Who must trade, and when | What it should leave behind | Sign and size I expect |
|---|---|---|---|
| A | Whoever has to be done by the close pushes the price in the last hour | the move of the last part of the session comes back from the close on | fade; 3 to 8 bp a day in the outer stocks; the same move made in the morning shows much less |
| B | Index funds trade on a few known days in the closing auction | a huge auction with a move into it is undone in the following days | fade; 30 to 100 bp a position |
| C | Losers are sold for tax in December | they come back in January | buy; large on few stocks, lumpy |
| D | Funds dress their windows at the end of a quarter, pensions pay at the turn of the month | winners up into the end, back after it | weak |
| E | Private investors buy lottery tickets before the weekend | speculative stocks up on Friday, down on Monday | weak |
| F | Large investors split orders over weeks | signed flow without private investors goes on, or comes back when the order is done | unsure of the sign: the price move of the flow is the control |
| G | Holders who were locked up, or got a spin-off they can't hold, sell on a known day | down into the day, up after it | 50 to 100 bp, few events |

---

## Cycle 1 (question A): which part of the day comes back from the closing auction on?

**Expected** as in the plan: the last part of the session, not the morning. Wrong if the move before noon comes back as well.

| Test (close) | What | Sharpe | t | 12-17 / 18-23 | 2020-23 | Turnover | Net $1M, best half-life |
|---|---|---|---|---|---|---|---|
| #506 | fade of 15:00 to 15:45 | 0.95 | 3.1 | 0.38 / 1.37 | 1.39 | 134% | -1.11 |
| #507 | the same where no article came | 1.13 | 3.6 | 0.62 / 1.52 | 1.50 | 134% | -1.20 |
| #508 | control: 11:15 to 12:00 | 0.10 | 0.3 | 0.21 / 0.03 | 0.36 | 135% | |

As expected, and it is the liquid third that carries it (1.25, control there -0.67). It began in 2015, when trading moved to the close. But it earns half a basis point per dollar traded: no alpha by itself. Every cut fits the story (own analysis, outer 5%, bp the next day): flow in the direction of the move 2.3, against it -0.3; private investors against the move 3.2, along 0.2; heavy late volume 2.2, light 0.9; Fridays 5.2, other days about 1.
**What surprised me**: the day kinds. Third Friday of a quarter 20 bp (t 5.5), MSCI days 14 (t 3.7), all other days 1 to 2. And the moves **after** 15:45, summed over 21 sessions, come back with a Sharpe of 1.4, all other parts of the day with 0.4 to 0.5.

**Looks of my own:** parts of the day 32, kinds of day and conditions 42, signed flow 48 (below), calendar 60.

**Question F (signed flow), answered no.** Signed volume of all trades, of all but private investors, of blocks, odd lots and sweeps, over 1, 5, 21 and 63 days, raw and beside the own return: nothing above 0.7, 2020-23 about 0. Only private investors over one day say something (1.30), known and fading (#97). The tick rule and the summing leave nothing that the price does not say.
**Question C (tax sales), no.** The losers of the year do nothing in January (26 bp in five sessions, t 0.9; 12 times), the same at the end of October. **D (turn of the month), no:** own moves of sessions -8 to -4 come back by 23 bp in six days, in the week before by 31. Winners are not pushed at quarter ends. **E (weekdays), no:** lottery stocks are not better on Fridays; the only t above 2.5 has the wrong sign.

## Cycle 2 (question B): the days on which index funds trade

**Written before the test.** Known from the calendar alone: third Friday of March, June, September, December; last session of each month; the day of the Russell lists in June. 202 sessions in 12 years. The auction of a median stock is 6% of a usual day's volume on other days, 11% on month ends, 37% on the third Fridays of a quarter. Seen in the event table: after these days the move of the day comes back. So: fade at the close what moved until 15:45, hold a day. Expected about 1.5; control, seven sessions earlier: 0. Wrong if the control earns the same.

| Test (close) | What | Sharpe | t | 12-17 / 18-23 | 2020-23 | Turnover | Net $1M, best half-life |
|---|---|---|---|---|---|---|---|
| #621 | known days, move of the day, one day | 1.49 | 5.1 | 1.44 / 1.60 | 1.25 | 13% | 0.45 at 20 |
| #624 | known days, move of six sessions, one day | 1.48 | 5.2 | 1.30 / 1.69 | 1.49 | 13% | 0.64 at 10 |
| #625 | known days, held five sessions | 1.23 | 4.3 | 1.16 / 1.34 | 1.18 | 14% | 0.26 |
| #623 | control: seven sessions before | -0.75 | -2.5 | -0.49 / -0.95 | -1.13 | | |
| #626 | 15:45 to close, 21 sessions | 1.25 | 3.9 | 1.41 / 1.18 | 1.31 | 24% | 0.52 at 40 |
| #627 | the same, 63 sessions | 1.07 | 3.5 | 0.89 / 1.23 | 1.38 | 13% | 0.46 at 20 |
| #628 | control: the rest of the returns, 21 sessions | 0.53 | 1.7 | 0.50 / 0.60 | 0.60 | 29% | 0.19 |

**Known days:** all 12 years positive, both sides, nothing of it momentum or style. Own table, bp a day of the faded move: third Friday of a quarter 6.3, quarter end 8.9 (t 4.4), other month ends 5.4 (t 4.1), MSCI 3.6, Russell 8.1, **the other 2,816 days 0.2**; the day before 0.1, the day after 1.9. The weak side: 62% of it sits in the least liquid third.
Calendar checked by hand: the 202 days come from the exchange's calendar, known years ahead, and equal a list I made in a second way; today's move ends at 15:45.
**The last 15 minutes:** two to three times the rest of the day's returns, but nothing in the liquid third (0.05 to 0.13).

**Closer look at the known days** (own analysis, `a8`, `a9`; 60 looks; outer tenth, bp a position, next day | days 2 to 5): all 10.7 (t 4.6) | 3.7; no article 12.3, with an article 2.8; flow of the day with the move 12.3, against it 7.6; stocks with the largest auctions on earlier known days 14.4, the smallest 6.3; fallers 9.4, risers 12.1. All in the order of the story. It is over after one day, so it needs a round trip: 150 a side out of all stocks earn 15 bp an event (with the late move and the five days before) and pay 17 at $1M; only stocks whose round trip costs under 8 bp: 10.3 gross, **5.7 net, net Sharpe 0.97 (2020-23 0.95)**, about 1% a year on the capital used 17 days a year.

**Where reversal is paid** (stored P&L of 19 tests, known days | other days, bp a day): plain 5-day reversal #1 9.0 | 0.8, **45% of its 12-year P&L from 7% of the days**; quiet reversal #39 7.8 | 1.1; slow evidence #306 3.2 | 1.1; larger peers #395 2.9 | 1.3; words #461 2.3 | 1.1; opinions #488 1.7 | 1.0. Every slow score earns two to three times as much after the known days; leverage of companies, night share and retail do not.

## Cycle 3: trade slow scores only when the index funds trade?

**Written before the test.** If auction prices of the known days are pushed, a slow book that changes only on these days (17 a year) buys cheaper and pays less. Expected: net above the original (0.93, 1.28, 1.16) for the three, and the control (changed seven sessions earlier) below it. Wrong if the control is as good.

| Test (close) | Score frozen between the days | Sharpe | Control | Net $1M | Control | Original, net |
|---|---|---|---|---|---|---|
| #644 / #646 | slow evidence (#306) | 1.06 | 0.86 | 0.43 | 0.24 | 0.93 |
| #649 / #650 | opinions (#488) | 1.55 | 1.66 | 1.17 | 1.26 | 1.28 |
| #647 / #648 | larger peers (#395) | 1.10 | 1.15 | 0.76 | 0.82 | 1.16 |

**Wrong.** Waiting costs more than the better price brings, also for the slowest. Only pressure gains against the control. The known days are a source of P&L for a book that is there already, no time table for its trades.
*Fault of my kit, found here:* what my tables up to now call "liquid two thirds" was the liquid third.

## Cycle 4: what must an index fund trade, and is it known beforehand?

**Written before the looks.** The days are known, but also the trades: funds follow public rules.
- *Number of shares.* S&P and others bring the share counts up to date at the third Friday of the quarter months and publish them about a week before. Who issued shares must be bought, who bought back is sold. Before the day issuers up, buyers-back down, undone after it; nothing at other third Fridays.
- *Equal weight.* Funds that give each stock the same weight sell the winners of the quarter and buy the losers on that day. Losers better before, **winners better after it**.
- *Momentum funds* change at the end of May and November: what comes into the top is bought before and falls back after.
- *Russell lists* in June: who falls from the first to the second thousand is bought before, and back.
- *S&P 500*: added stocks fall after the day, deleted ones come back.

**Share counts: yes.** Own table (`a9`, `a10`; 75 looks), issuers (over 1% in 63 sessions) less buyers-back, bp: sessions -15 to -10: -12, -10 to -5: 6, **-5 to the day: 47 (t 3.1; 2012-17 38, 2018-23 57, 2020-23 73)**, 15 to 30 after: -50 (t -2.8); other third Fridays -2. Both legs (issuers 34, t 3.3; buyers-back -13, t -1.9), all three thirds (35, 47, 61), best June (89, t 4.6), 10 of 12 years. Not as written: stocks with large auctions on index days show less (11), not more, and measuring the demand in days of volume does not help.

| Test (close) | What | Sharpe | t | 12-17 / 18-23 | 2020-23 | Turnover | Net $1M |
|---|---|---|---|---|---|---|---|
| #825 | share change, five sessions before the quarterly index day | 0.98 | 3.2 | 1.22 / 0.91 | 1.15 | 3% | 0.38 |
| #827 | and before the Russell day | 0.98 | 3.1 | 1.28 / 0.87 | 1.23 | 4% | 0.28 |
| #828 | the other way round afterwards (sessions 6 to 30) | 0.66 | 2.2 | 1.01 / 0.45 | 0.37 | 5% | 0.21 |
| #826 | control: other third Fridays | -0.06 | -0.2 | -0.39 / 0.16 | 0.12 | | |

It lives in 20 days of a year and is strongest in the liquid third (1.13).

**S&P 500 and Russell** (own table, 35 looks): added stocks do nothing after the effective day, deleted ones don't come back. New: a stock added for its size **falls by 141 bp (t -3.4; 2020-23 -231) from the close of the first day after the news to the day the funds buy**: the jump on the news is too large. 64 cases in 12 years. Russell moves: nothing.

**Why do the moves after 15:45 come back?** (`a12`, 18 looks, 21 sessions; base 1.40) I had four guesses and three were wrong: the part made with the signed flow (1.25) is not much better than the part against it (0.85), what the night undid at once counts as much as what it did not (0.84, 0.85), and the habit of a year (0.82) counts beside the deviation from it (1.22). So it is no one-day hurry that is undone; rather a slow stream of buyers at the close that lifts some stocks for months. In units of the stock's risk 1.45, and then there is something in the liquid third as well (0.84).

**Equal weight: yes, and this is the best of the lot.** First look (`a13`, 14 series): losers less winners of 63 sessions, the 500: before the day 32 bp (t 1.9), after it -26 on the first day (t -4.5) and -38 in five (t -2.7); liquid stocks outside the 500 after it -74 (t -3.9); at the third Fridays of other months 20 and 4.
Then, with the predictions written into the script before the second look (`a14`, 17 series), winners less losers (outer fifths), five sessions after the quarterly day, bp:

| | (0,5) | t | 12-17 / 18-23 / 20-23 |
|---|---|---|---|
| **return of 63 sessions, all stocks** | **58** | 4.1 | 40 / 77 / 83 |
| liquid / middle / least liquid third | 40 / 67 / 58 | 2.5 / 3.8 / 3.2 | |
| return of 21 / 42 / 126 / 250 sessions | 14 / 44 / 48 / 39 | 1.0 / 3.0 / 3.3 / 2.6 | |
| control: third Fridays of other months | -5 | -0.5 | 14 / -23 / -26 |
| control: ends of other months / quarter ends / ten sessions later | 10 / -15 / -4 | 0.7 / -1.0 / -0.2 | |

Winners +32 (t 4.9), losers -26 (t -3.1); 11 of 12 years; half of it (31, t 4.9) on the first day. Everything I had written came true, also that the window of a quarter, the time between two changes of these funds, is the best.

**Momentum funds: half.** Before the day nothing, but what came into the top at the end of May and November falls by 56 bp against what left it in the five sessions after (t -2.7; since mid 2016 -76); end of February and August 0. 22 times only: too few to trade alone.

## Cycle 5: the round of the index days as one book, and three more flows with a known day

**Written before the test.** The three parts sit on different days: share changes in the five sessions before, the fade of the week on the day, the winners in the five after. They should add up like strangers: 0.98, 1.48 and about 1.3 make about 2.1. The control for the winners: 0.

**Who sells the winners? The trades show it** (`a16`, 32 looks; prediction written before: pushed down late on the day, back in the night). Winners less losers of the quarter, own part, bp (t):

| | day to 15:45 | 15:00-15:45 | 15:45-16:00 | auction | night after | next session | signed flow 15:45-16:00, bp of a day's volume |
|---|---|---|---|---|---|---|---|
| quarterly day (47) | -16 (-2.6) | -4.7 (-3.6) | -5.3 (-4.5) | -0.5 (-2.2) | **+8.5 (4.1)** | **+22 (4.5)** | **-47 (-6.2)** |
| other third Fridays (95) | 5 (1.2) | -0.1 | 0.5 | 0.1 | 2 (1.2) | 5 (1.3) | -5 (-2.3) |

On this day, and only on this day, somebody sells the winners and buys the losers, above all in the last minutes; the price gives way by about 22 bp and has it back a day later. That is the mechanism itself, not only its result. I am sure of this one. (Most of the way back is made in the session of Monday, not in the night, so it is slower than I thought.)
For the share counts the flow of the day shows nothing (11 bp of a day's volume, t 1.2). That story stands on the returns alone: half sure.

**Three more flows with a known day** (`a15`, 45 looks, expectations in the script):
- *Dividends are put back into the stock on the pay day*: no rise on the day (-3 to 0 bp). But up in the five sessions before (9 to 32 bp) and down in the five after (11 to 19, t 2.0 to 3.4). Sent to the lab as a book.
- *Companies may not buy back before their results*: nothing (Sharpe -0.4), and nothing for those who buy back much alone.
- *Low-volatility funds* (February, May, August, November): nothing; the control has the larger number.

**A general law? No.** (`a18`, 22 styles x 4 kinds of day, one test written before: the styles that are sold in the last 15 minutes of a known day do better in the five sessions after.) Correlation over the 88 pairs 0.0 for the next day, -0.2 for five days. So not every rule-bound sale is paid for; the market takes most of them without a lasting mark. What stands out is momentum on the quarterly Friday alone (flow -26, t -4.5; price -7.5; next day +30, t 4.1). One more piece for the share counts: companies whose shares grew over a year are bought in the last minutes of the quarterly day (+24, t 3.8; other month ends +11), the flow I missed above with the change of one quarter.

**What the round is worth at $1M** (own copy of the book with the lab's costs, `a17`, 30 looks; gross 1 on about 40 to 57 active days a year, 0 on the others):

| | Gross | 2020-23 | Net | 2020-23 | Net a year | bp per dollar traded / cost |
|---|---|---|---|---|---|---|
| winners after, all stocks | 0.94 | 0.90 | 0.56 | 0.64 | 0.6% | 12.5 / 5.2 |
| winners after, 300 stocks of the liquid two thirds | 1.18 | 1.30 | 0.80 | 1.03 | 1.3% | 23.5 / 7.7 |
| share changes before, liquid third | 1.12 | 1.43 | 0.79 | 1.15 | 0.8% | 13.0 / 3.9 |
| fade of the week on the day, all | 1.46 | 1.54 | -0.30 | 0.30 | | 4.3 / 5.2 |
| all three, liquid third | 1.57 | 1.68 | 0.79 | 1.08 | 1.4% | 6.6 / 3.3 |
| all three, 300 stocks with one-way costs under 4 bp | 1.67 | 2.09 | 0.79 | 1.48 | 1.7% | 7.9 / 4.2 |
| losers before the day added | 1.2 to 1.5 | | less | | | |

The winners' gain in the book is lower than the table of fifths promised (I had expected 1.3): ranks spread the bet over the middle, where there is little.

**What the lab said** (all at the close)

| Test | What | Sharpe | t | 12-17 / 18-23 | 2020-23 | Turnover | Net $1M, best half-life | Thirds: liquid / middle / least |
|---|---|---|---|---|---|---|---|---|
| #1025 | winners of the quarter, five sessions after the quarterly day | 0.95 | 3.2 | 0.92 / 1.01 | 0.89 | 3% | 0.53 (0) | 0.37 / 0.75 / 1.33 |
| #1026 | control: other third Fridays | -0.25 | | | | | | |
| **#1027** | the three parts as one book | **1.80** | 6.0 | 1.87 / 1.88 | 1.78 | 17% | 0.33 (0) | 1.10 / 1.25 / 1.87 |
| #1028 | fade of the last 15 minutes, 42 sessions, over volatility | 1.37 | 4.5 | 1.32 / 1.45 | 1.51 | 16% | 0.67 (5) | 0.53 / 0.78 / 0.88 |
| **#1038** | long the payers in the five sessions up to the pay day, short in the five after, by size of dividend | **1.62** | 6.4 | 1.89 / 1.32 | 1.32 | 50% | -1.66 | liquid 1.29 |
| #1039 | only the part after | 0.86 | 3.0 | 1.37 / 0.41 | 0.43 | 43% | -0.16 (60) | |
| #1040 | control: 25 sessions later | -0.32 | | | | | | |

The round has all 12 years above zero and no style behind it (1.86 after the styles), but 1.80, not the 2.1 I had written: the winners are weaker in a book of ranks. In all 2000 stocks it pays 0.33 after costs; the version for money is the one with 300 cheap stocks above. The pay day is the surprise: I had it down as a side question, and it has the highest t of all my tests. So it gets the last cycle.

## Cycle 6: the pay day closer

**Written before the look:** the rise is spread from the ex-day to the pay day and ends with it; the same stocks 21 and 42 sessions later show nothing; more where more is paid; bought above normal before the day, sold after it; a book of the larger dividends from the ex-day on pays for its trades.

Own analysis (`a19`, 41,000 dividends, 17 looks). Return beyond the usual factors, larger half of dividends, bp (t):

| Session | -10 to -6 | -5 | -4 | -3 | -2 | -1 | pay day | +1 | +2 | +3 | +4 to +9 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | none | 3.0 (2.9) | 0.7 | 3.8 (3.4) | 2.8 (2.3) | 2.7 (2.1) | -1.4 (-1.6) | -4.7 (-4.8) | -3.4 (-3.6) | -2.9 (-2.5) | none |

- Same stocks 21 or 42 sessions later: nothing. So it is the payment, not the middle or the end of a month.
- The larger half shows about twice as much as the smaller before the day and after it; but a book of the top fifth is no better.
- The flow is there, a little later than I had written: +14 and +18 bp of a day's volume in the two sessions before, **+40 on the pay day (t 5.5)**, +23 the day after, then normal; private investors buy on the pay day only (+9, t 5.9). Somebody else buys before them, and the price falls back while the money still comes in: others know the date.
- Wrong: the time from the ex-day to session -6 earns nothing, so there is no slower book.

| Own copy of the book, $1M | Gross | 12-17 / 18-23 | 2020-23 | Turnover | bp per dollar traded / cost | Net |
|---|---|---|---|---|---|---|
| five before, five after, liquid two thirds | 1.87 | 2.51 / 1.43 | 1.55 | 48% | 2.6 / 3.4 | -0.55 |
| from the ex-day to the pay day, five after, larger half | 0.59 | 1.52 / -0.10 | 0.06 | 28% | 1.4 / 3.3 | -0.79 |
| the same 21 / 42 sessions later (controls) | -0.30 / 0.29 | | | | | |

A true pattern that is smaller than its cost. Good for an input of a model and for the timing of trades in payers that are made anyway (buy before session -5 or after +3, sell on the last day before the pay day), not for a book.
