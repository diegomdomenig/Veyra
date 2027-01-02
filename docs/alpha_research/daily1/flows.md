# flows: who trades when, and what it leaves behind in prices

Gross Sharpe, 2012-2023, unless said. "Own analysis": a script of mine with a quick copy of the lab's book (rank book, neutral to industry, beta, volatility, size) or an event table of residual returns. Looks there don't count in the lab; I count them here.
Top-K book: 150 stocks long and 150 short at equal weight out of the more liquid two thirds, costs of the closing auction for $1 million (the owner's size since 2027-01-02, 11:00; before that the assignment said $100,000).

## What I believe now

(empty: nothing tested yet)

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
