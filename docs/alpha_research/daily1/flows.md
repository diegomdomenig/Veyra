# flows: who trades when, and what it leaves behind in prices

Gross Sharpe, 2012-2023, unless said. "Own analysis": a script of mine with a quick copy of the lab's book (rank book, neutral to industry, beta, volatility, size) or an event table of residual returns. Looks there don't count in the lab; I count them here.
Top-K book: 150 stocks long and 150 short at equal weight out of the more liquid two thirds, costs of the closing auction for $1 million (the owner's size since 2027-01-02, 11:00; before that the assignment said $100,000).

## What I believe now (2027-01-02, after nine cycles; 27 tests in the lab, about 900 looks of my own)

1. **The days around the quarterly index day (third Friday of March, June, September, December) are special; why, I do not know.** Before it companies with new shares rise, on it the moves of the day and the week go too far, and on the next session the winners of the quarter rise by 31 bp against the losers (t 4.9). One book of the three: **#1027, 1.80**, every year above zero, controls at or below zero.
2. **My explanation for it failed the test I had set for it** (cycle 7). Equal-weight funds do sell winners on that day, but stocks that no such fund holds come back just as much, more money did not mean more flow, and new shares count more where index houses hold little. An earlier version of this page said "I am sure". I was not entitled to that. The pattern is no known reversal, no rebound and not the week's fade in disguise.
3. **Signed flow as such says nothing that the price does not say**, in any cut.
4. **Reversal is paid on few days.** Plain 5-day reversal makes 45% of its P&L on 7% of the days. On the 202 known days the fade earns 1.5, on the others almost nothing; over after one day, and mostly in the least liquid stocks.
5. **The moves of the last 15 minutes, summed over two months, come back** (#1028, 1.37, 2020-23 1.51). Alike in both halves. Here too I know that, not why.
6. **Dividends move the stock around the pay day** (#1038, 1.62), by less than the trade costs, and only on the exact days.
7. **What it is worth:** the index-day round as an overlay of a quarter of the capital lifts the frozen book from 2.24 to 2.39 net (executable) and from 2.36 to 2.56 (auction), about half a percent a year, all of it since 2018.

**Not proven:** the lab's look-ahead check was pending for all of these when I last asked. Calendar shifts and the pay-day alpha are checked by hand, the pay-day alpha also rebuilt a second way; nobody else has rebuilt anything.

**Next questions:** (a) What else happens on the quarterly day, in all stocks? Expiry of index futures and options comes only then; that needs open interest, which we do not have. (b) Does the winners' day after it hold in a sample I have not seen? With no reason known, this is the only real test. (c) Who buys some stocks for months in the last 15 minutes?

**Faults:** the lab's impact is about twice too high on quarterly days and a fifth too low on ordinary ones (cycle 8). The quote sample has no quarterly day. My kit called the liquid third "liquid two thirds" in cycles 1 to 3 (marked there). The look-ahead check can't judge alphas on the 15-minute table with no date column (#506, #507). S&P 400 and 600 changes: no dated table of ours, so not tested.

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

On this day, and only on this day, somebody sells the winners and buys the losers, above all in the last minutes; the price gives way by about 22 bp and has it back a day later. That is the mechanism itself, not only its result. I am sure of this one. [**Wrong, see cycle 7**: stocks that no such fund holds show the same.] (Most of the way back is made in the session of Monday, not in the night, so it is slower than I thought.)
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

# Second assignment (2027-01-02, 12:15): need, cost, overlay, and the shifts of the pay day

## Cycle 7: does the real need of the funds say more than the plain return?

**Written before the looks.**
- *Equal weight.* A fund of money A with N stocks at equal weight must trade A/N x (1 - growth of the stock / mean growth of the fund's stocks since the last third Friday). Members from the funds' holdings (N-PORT) as known on the day, so 2020-2023 only, 16 times; for all years the S&P 500 members with the money of the S&P 500 equal-weight fund as 13F filers show it (from 2013). If the story is right: (1) the signed flow of 15:45 to 16:00 follows the need, also beside the plain return; (2) winners less losers after the day is larger among stocks such funds hold than among others; (3) need over the usual auction sorts better than the return; (4) the effect grows with the money. Wrong if stocks no such fund holds show as much: then it is something else about winners on this day.
- *Share counts.* Need = change of the shares x the part of the company that index houses hold (13F of the four large ones, as known) over the usual auction. Should beat the plain change. I am less sure: measured in days of volume it did not before.
- With 16 quarters only large differences can be seen. Years with more money are also the later years, so (4) can't be told from "later" for sure.

## Cycle 8: what does the auction of an index day cost?

**Written before the looks.** The lab takes the spread from volatility and volume and the impact from the usual auction. On index days I expect: the last-minute spread as usual or a little wider; the impact of our own order much smaller for the auction is larger (square root of 1.6 to 6: 0.4 to 0.8 of it); and the price of the whole auction further from fair: the move from 15:59 into the auction and back to the next morning larger than usual. That last one is a cost only for those who trade with the crowd; our round trades against it on the day, and with nobody in the days before and after.

## Cycle 9: the index-day round on top of the frozen book

**Written before the looks.** Book: P6, version 1, $1 million, settings as frozen. Overlay: the three parts in 300 cheap stocks as in cycle 5 (`a17`), not changed, at 25, 50 and 100% of the capital on its days; the orders of both are netted. Two ways to trade, as on the page of the book: auction, and executable (decided 15:30, filled 15:50 to 16:00; no stock that is hard to borrow).
- The two are nearly strangers (correlation 0.1 to 0.2; the slow scores earn more after the known days too). P6 makes net 2.36 in the auction with 1.7% volatility, the overlay 0.79 with about 2.1% at 100%. Strangers add up to 2.49 at best, near a quarter to a third of the capital. So I expect +0.1 in Sharpe and 0.4 to 0.9% a year at 25 to 50%; at 100% no gain in Sharpe.
- Netting saves little, for P6 trades 4% a day.
- In the executable way less: the day's fade lives from the last quarter of an hour, and the whole half spread is paid. The overlay may be worth nothing there.

## Cycle 7, results: the pattern stands, my explanation of it falls (`e4`, about 75 looks)

38 to 40 equal-weight funds (S&P 500 and its sectors, Nasdaq-100, the State Street industry funds) hold 1,570 stocks with 33 bn in 2020 and 83 bn in 2023; on a quarterly day they trade 2.2 to 4.6 bn. That is 0.15 of a usual auction for the median stock, over 2 for every tenth.

**Equal weight, 2020-2023, 16 days.** Slope on the past return of 63 sessions, neutral to industry and styles, bp for 10% more (t):

| | signed flow 15:45-16:00 | next session | five sessions |
|---|---|---|---|
| held by such funds | -5.9 (-2.3) | 15.1 (5.0) | 17 (1.8) |
| **held by none of them** | -0.9 (-0.3) | **17.8 (5.3)** | **28 (3.0)** |
| held by none, liquid two thirds | -3.6 (-1.1) | 21.1 (4.9) | 24 (2.0) |
| other third Fridays, held / not held | -3.1 / -2.8 | -1.2 / 1.3 | -7 / -8 |

All 47 days: S&P 500 members 10.8 (4.6), all others 8.2 (4.4) on the next session.
- I had written: wrong if stocks that no such fund holds show as much. They do. The funds are visible in the trades (the late flow against winners is larger where they hold, and largest in S&P 500 members: -23, t -7.4), but the price comes back where they do not trade as well. **So they are not the reason for the return, and "I am sure of this one" in cycle 5 was wrong:** I had shown that somebody sells and that the price comes back, not that the one causes the other.
- Need over the usual auction does not sort better than the plain return: flow -41 (t -2.1) for the return and -6 (-0.4) for the need when both are in; the five sessions 32 (0.8) and 41 (1.7). 16 days can't decide this.

**Share counts, 41 days from 2013** (sessions -5 to 0, bp): change over 1%: 49 (t 3.2). Stocks of which the four index houses hold much 10 (0.7), little **59 (3.4)**; need over one usual auction 31 (2.5), over three 34 (2.4); both in one regression: change 145 (2.6), need -68 (-1.4). The contrary of what index demand would do. This story is down too; the pattern (nothing at other third Fridays) is as good as before, but without a reason it deserves less trust.

## The shifts of the pay-day alpha #1038 by hand (`h1`, `h2`)

- Nine days between 2012 and 2023: the row of a day is the same to the last value when only dividends declared before that day are given.
- 2,158 of 368,673 rows may be used on or before their declaration date. Those are rows whose declaration date is later than the ex-day (an error in the source); all are first used on or after the ex-day, when everybody knows. And the alpha opens a position only after the ex-day.
- Rebuilt in a second way, by counting sessions from the raw table: 1.97 against 1.99 in the same quick book, correlation 0.987.
- Read by eye, e.g. pay day 2014-10-22: long at the closes of 14 to 20 October, nothing on the 21st, short from the close of the 22nd to the 28th. The last long position is closed a session before the pay day.
- **It hangs on the exact day:** one session later 0.89, two later 0.0. That fits the profile by sessions.
- Not checked: whether the source corrects pay dates afterwards.

## Cycle 7, second part: money over time, and is it something else? (`e6`, `e7`, about 45 looks)

**Money** (13F filers' shares of the S&P 500 fund and six industry funds, 42 quarters, known 46 days after the quarter's end): from about 4 bn in 2013 to 41 bn in 2023. The return after the day rises with it a little (27 bp for a standard deviation, t 1.7), no better than with the calendar (25, t 1.6); with little money 38, with much 73. But the **flow against the winners became smaller, not larger**: -78 bp of a day's volume with little money, -31 with much. And quarters with more flow don't have more return after (correlation 0.06). Against the story once more. (My first run took values instead of shares and gave 200 bn: filers mix dollars and thousands. Thrown away.)

**Is it something we know already? No.** Bp per standard deviation, neutral, 47 quarterly days (t):

| | next session: alone | beside the other three | five sessions, beside |
|---|---|---|---|
| return of 63 sessions | 13.2 (4.4) | **12.5 (4.4)** | 21.9 (3.7) |
| today's move | -5.8 (-2.2) | -5.0 (-2.2) | -9.2 (-1.7) |
| the week before | -7.3 (-2.7) | -6.3 (-2.6) | -25.7 (-2.0) |
| 15:45 to 16:00 | -6.2 (-3.5) | -5.7 (-3.6) | -11.1 (-2.5) |

Four separate sources on one day; at other third Fridays all four are near 0 on the next session. When winners fall by 10 to 60 bp on an ordinary day, they make +1 the next day (829 days), not +31. And on quarterly days it does not matter whether they fell before (+31.0) or rose (+31.8). So it is no rebound either: **the day after the quarterly day is a good day for winners, and I do not know why.** Session by session: day itself -21 (t -2.9), next +31 (t 4.9), then 0, 6, 2, 10: two thirds sit in one session.

## Cycle 8, results: what the auction of an index day costs (`e5`, about 50 looks)

| | auction over the mean of 21 days, liquid / middle / least | impact, times the lab's | last trade to auction, bp | of it back in the night |
|---|---|---|---|---|
| quarterly day | 4.0 / 5.1 / 6.0 | **0.53 / 0.49 / 0.46** | 4.5 / 5.4 / 8.6 | 25 to 29% |
| Russell day | 2.7 / 4.1 / 5.2 | 0.65 / 0.55 / 0.51 | 4.2 / 5.2 / 7.8 | 42 to 59% |
| month end | 1.5 / 1.4 / 1.5 | 0.85 / 0.89 / 0.88 | 3.3 / 4.3 / 6.9 | 22 to 39% |
| all ordinary days | 0.75 / 0.72 / 0.73 | **1.21 / 1.24 / 1.24** | 2.7 / 4.0 / 6.3 | 19 to 27% |

- **The lab overstates the impact on quarterly days by about two (stable in every year, 0.45 to 0.56), on month ends by an eighth. On ordinary days it understates it by a fifth**, because its usual auction is a mean that contains the few huge ones; a median would be right for most days. This rests on the square root law; I measured auction dollars, not our own fills.
- **Spread of the last five minutes: no difference that I can see.** But of the 144 days with quotes 8 are month ends, one is a Russell day and none is a quarterly day. Month ends: 1.5 / 2.8 / 5.5 bp against 1.6 / 2.7 / 4.9 on other days; the one Russell day 1.5 / 3.1 / 7.0.
- **The price of the auction itself is further off**, by 1.3 to 1.7 times, and a quarter of that is gone by the morning. For us that is noise with no sign, unless we trade with the crowd: who buys with the last flow (outer tenth) on a quarterly day loses 8.5 bp in the night (t -10) and 5.9 in the session, on ordinary days 2.3 and gains 3.0. The round's fade stands on the other side.

## Cycle 9, results: the round on top of the frozen book (`o1`, 32 books)

P6 alone comes out as on its page (2.84 > 2.36 and 2.76 > 2.24). $1M, net of costs and borrowing, orders netted:

| | auction: net | 12-17 / 18-23 / 20-23 | % a year | executable: net | 12-17 / 18-23 / 20-23 | % a year |
|---|---|---|---|---|---|---|
| P6 | 2.36 | 2.58 / 2.34 / 2.59 | 4.1 | 2.24 | 2.59 / 2.11 / 2.46 | 3.7 |
| overlay alone, 100% of the capital | 0.67 | -0.45 / 1.29 / 1.32 | 1.4 | 0.59 | -0.42 / 1.17 / 1.23 | 1.2 |
| **P6 + 25%** | **2.56** | 2.56 / 2.70 / 2.92 | 4.7 | **2.39** | 2.51 / 2.41 / 2.74 | 4.2 |
| P6 + 50% | 2.45 | 2.25 / 2.71 / 2.91 | 5.1 | 2.27 | 2.21 / 2.42 / 2.72 | 4.5 |
| P6 + 100% | 1.99 | 1.46 / 2.41 / 2.58 | 5.6 | 1.83 | 1.46 / 2.15 / 2.39 | 4.9 |
| P6 + 50%, impact as measured in cycle 8 | 2.48 | 2.30 / 2.74 / 2.93 | 5.2 | 2.30 | 2.25 / 2.45 / 2.74 | 4.6 |

- As written: strangers (correlation 0.04 and 0.05; 0.1 on the overlay's days), best near a quarter of the capital, +0.15 to +0.20 in Sharpe and 0.5 to 0.6% a year. A quarter was not chosen from a flat region: I tried three sizes and one is the best.
- **Everything it adds comes from 2018 on.** In 2012-17 the overlay loses after costs, and the book with it is no better than without. By year at 50%, executable, %: 0.3, -0.4, -1.0, 1.3, 0.2, -0.9, 2.2, 0.1, 2.8, 2.0, 3.0, 0.3. I do not know if that is the growth of the effect or luck.
- Netting saves nothing (1.10 against 1.11% a year): P6 trades too little. The executable way costs the overlay less than I feared (gross 1.58 against 1.60).
- The measured impact adds only 0.03: most of what the round pays is half spread, and it pays much of it on days that are not quarterly days.
- The day's fade is the weakest part after costs (0.22 and 0.15 alone): without it 6 to 7% traded a day in place of 18%, and at 50% the same Sharpe (2.42 and 2.27).

# Third assignment (2027-01-02, 12:55): how to use fast signals whose own trades are too dear

Groundwork for version 3 of the book. Everything beside version 1, P6, $1 million, settings as frozen; the frozen code is used as it is, from outside. 2012-2023.

## Cycle 10: P6 with an impact that goes by the kind of day

**Written before the look.** P6 trades 4% a day in 130 orders, about $300 each. Impact goes with the root of the order, so at this size the spread and the borrow fee should be most of the cost, and the correction should move the net Sharpe by less than 0.05.

## Cycle 11: fast signals as timing of trades that are made anyway

**Fixed before the look.**
- *Signals*, high gross and poor net in the lab, different from each other (the lab's gross / turnover / net at $1M): #874 reversal of five days without report and news (1.41 / 59% / 0.48), #1038 pay day (1.62 / 50% / -1.66), #974 styles of tomorrow (1.90 / 132% / -0.78), #279 round of a release (1.76 / 77% / -0.19), #1019 moves of linked companies (1.74 / 60% / 0.50). And the plain mean of the five, prepared like members of the book: that one is the main case, the single ones show where it comes from. All were found on these years, so all gains here are too large.
- *Waiting.* P6 wants to trade a stock. If the signal is in the third that is against the trade, it waits, at most k days in a row; then it trades in any case. k = 3 and 10.
- *Waiting and sooner.* The same, and when the signal is in the third that is for the trade, the edge of the cost band is halved.
- *Priced.* The cost of a dollar traded (half spread and impact) is lowered by what the signal expects of the stock over the next five sessions in the direction of the trade, raised when it is against. What it expects: the slope of the five-session return on the signal, mean of the years before (from 2013 on; nothing in 2012). One number a year, no other setting.
- *Control:* the same rules with the signal as it was 97, 211 and 331 sessions earlier: as persistent, as many stocks, but out of date.
- *Plain way:* the signal as an eleventh member of the mix with a weight of 0.5, 1 and 2 members; the frozen cost band decides.
- *Two ways to trade:* auction, and executable, where I let the fast signal be of 15:45 (fills are 15:50 to 16:00), while the book decides at 15:30.
- **I expect:** waiting with a right signal +0.1 to 0.15 net at the same trading; with a stale one 0 or a little less (waiting saves no cost, it delays). The priced form best, for it knows the size. The plain way gains more gross and pays most of it back: near 0 in net at weight 1, below 0 at 2. Wrong if stale signals gain as much, or if the plain way wins.

**Cycle 12, written after seeing the auction rows of the mean of five, the quiet reversal and the pay day, before the next look.** Waiting loses, pricing and membership gain; but pricing gains a little with an out-of-date signal as well (+0.1 to 0.25% a year with 2.2% more trading). So part of it may be only that P6 trades too little. Fixed now, mean of five, both ways:
- *Yardstick without a signal:* P6 with its band at 0.7 and 0.5 of the width. I expect +0.05 net. What pricing adds beyond the band with the same trading is the signal.
- *Both together:* member at 0.5 and priced. I expect a little more than each alone, not the sum.
- *New years:* a signal that is half as good as in the lab: half of it is true, the rest is the signal of 97 sessions ago. The expected gain per unit still comes from the full signal of the years before, as it would in life. I expect half of the added return and a t near 2.
