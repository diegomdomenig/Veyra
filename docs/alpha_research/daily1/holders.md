# Notebook: holders (who holds, buys, sells and shorts a stock)

Newest cycle last. Gross, neutral to industry, beta, volatility and size, close to close, unless said. "Own scorer" = my copy of the lab's steps (`hs.py`, scratch folder `round1/holders`), flat costs of 3.5 bp a side plus borrowing (0.5% a year, 4% for stocks with short interest of 15% of the shares or 10 days of volume, known from 2018). "09-11" are the years before the lab's window, October 2009 to 2011: nobody has looked at them, so they are a small fresh test.

## What I believe now

**1. Hedge funds know something, other institutions don't.** The same arithmetic on every list, each from the day it is public: net change of weight 1.13 for hedge funds, 0.15 for all others together (own scorer). Three ways to count it in the lab: shares added #473 1.18, weight of what was bought #486 1.15, net change of weight #487 1.22. About 5% turnover.

**2. It is knowledge about the company's numbers.** 3% of the days (releases) give 31% of the gain, ten times as much per day as the others. On the release day 31 bp lie between the best and the worst third of the opinions, 36 since 2020. Nothing creeps in before the day. Against it speaks cycle 1: the trades hedge funds were forced to do by money coming in were as good as the chosen ones in 2018-23 (1.10), so part of it may be the kind of company they own.

**3. Opinions of different people add up.** Hedge funds, the short share of the volume (126 days) and, with a minus, what all other institutions took up: each works with the others held constant. Mean of five slow lines **#488: 1.93** (2.02 / 1.96; 2020-23 2.15; after styles 1.83; both sides; no losing year; net at $1M 1.28). It is 2.5% a year on a gross of 1, chosen after seeing its parts: an upper limit.

**4. The other institutions are wrong, not their sellers right** (second round; my first version of this point was wrong). No group that sells to them knows anything except hedge funds: not founders, officers, private investors, nor the company itself. What they add over a year, sold, earns #499 1.10 (2020-23 1.51), a third of it on release days; only their trades against the price (bought what fell, cut what rose) are wrong, those with it cost them nothing. In the mean of five it is a little better than the last quarter alone: #501 2.04, net at $1M 1.47.

**5. The opinion decides what becomes of bad news on the second session.** Cash given up where the opinion is against it: #502 3.70 (18-23 3.18, 20-23 2.58), net at $1M 1.66 against 1.45 for #476. About as good as the cash and the opinions held side by side, and a little of it is new since 2018. The sign of the release's own move adds nothing (#504).

**6. Reports of single people are taken up in one day, mostly in the opening price**: insider purchases +103 bp on the day, 70-80% of it before one can trade. Real, and not payable (#470: 3.35 at the open, 146% turnover, far below zero at $1M).

**7. Nothing in:** forced trades of funds (they are not undone), skill of single filers (does not last), private investors over half a year, insider trades as a slow score, the level of short interest, timing the opinions to the expected release day, activists (too few).

## Cycle 1: do they trade because they want to, or because they must?

**Before the start.** #377 (shift to hedge funds) uses holdings 48 days after the quarter. In February 2015 the last day for filing fell on a Tuesday after a holiday, and half of the hedge funds (306 of 687) are missing with that rule: the "shift" of two quarters is an artefact there. With 50 days all are in. I use 50 days and, for every change, only filers present in both quarters, without lines marked as suspect or larger than half of the company.

**Question.** A fund that gets money buys more of what it has; one that loses money sells what it has. Nobody has an opinion then. The rest of its trades are chosen. Are chosen trades followed by prices, and forced ones undone?
**How.** For each filer: flow = net purchases in the quarter over the value held before (bounded at 50%). Forced trade in a stock = flow times what it held. Chosen = the change of its shares less the forced part. Summed over the filers of a kind, over the shares all institutions held before. Kinds as known at the time: hedge and private funds (HF), advisers of mutual funds (MF), other advisers (OT), no adviser matched, mostly banks, insurers, the giants (NA). "Fast": above the median of turnover over its last four quarters.
**Expected.** (1) HF chosen 0.8 or more, HF forced zero or below. (2) What all are forced to do is undone: sold, 0.4, strongest in MF. (3) Chosen trades of MF and OT: nothing. (4) Fast funds' choices say more than slow ones'.
**Wrong if** HF forced is as good as HF chosen: then it is not knowledge but the style of stock such funds own.

**Results** (own scorer, 13F text files used before May 2013, half-life 0, one line per quarter; 15 scores, then 6 ways to count the same shift).

| Per shares of all institutions | 2012-23 | 12-17 / 18-23 | 2020-23 | 09-11 | Long / short side |
|---|---|---|---|---|---|
| shift to HF, same filers only | 0.55 | 0.59 / 0.53 | 0.86 | 0.65 | 0.41 / 0.31 |
| HF chosen | 0.36 | 0.75 / 0.05 | 0.13 | 0.42 | |
| HF forced | 0.51 | -0.24 / **1.10** | 1.36 | -0.60 | |
| MF chosen | **-0.59** | -0.51 / -0.65 | -1.18 | **-2.91** | -0.19 / -0.69 |
| MF forced | -0.10 | -0.41 / 0.09 | 0.41 | -0.02 | |
| OT chosen / forced | 0.17 / -0.22 | | 0.14 / -0.46 | | |
| NA chosen / forced | -0.46 / 0.10 | -0.46 / -0.48 (chosen) | -0.92 / 0.39 | 0.21 / -1.14 | |
| all chosen | -0.54 | -0.33 / -0.70 | -1.27 | -0.76 | |
| all forced, sold | -0.34 | -0.08 / -0.55 | -1.01 | 0.97 | |
| fast / slow funds' choices | -0.12 / -0.58 | | -0.84 / -0.79 | 0.52 / -1.50 | |
| HF fast / slow choices | 0.41 / -0.29 | 0.74, 0.16 / -0.08, -0.45 | 0.17 / -0.52 | | |

**What it means.** My story is wrong. (1) Forced buying of hedge funds did as well as chosen buying, since 2018 much better. (2) Forced trades of the others are not undone, they go on if anything. (3) Not nothing: what mutual funds and the giants *choose* to buy does worse afterwards, in every period, and it is the one line that is also strong in the fresh years. Only (4) is right, and weakly.

**And #377 is more fragile than it looked.** The same score, counted in six ways: known after 48 days 0.89 (the lab's 0.95); after 50 days 0.62; only filers of both quarters 0.56; suspect lines out 0.62 to 0.65. Two days of delay cost a third. That is odd for something that is held for three months, so I looked when it is paid.

**When is it paid?** bp a day on gross 1, by session after the filing deadline (45 days after the quarter's end), t over the 48 quarters of 2012-23 in brackets; known lists only:

| Sessions after the deadline | -10 to -1 | 1 | 2 | 3 | 4-5 | 6-10 | 11-21 | 22-42 | 43-63 |
|---|---|---|---|---|---|---|---|---|---|
| 2012-23 | 0.5 (1.4) | **3.1 (2.8)** | **2.1 (2.4)** | **4.0 (4.2)** | **1.6 (2.1)** | 0.6 | 0.5 | 0.4 (2.3) | 0.0 |
| 2020-23 | -0.5 | **6.2 (3.5)** | 1.0 | **4.6 (2.8)** | 2.3 | 0.5 | -0.3 | 0.9 (3.1) | 0.0 |

More than half of a quarter's P&L comes in the first five sessions. So it is hardly a slow truth about companies: **somebody reads the lists and buys** in the days after they are out. That is the next question. (Looks so far: 21 scores, one clock with 3 x 4 x 12 cells.)

## Cycle 2: the day the lists come out

**Question.** Is it the publication itself? 13F lists of hedge funds are copied by newspapers, web pages, funds of copied ideas. Then it must hang on the day *each* list became public, not on the quarter.
**Expected.** (1) Own return of stocks that a hedge fund newly holds with 1% or more of its list, in the sessions after its own filing: positive on days 1 to 5, at least 10 bp in all, and little before. (2) Larger for large positions (5% and more), for new ones than for old ones, for funds with few stocks. (3) **Controls:** the same lists' unchanged positions, and new positions of other advisers and banks: about nothing. (4) Closed positions: negative, smaller (nobody is told to sell what he doesn't have). (5) If it is copying, part of it comes back later; if it is news about the company, it stays.
**Wrong if** old positions do as well as new ones, or the other advisers' lists do as well as hedge funds'.

**First look** (own event study, `c2b.py`: 1.1 million lines of 1% or more of a list; own return in bp, mean over the quarters 2012-23, t in brackets; 23 rows).

| Lines of a list, by sessions since the list could first be used | 20 to 6 before | the day itself | 1-10 after | 11-21 | 22-63 |
|---|---|---|---|---|---|
| **HF, new, 1% of the list or more** | 12 (2.0) | 2.7 (2.0) | **17** (3.4 on day 1, t 3.4) | 5 | 18 |
| of these, list of $1 billion or more | 8 | 5.0 (2.5) | **25** | 12 | 16 |
| of these, 5% of the list or more | 22 (2.5) | 3.2 | 20 | 7 | 16 |
| of these, lists with at most 50 stocks / more | 16 / 3 | 3.1 / 2.1 | 21 / 9 | 6 / 1 | 18 / 17 |
| HF, more than half added | 13 | 1.1 | 12 | 6 | 27 |
| control: HF, unchanged | 3 | 1.2 | 6 | 0 | 15 |
| HF, sold all / sold a third or more | 3 / 5 | 0.6 / -0.7 | 1 / 5 | 5 / 2 | 10 / 20 |
| control: new in lists of MF / OT / NA | 4 / -1 / -2 | 1 / 0 / 2.5 | 9 / 1 / 8 | 1 / 5 / 5 | 13 / 15 / 17 |
| HF new: 2010-11 / 12-17 / 18-23 / 20-23 | 16 / 7 / 17 / 18 | -2 / 3 / 2 / 3 | 8 / 11 / 23 / **31** | -8 / 11 / -2 / 9 | |

Predictions: (1) yes, 20 bp with the day itself, little in the week before. (2) New more than old: yes; few stocks: yes; 5% against 1%: no more; the larger funds more than the small ones (not foreseen, but what copying would look like). (3) Controls: half or less. (4) Closed: nothing, they don't fall. (5) Nothing comes back in three months. So it is real, it is tied to the publication, and small: 20 bp on the days after one list. It has grown.

**As books** (own scorer; each list counts from the day it can be used, for 10 or for 66 sessions or until the fund's next list; 12 scores).

| Score | 2012-23 | 12-17 / 18-23 | 2020-23 | 09-11 | Turnover | Net, all / 2020-23 |
|---|---|---|---|---|---|---|
| shares HF added, 66 sessions | 0.80 | 0.85 / 0.79 | 0.99 | 1.28 | 5% | 0.08 / 0.33 |
| the same, first 10 sessions only | 0.38 | 0.61 / 0.19 | 0.33 | -0.24 | 38% | below 0 |
| shares the others added, 66 sessions | **-0.80** | -0.84 / -0.81 | -1.14 | -0.73 | 7% | |
| **number of HF that hold it newly with 1%+, 66 sessions** | **1.06** | 0.52 / **1.48** | **1.68** | 0.38 | 5% | 0.54 / **1.21** |
| the same, first 10 sessions only | 0.59 | 0.65 / 0.54 | 0.56 | 0.73 | 32% | -0.44 |
| controls, 10 sessions: HF unchanged / HF closed / others new | -0.10 / -0.08 / 0.26 | | 0.40 / 0.42 / 1.07 | | 32% | |

**What it means.** The days after the lists are real but not a book of their own: between the deadlines only odd lists come in, and the trades cost more than they bring. The gain of the publication is had for nothing by a slow book that simply takes each list on its day. And counting *decisions* (a fund puts 1% or more of its money into something new) beats counting shares, above all since 2018. It is another thing than the shift (correlation 0.31).

## Cycle 3: opening a position

**Question.** Is a new position of 1% a decision that says something, or does the number only mark stocks that hedge funds like to trade?
**Expected.** (1) The number of funds that *closed* a 1% position, same window: zero or negative. If it is as positive as the number of new ones, it is attention, not opinion. (2) Funds that hold it unchanged: 0.5 at most. (3) New less closed is at least as good as new. (4) New positions of MF, OT, NA: 0.3 at most. (5) Neighbours 0.5% and 2% about as good as 1%. (6) Funds with few stocks more than funds with many.

**Results.** Own scorer first (16 scores), then five of them in the lab (#437 to #441; there a list counts also when it comes late, up to 85 days after the quarter; first try #432 to #436 stopped on a mistake of mine).

| Test (close) | Gross | 12-17 / 18-23 | 2020-23 | After styles | Long / short | Low / mid / high liquidity | Turnover | Net of 5 bps / $1M |
|---|---|---|---|---|---|---|---|---|
| **#437 HF that newly hold it with 1%+** | **1.08** | 0.52 / 1.50 | **1.67** | 1.00 | 0.96 / 1.04 | 0.05 / 0.32 / **0.94** | 5% | 0.50 / 0.61 |
| #438 control: HF that closed 1%+ | 0.29 | -0.13 / 0.59 | 0.69 | **-0.02** | | | 5% | |
| #439 control: HF that keep 1%+ | 0.58 | 0.50 / 0.66 | 0.67 | 0.30 | | | 4% | |
| **#440 shares HF added, list by list** | **1.18** | 1.32 / 1.09 | 1.07 | **1.38** | 0.89 / 0.47 | 0.56 / 0.65 / 0.61 | 5% | 0.53 / 0.61 |
| #441 shares the others added, sold | 0.69 | 0.62 / 0.77 | 1.07 | 0.89 | 0.90 / 0.24 | 0.98 / -0.07 / 0.47 | 7% | 0.30 / 0.37 |

Own scorer only: neighbours 0.5% 1.05, 2% 0.95, any size 0.79; funds with at most 50 stocks 1.13, with more 0.71; lists of $1 billion 1.02, smaller 1.02; new less closed 0.56; new positions of MF 0.50, OT 0.14, NA 0.49.

**What it means.** The opening of a position is an opinion: closing says nothing after styles (1), keeping little (2), the others' new positions half or less (4), neighbours agree (5), few stocks say more (6). Wrong was (3): new less closed is worse than new alone. Selling has many reasons, as with insiders. #437 is the first slow score here that is made in the **liquid** third. It is weak in 2012-17, and 2015 and 2016 are below zero.

## Cycle 4: when two who know disagree

**Question.** Hedge funds that add a stock and short sellers who sell it look at the same company. What happens when both say the same, and when they contradict each other? And insiders, and private investors?
**Two rival stories.** (a) *Two independent opinions:* the effects add up, the corners agree/agree are best and worst, disagreement is in the middle. (b) *One trade in two accounts:* funds that buy the stock and short it elsewhere (convertible bonds, pairs, mergers) show up in both; then HF buying with high shorting says nothing, and HF buying says most where shorting is low.
**Expected:** (b) for hedge funds against shorts, (a) for insiders against shorts, with insiders winning (they know, the shorts guess). Private investors over half a year: what they buy falls behind, more so when shorts are against them.
**How.** Own return of the next day in the cells of thirds by thirds, 2013 to 2023; no books yet. Seven tables of 6 to 9 cells in four periods.

(Check on #440 before: my own count of the same thing gave 0.80 to 0.87, the lab 1.18. With the lab's file in my scorer it is 1.17, so the scorers agree. Suspect lines in or out: no difference. Late lists: +0.07. What is left is that my first table held only stocks that were members in the last half year, the lab's file every stock. The count of new positions does not care: 1.06 to 1.08 in all versions. I trust the count more than the shares.)

**Results.** Own return of the next day in bp, 2013-23 | 18-23 (t by days of the first number):

| | short share low | middle | high |
|---|---|---|---|
| HF added, low third | 0.84 (2.6) \| 0.66 | -0.92 (-3.2) \| -0.86 | **-1.15** (-3.4) \| -1.09 |
| middle | 0.18 \| -0.02 | -0.26 \| -0.13 | -0.77 (-2.7) \| -0.47 |
| high | **1.28** (4.2) \| 1.37 | 0.82 (2.8) \| 0.69 | 0.05 \| -0.18 |
| no HF opened a position | 0.45 \| 0.19 | -0.74 (-3.0) \| -1.17 | -0.96 (-3.4) \| -0.93 |
| one or more did | **1.01** (3.9) \| 1.02 | 0.40 (1.7) \| 0.82 | -0.21 \| -0.15 |
| insiders did not buy in half a year | 0.69 (3.1) \| 0.55 | -0.16 \| 0.03 | -0.80 (-3.5) \| -0.71 |
| insiders did | 0.98 (2.5) \| 1.02 | -0.11 \| -0.62 | -0.18 \| -0.18 |

Private investors' net buying over half a year: no order at all, neither alone nor beside shorts or hedge funds.

**What it means.** Story (b) is wrong: HF buying says *least* where shorting is low (spread 0.4) and more where it is high (1.2 to 1.7). The opinions are independent and add up: both against a stock is the worst, both for it the best, and where they contradict each other nothing is left. So the plain sum of ranks is the right form and no interaction is needed. Insiders who buy against heavy shorting take away most of the loss, but don't turn it around. 20-23 has the same order.

**So, one test to follow:** mean of ranks of new positions, shares added (both hedge funds) and the short share of 126 days, sold. Expected: 1.6 gross, 1.3 in 2018-23. And the same with what the others added, sold (they are the other side of the trade): a little better. The parts were chosen on the same years.

**Results** (own scorer 13 scores; two sent to the lab).

| Mean of ranks | 2012-23 | 12-17 / 18-23 | 2020-23 | 09-11 (fresh) | Long / short | Turnover | Net 5 bps / $1M | 18-23, 20-23 without shorts dear to borrow |
|---|---|---|---|---|---|---|---|---|
| new + added | 1.49 | 1.23 / 1.71 | 1.81 | 0.37 | 0.99 / 1.40 | 5.5% | | 1.36, 1.54 |
| **#463 new + added + short share** | **1.65** | 2.12 / 1.47 | 1.45 | 1.44 | 1.53 / 1.59 | 5% | 1.05 / 1.17 | 1.34, 1.39 |
| **#464 the same + others added, sold** | **1.73** | 1.96 / 1.67 | **1.77** | **1.61** | 1.62 / 1.55 | 6% | **1.07 / 1.18** | **1.58, 1.76** |

#464 after the styles 1.61, after momentum and reversal 1.68; low / mid / high liquidity 1.45 / 0.31 / 1.19; no losing year (2015 0.1, 2018 0.2, 2020 0.4). Insiders' buying 0.25 (half a year) and 0.29 (a month), their selling -0.03, short interest over shares 0.08, private investors' buying 0.20 (half a year, 0.51 / -0.04): nothing, as "factor" found.

**What it means.** As expected, and the fresh years agree: 1.61 in October 2009 to 2011, on worse data (hedge funds are hardly marked before 2012, so there it is mostly shorts and "others"). Borrowing is no objection: without the shorts that are likely dear the book is as good. The middle third of liquidity stays weak in all of these; I have no reason for it.

## Cycle 5: what is in the short volume?

**Question.** The short share is weaker since 2018, with losses in 2018 and 2020. The file holds trades off the exchanges. When a private investor *buys*, his order goes to a wholesaler, who sells him shares he often doesn't have: a short sale in this file, and no opinion at all. From 2018 to 2021 private trading boomed. So the share is a mixture: opinion, and private buying.
**Expected.** (1) The short share rises with retail buys over the file's volume, and not with retail sells. (2) Short share with that part taken out is better by 0.2 or more, and the gain lies in 2018-23. (3) Control: retail buys over the file's volume, alone, sold: nothing. (4) Second cut, by day: a wholesaler or market maker sells short when others buy, that is on days on which the stock rises; who sells short into a fall wants to be out. So the share on falling days says more than that on rising days.
**Wrong if** the clean share is no better in 2018-23.

**Results** (own scorer, 9 scores, 126 days, sold).

| | 2012-23 | 12-17 / 18-23 | 2020-23 | 09-11 |
|---|---|---|---|---|
| short share as it is | 1.02 | 1.79 / 0.65 | 0.59 | 1.56 |
| retail buys and sells taken out | 0.97 | 1.60 / 0.68 | 0.64 | 1.23 |
| rest after a regression on retail buys and sells | 1.04 | 1.69 / 0.75 | 0.70 | 1.33 |
| control: retail buys over the file's volume | 0.07 | 0.98 / -0.52 | -0.83 | 1.23 |
| falling days / rising days | 1.03 / 0.95 | 0.71 / 0.56 (18-23) | 0.68 / 0.48 | 1.29 / 1.61 |

**What it means.** (1) is right: one share more bought by private investors is 0.3 to 0.5 shares more in the short file, one sold is none (2010-20; gone in 2023). But (2) is wrong: taking it out changes nothing (+0.1 since 2018), because across stocks over half a year it is a small part. (4) has the right sign and no size. The weak years are not a matter of dirt in the file. I leave the short share as it is and don't come back to it.

## Cycle 6: who among the holders knows?

**Question.** "Hedge fund" is a label. Is there anything in a holder's own past that tells whether his next purchases are worth following? If yes, the kind of adviser would not be needed.
**How.** For each list: what its new positions of 0.5% and more, and its whole list, earned by themselves (own return, equal weight) in the 60 sessions after publication. Skill of a holder at his next list = mean over his last 12 lists, at least 6, over its standard error; only windows that are over. Then the number of new positions of 1% from holders in the best and in the worst third, of all kinds and within hedge funds.
**Expected.** Little: most studies find weak persistence. Best less worst third 0.3 to 0.5, and best hedge funds no better than all. Other traits: few stocks in the list more than many (seen in cycle 3), long history no matter.
**Wrong if** best and worst are equal: then following single holders makes no sense, and the kind is all there is.

**Results** (`c6a.py`, `c6b.py`; 222,529 lists with a result; 15 rows of thirds, 10 scores).

| Own return of the next list's 60 sessions, by third of ... | worst / middle / best | best less worst |
|---|---|---|
| HF: whole list, by the record of whole lists | 10 / 21 / 54 bp | **44 (t 2.2)**, halves 50 / 38 |
| HF: new positions, by the record of new positions | 43 / 22 / 57 | 14 (0.9) |
| HF: new positions, by number of stocks in the list | 40 / 50 / 16 | -24 (-1.6) |
| other kinds: whole list / new positions, own record | -4, 10, 19 / 13, 15, 21 | 22 (1.2) / 8 (0.9) |

As books, number of new positions of 1%: all HF 1.08; HF with the best record 1.02 (0.82 / 1.19), the worst 0.88 (0.04 / 1.53), no record 0.58; by the record of the whole list 0.98 and 0.52. All kinds best 0.86, worst 0.78. Other advisers, best record 0.46, few stocks 0.22.

**What it means.** A hedge fund's record says a little about its list as a whole and nothing useful about its next purchases, and a third of the funds always makes a worse book than all. Since 2018 the worst third was even better than the best. The kind of adviser stays the only trait that separates: the best of the others are worse than the worst hedge funds. Expected (little), so nothing is built on it. Dropped.

## Cycle 7: who is followed, who is undone? One clock for all

**Question.** Everybody who must report a trade gives us a day on which the market learns it. Whose trades are followed by prices after that day, whose are undone, and how fast?
**Expected, for the 1 to 10 sessions after the day on which it was known, own return.** Insiders' purchases: +30 bp, more when it is the person's first in a year, large, by the chief, or several at once; still rising after 3 months. Insiders' first sale in a year outside a plan: -10. A first 13D: a jump on the day itself (+100) and +50 after, known activists more. Stake raised / cut by one point: +30 / -30. 13G: nothing, as index funds file it. Form 144 (a holder says he will sell): -20, then back. New shares sold by the company or by holders: a fall on the day, then back within a month (buyers were paid a discount for their trouble). Lock-up ends: a fall before and on the day (someone must sell, and all know when), back after. A company's offer for its own shares: + on the day, nothing after.
**Wrong if** the days after look like the days before (then it is momentum or reversal of the stock, not the news).
About 45 rows of 13 windows: with that many a t of 3 is the least to look at.

(**Look-ahead found in #437, and repaired.** The lab's check saw scores change with later data: the kind of adviser was taken for the quarter without asking when it was known, and a second list of the same quarter was added to the first. #437 to #441, #463 and #464 are void. With the kind as known on the day of the list and only the first list of a quarter the numbers are the same: **#465 new 1.08, #466 added 1.18, #467 others sold 0.69, #468 three opinions 1.66, #469 four opinions 1.74**.)

**Results of cycle 7** (`c7a.py`, bp of own return, t by months; rows with stars are about the day on which it was first known, close to close, which a book at the close can't have).

| | events | 21 to 1 before | **the day itself*** | 1 | 2-10 | 11-63 |
|---|---|---|---|---|---|---|
| insiders buy, $10,000+ | 23,763 | -409 | **103 (37)** | 8 (4.7) | -2 | 6 |
| first in a year, $100,000+ | 7,452 | -538 | **142 (31)**, 2020-23 174 (28) | 15 (2.8) | -8 | 10 |
| of these chief, finance chief, president | 2,196 | -737 | **204 (28)** | 27 (3.0) | -19 | -48 |
| two or more on one day | 2,894 | -812 | **179 (26)** | 21 (3.9) | -5 | 7 |
| insiders sell, first in a year, no plan, $100,000+ | 34,900 | 271 | **-21 (-16)**, 2020-23 -35 (-16) | -4 (-4.5) | -9 | -2 |
| 13D, first: known activist / others | 410 / 1,281 | 277 / 265 | **351 (14) / 105 (9.5)** | 31 (2.2) / -2 | 25 / -5 | 72 / -171 |
| 13G, first | 23,753 | -18 | 8 (4.5) | 2 | 2 | -16 |
| Form 144 | 14,011 | 278 | -4 | **-8 (-5.5)** | -19 | 15 |
| company sells new shares | 12,932 | 125 | -46 (-14) | -6 (-2.9) | -9 | -41 |
| holders sell through a prospectus | 1,332 | 112 | -97 (-11) | -7 | -24 | -27 |
| company's offer for its own shares | 296 | 159 | 124 (4.6) | 0 | -18 | -141 |

(Lock-ups have no rows in my extract, and the changes of stakes no number for the last stake.)

**What it means.** I expected months, and it is **one day**. After the first session nothing goes on and nothing comes back, in any row: these reports are news, taken up at once. Insiders' purchases are the surprise: 1% and more on the day, t over 30, growing with the years, and exactly in the order I had written (first, large, the chief, several). All slow forms of it (#349-#354, mine) start after the show. So the question is only how much of the first day is left for somebody who reads the forms at night and buys in the morning.

## Cycle 8: the morning after an insider's purchase

**Question.** Forms 4 come mostly in the evening. Where in the first session is the gain: in the night (then it is gone at the open), in the first minutes, or over the day?
**Reason why it could last.** Nobody must read them at once; a purchase of $100,000 is no headline; small investors see it on web pages during the day. On the other side: those who still sell what has fallen for weeks.
**Expected.** A third in the night, a third until 10:00, a third later. From the average price of 09:35-10:00 to the close at least 30 bp for first purchases of $100,000+, against a cost of about 9 bp a half spread there and 2 at the close.
**Controls.** Grants (code A) and shares kept for taxes (F) reported in the same evenings; the same stocks five sessions earlier (is it only the rebound of fallen stocks?). Sales: the same with the other sign, weaker.
**Wrong if** after 10:00 less than 15 bp is left, or if the controls show half of it.

**Results** (`c8a.py`; Forms 4 accepted after 16:00 or before 09:25; own return in bp, t by months).

| 2012-23 | events | night | 09:30-09:35 | 09:35-10:00 | 10:00 to close (from the average price) | next day |
|---|---|---|---|---|---|---|
| buys, $10,000+ | 19,078 | **80 (32)** | 11 (9) | 10 (12) | 10 (6.9) | 2 |
| first in a year, $100,000+ | 6,230 | **108 (31)** | 17 (7.8) | 12 (7.7) | 15 (4.2) | 9 (2.1) |
| the same 2018-23 / 2020-23 | 3,278 / 2,148 | 131 / 144 | 14 / 20 | 11 / 10 | 16 (2.6) / 15 (1.7) | 14 / 15 |
| of these chief, finance chief, president | 1,815 | 146 (27) | 27 (7.7) | 16 (6.8) | **26 (4.2)** | 19 (3.0) |
| first $100,000+: least / middle / most traded third | 2,100 each | 152 / 114 / 59 | 30 / 15 / 5 | 18 / 12 / 5 | 23 / 11 / 12 | 8 / 11 / 8 |
| filed during the session before | 8,891 | 13 | 6 | 3 | 4 | 8 |
| sells, first, no plan, $100,000+ | 30,658 | -9 (-10) | -1 | -2 (-7) | -8 (-10) | -3 |
| controls: sells by plan / grants / taxes | 94,806 / 41,853 / 39,170 | -6 / 0 / -4 | -1 / 0 / 2 | -1 / 1 / 1 | -2 / 0 / -1 | 2 / 1 / 1 |
| control: the same stocks 5 sessions before | 6,214 | -30 | -6 | -7 | -21 | -60 |

**What it means.** I was wrong about the clock: **70 to 80% of it is in the opening price**, and that share has grown (62 bp in the night until 2017, 101 since). Somebody reads Forms 4 at night and gets all of it before 09:30, when nearly nothing of these stocks is traded: the price simply opens higher. The controls are empty, so it is the purchase and not the rebound. What is left after 10:00 is 10 to 15 bp, my own limit for "wrong", about what the trade costs (half a spread of 8 to 11 bp plus the close). Only for the chiefs (26 bp, and 19 the next day) is there something over, 150 events a year.

One file to the lab for the record, at the open, day of the news only: buys, first large ones sized by who buys, and grants as the control. Expected: 1.5 to 2 in the auction, 1 at 09:35, net about nothing.

| Test (open) | Auction | 12-17 / 18-23 | 2020-23 | from 09:35 | average of 09:35-10:00 | Turnover | Net of 5 bps / $1M |
|---|---|---|---|---|---|---|---|
| #470 all buys of $10,000+ | **3.35** (t 11) | 4.09 / 2.68 | 2.73 | 2.53 | 1.25 | 146% | 0.88 / below 0 |
| #471 first ones of $100,000+, chief counts twice | 2.92 | 3.49 / 2.48 | 2.34 | 2.05 | 1.07 | 116% | 1.00 / below 0 |
| #472 control: grants | 0.46 | 0.72 / 0.23 | 0.14 | 0.57 | 0.57 | 158% | |

**What it means.** More than expected before costs, like nothing else in the lab (correlations up to 0.06), and it can't be paid: a handful of small stocks each morning, in the dearest minutes of the day. At most a tilt: whoever buys such a stock anyway should do it at the open. Otherwise closed.

(**Second repair of the slow file.** #468 and #469 failed the look-ahead check again, now in 0.1% of the cells by a hair: the running sum of added shares was inexact and depended on the order of the rows, and stocks without any change got a rank by rounding. With steps of a millionth the sum is exact: **#473 added 1.18, #474 three opinions 1.66, #475 four opinions 1.74**, same numbers. These and #465 are the ones that count.)

## Cycle 9: how large is the decision?

**Question.** The number of funds is coarse: in most smaller stocks it is 0 or 1, which may be why the lower two thirds of liquidity give nothing (#465: 0.06 / 0.32 / 0.94). How much of its money a fund puts in says how sure it is.
**Expected.** (1) Sum of the weights of new positions (each at most 10%) is as good as the number (1.08) overall and better in the lower two thirds. (2) With raised positions added (weight now less weight of the old shares at today's prices): a little better. (3) The net of all changes of weight, sales too: worse, as selling says nothing. (4) Sales alone: nothing. (5) Control: the same sum for the other kinds of advisers: 0.3 or less.

And two event books left over from cycle 7, by own scorer only: first 13D of a **known activist**, held 21 and 63 sessions (bought, expected 0.5 to 0.7); other first 13Ds as the control. (Most rows of cycle 7 that fall for three months, 13D of others, proxy fights, offers for own shares, 13G after 13D, are stocks under a takeover: their price stands still while the market rises. That is no signal.)

**Results** (own scorer, 10 scores and 4 event books; then 5 means of ranks).

| | 2012-23 | 12-17 / 18-23 | 2020-23 | 09-11 | Low / mid / high liquidity | Net, all / 2020-23 |
|---|---|---|---|---|---|---|
| number of new positions of 1% | 1.08 | 0.57 / 1.47 | 1.66 | 0.15 | 0.02 / 0.37 / 0.92 | 0.54 / 1.17 |
| **weight of new positions** | **1.18** | 0.74 / 1.52 | 1.77 | 0.46 | -0.16 / **1.02** / 0.89 | 0.66 / 1.30 |
| weight of new and raised ("bought") | 1.15 | 0.71 / 1.50 | 1.73 | 0.34 | -0.16 / 1.13 / 0.92 | 0.71 / 1.33 |
| raised only | 1.17 | 0.91 / 1.38 | 1.53 | 0.21 | 0.07 / 0.78 / 0.90 | 0.71 / 1.12 |
| sold | 0.36 | 0.32 / 0.40 | 0.53 | -0.16 | | |
| **bought less sold ("net")** | 1.13 | 0.49 / **1.63** | **2.05** | 0.56 | | 0.29 / 1.28 |
| control: others, weight of new | 0.58 | 0.59 / 0.58 | 0.93 | 0.53 | | |
| bought + net | 1.53 | 0.79 / 2.15 | 2.57 | 0.63 | 0.18 / 1.13 / 0.99 | 0.83 / 1.89 |
| bought + net + short share + others, sold | 1.75 | 1.69 / 1.87 | 2.16 | 1.59 | 1.45 / 0.54 / 1.10 | 1.07 / 1.60 |
| **the same + shares HF added** | **1.88** | 1.91 / 1.94 | **2.19** | 1.63 | 1.38 / 0.68 / 1.13 | 1.16 / 1.58 |
| 13D by a known activist, held 21 / 63 | 0.67 / 0.37 | 0.58 / 0.77 (21) | 0.57 / 0.02 | -0.10 | | 0.43 (21) |
| control: 13D by others, held 21 / 63 | -0.39 / -0.85 | | | | | |

**What it means.** (1) is right, and the middle third of liquidity is repaired (0.37 to 1.02): there the number was simply too coarse. The smallest third gives nothing by hedge funds' weights; there the short share and the others work. (2) no gain. (3) is **wrong, and it is the surprise**: the net of all changes of weight is as good, 2.05 since 2020, and hardly related to what was bought (correlation 0.17). Two different things are in it: *bought* says "hedge funds are busy here" together with "they want more"; *net* says only "more or less". (5) The control is at half. I can't explain why the sum of weights bought is more than attention when the sum sold, which is as much attention, gives a third of it.

Activists: some truth in it (the month after), too few events for a book of its own.

**To the lab:** bought, net and the mean of five. The five parts overlap on purpose (three of them read the same lists), each was good alone, and the mean is chosen after seeing them: an upper limit.

| Test (close) | Gross | 12-17 / 18-23 | 2020-23 | After styles | Long / short | Low / mid / high | Turnover | Net 5 bps / $1M |
|---|---|---|---|---|---|---|---|---|
| #486 bought | 1.15 | 0.72 / 1.48 | 1.71 | 1.03 | 0.97 / 1.23 | -0.14 / 1.06 / 0.93 | 5% | 0.69 / 0.76 |
| **#487 net** | **1.22** | 0.71 / 1.62 | 1.89 | **1.40** | 0.90 / 0.59 | 0.74 / 0.65 / 0.58 | 5% | 0.81 / 0.95 (half-life 60) |
| **#488 mean of five** | **1.93** | 2.02 / 1.96 | **2.15** | **1.83** | 1.84 / 1.65 | 1.40 / 0.70 / 1.18 | 6% | **1.19 / 1.28** |

No losing year (2013 0.3, 2015 0.5, 2018 0.4, 2020 0.6).

## Cycle 10: is it knowledge, and is it hedge funds?

**Question 1, whose.** The net of all changes of weight was never computed for the other kinds of advisers. If it works for them too, it is something about changing holdings (a slow momentum), not about hedge funds. **Expected** 0.3 or less for each.
**Question 2, why.** Two reasons for a price to follow: they *know* something about the company, then the gain must come when the company speaks, on the days of its next releases; or they and their followers *go on buying*, then it comes evenly over all days. **Expected:** knowledge: per day 3 times as much or more on release days; the same for the short share. For what the others add (money that came in): evenly.
**Question 3, how long is it good.** One, five, 21 and 42 sessions later. Expected: slow decay, 80% left after 21.
**Wrong if** the gain on release days is no larger than on others: then the word "opinion" in this notebook is a story only.

**Results** (own scorer; 12 scores, 12 splits by day).

| Net change of weight, by whom | 2012-23 | 12-17 / 18-23 | 2020-23 | 09-11 |
|---|---|---|---|---|
| hedge funds | **1.13** | 0.49 / 1.63 | 2.05 | 0.56 |
| of them lists of up to 50 stocks / longer | 0.93 / 0.96 | 0.12 / 1.55, 1.21 / 0.77 | 1.90 / 1.01 | -0.21 / 0.51 |
| advisers of mutual funds | 0.16 | 0.01 / 0.27 | 0.02 | -1.49 |
| other advisers | -0.25 | -0.23 / -0.26 | -0.23 | -0.95 |
| no adviser matched (banks, insurers) | 0.35 | 0.28 / 0.41 | 0.51 | -0.61 |
| all but hedge funds | 0.15 | 0.16 / 0.15 | 0.30 | -1.10 |
| all but hedge funds, lists of up to 50 stocks | 0.34 | 0.04 / 0.58 | 0.75 | -0.40 |

| Gain per day on 100% of the position, bp | Release days (that row and the next) | Other days | Share of time / of P&L |
|---|---|---|---|
| mean of five, 2012-23 | 8.9 (t 5.3) | 0.70 (t 5.0) | 3% / 31% |
| mean of five, 2018-23 | 9.9 (t 3.7) | 0.90 (t 3.8) | 3% / 28% |
| bought by hedge funds | 7.8 | 0.63 | 3% / 30% |
| net of hedge funds | 3.3 | 0.35 | 3% / 25% |
| added by hedge funds | ratio 11 | | 28% |
| short share of 126 days, sold | ratio 21 (2018-23: 11) | | 43% (28%) |
| added by the others, sold | ratio 16 | | 37% |

Mean of five used later: 1 session 1.79, 5 sessions 1.51, 21 sessions 1.42, 42 sessions 1.04 (2020-23: 2.13, 1.91, 2.03, 1.51).

**What it means.** *Whose:* as expected, it is hedge funds; the same arithmetic on everybody else gives 0.15. *Why:* the gain per day is ten times as large when the company speaks, where I had asked for three. A price moves more on such days, two to four times by size, so a mere premium for risk would not give ten. But two thirds of the gain still come on the other days. **Wrong about the others' side:** I expected an even gain (money that came in) and it also comes on release days. So what the others took up was worth less than they thought; it is not only their buying that stops. *How long:* as expected from day 5 to 21 (a loss of 6%), faster than expected in the first week (the two sessions of cycle 2), and after two months a good half is left: no hurry to trade, good for the cost.

## Cycle 11: the day on which it is paid

**Question.** A third of the gain is made on 3% of the days. (a) Can one hold more of it just then? The day is known roughly: last year's release plus 364 days. (b) What when the company *contradicts* the opinion: good numbers for a stock that hedge funds left and short sellers sold? Those who were wrong must act, and slowly. (c) Is the release move only ours, or is it the eve trade of the notebook "release" (#223, short share) once more?
**Expected.** (a) In the release move, 30 bp between best and worst third of the opinions; the book held only around the expected day 0.9 at the close and below its costs; the steady book with four times the position around the expected day: gross +0.2, net no better. (b) After a move against the opinion it goes on, 20 bp more in 20 sessions than after a move with it; stronger for hated stocks with good news (buying back) than for loved ones with bad. (c) The hedge funds' part by itself gives 15 bp and more in the release, short share held constant.
**Wrong if** (b) moves with the opinion go on more: then the opinion still holds and it is the plain drift.

**Results** (own scorer and own study: 98,689 releases 2012-23, own move = without market, industry, beta, volatility, size; 3 ways to time the book, 3 tilts, 4 opinions by 3 reactions).

| Own move on the release day, bp, by third of the opinion the evening before | Worst | Middle | Best | Best - worst 2012-23 / 18-23 / 20-23 |
|---|---|---|---|---|
| mean of five | -17 (t -3.9) | -3 | +14 (t 3.2) | **31 / 34 / 36** |
| hedge funds' three parts | -13 | -2 | +9 | 22 / 28 / **31** |
| short share of 126 days, sold | -21 | -1 | +17 | 38 / 22 / 13 |
| what the others added | +5 | +1 | -11 | 15 / 19 / 24 |
| hedge funds' parts within the worst / middle / best third of the short share | | | | 23 / 20 / 13 |

| Book (close) | Gross | 12-17 / 18-23 | 2020-23 | Turnover | Net, flat costs |
|---|---|---|---|---|---|
| mean of five, held steadily | 1.88 | 1.91 / 1.94 | 2.19 | 6% | 1.16 |
| held only 3 sessions before to 1 after the expected day | 0.47 | 1.14 / -0.07 | 0.72 | 68% | -0.55 |
| held only 1 before to 1 after | 0.33 | 0.78 / -0.01 | 0.84 | 100% | -0.70 |
| control: 35 sessions before | 0.07 | -0.32 / 0.41 | 0.67 | 71% | -0.66 |
| steady, 2 / 4 / 8 times as much in the window | 1.94 / 1.90 / 1.69 | | 2.28 / 2.32 / 2.23 | 9 / 15 / 23% | 1.07 / 0.82 / 0.52 |

**What it means.** (a) The 31 bp are there, as expected, but the book timed by the calendar of last year is **half of what I expected** and nothing since 2018: only 56% of the releases fall into the five sessions. Holding steadily is the cheap way to own the release day. (c) As expected, hedge funds know something of their own; and it changed hands: since 2020 the release pays for their opinion, hardly any more for that of the short sellers.
(b) **Wrong, the other way round.** Good news do not beat an opinion. After good news, stocks with a good opinion go on by +7 in days 6 to 20 and those with a bad one fall by 5 (since 2020: -2 and -40, t -3.2); after bad news those with a bad opinion go on falling (-22, t -2.9; since 2020 -33, t -2.2) and the others stop (-1). So the opinion outlasts the news: a good number of a stock that hedge funds left is a chance to sell, and the drift after bad news is a matter of the worst third only. 81 cells were looked at for each period, two or three with t of 3 are not proof; but it is the same sign in days 6 to 20 for all three reactions. **For the notebooks company and release: slow opinions as a filter for what is held after the first day.**

## Cycle 12: what the others took up, did the company or other holders sell it?

(Question written while the last part of cycle 11 was running.) The others' added shares over shares outstanding (sold, 0.69) can come from two sellers: the company (an issue, stock pay, an acquisition) or a holder outside the lists (founders, private investors) and hedge funds. **Expected:** companies that issued shares in the last quarter, sold: 0.5; half a year and a year 0.5; what the others added with the issue held constant: 0.4; only among stocks without an issue: 0.3; the mean of five no better with the issue in it. **Wrong if** the issue explains all: then the line belongs to the company's own acts and not to holders.

**End of cycle 11: why the calendar fails** (gain of the steady mean of five per day on 100% held, bp, 2012-17 / 2018-23): release inside the expected window 13 / 16, release outside it **19 / 21**, window day without a release -0.4 / 0.8, all the rest 0.55 / 0.94. Around the true day: day 0 gives 16 (t 3.9) / 18 (t 3.6), the day after 0 / 3 (t 1.7), no other day from -5 to +5 more than 3. So nothing creeps in before, and a release on an unexpected day pays at least as much. The window holds five empty days for each full one.

**Results of cycle 12** (own scorer, 8 scores and 2 mixes).

| | 2012-23 | 12-17 / 18-23 | 2020-23 |
|---|---|---|---|
| what the others added, sold | 0.69 | 0.62 / 0.77 | 1.07 |
| shares the company issued in 63 / 126 / 252 sessions, sold | 0.24 / 0.31 / 0.38 | 0.37 in 18-23 (252) | 0.13 / 0.34 / 0.47 |
| **others, issue held constant** | **0.82** | 0.64 / 0.96 | 1.31 |
| issue, others held constant | 0.12 | 0.38 / -0.03 | -0.09 |
| **others, only stocks without an issue (below 0.5%)** | **1.08** | 0.68 / 1.39 | **1.79** |
| others, only stocks with an issue or buyback above 1% | 0.06 | 0.11 / 0.02 | 0.17 |
| mean of five / issue in place of the others / issue as sixth | 1.88 / 1.81 / 1.69 | | 2.19 / 1.97 / 1.95 |

**What it means.** The issue explains nothing, it hides it: **the other way round from what I feared, and stronger than I expected** (0.82 and 1.08 against 0.4 and 0.3). Companies that issue or buy back are weaker than I thought (0.24 to 0.38). What counts is that shares pass from one holder to another: where the company itself does nothing, those who sell to the reporting institutions are right.

## Cycle 13: then who sold to them?

With no issue, what the other institutions add has three possible sellers: hedge funds, **short sellers** (each share sold short is held by a second buyer, who reports it: the lists then add up to more than the company has), or holders who report nothing (founders, private investors). **Expected:** with the issue *and* hedge funds' shares held constant 0.6; with the change of short interest (known since 2018) as well: half of what it is in 2018-23 without; the change of short interest alone, sold: 0.3. In the mean of five the cleaned line: +0.05, no more. **Wrong if** hedge funds' shares explain it all: then it is one thing counted twice, and belongs in the mean once.

**Results** (own scorer, 8 scores, 2 mixes).

| | 2012-23 | 12-17 / 18-23 | 2020-23 |
|---|---|---|---|
| others added, sold; issue constant | 0.82 | 0.64 / 0.96 | 1.31 |
| the same, hedge funds' shares constant too | 0.53 | 0.32 / 0.69 | 1.08 |
| hedge funds added; others and issue constant | 0.97 | 1.15 / 0.82 | 0.65 |
| from April 2018: issue constant / and hedge funds / and change of short interest / issue and short interest only | 1.03 / 0.78 / 0.85 / 1.12 | | 1.31 / 1.08 / 1.19 / 1.42 |
| **rise of short interest over 63 sessions, sold** (from April 2018) | **-0.93** | | **-1.37** |
| mean of five with the cleaned line / cleaned of hedge funds too | 1.88 / 1.86 | | 2.19 / 2.19 |

**What it means.** Hedge funds explain a third, about as expected; the two lines are two things, each good with the other held constant. **Short sellers explain nothing (wrong):** the two hardly move together (rank correlation 0.08). So the sellers who are right are in good part people who report nothing in these lists: founders, private investors, companies' own people. The mean of five does not care which version it gets, so nothing is sent to the lab for it.
**The surprise is the last line:** where short interest *rose* over a quarter, prices rose. It is against the textbook, against the level (0.08 in cycle 4) and against the short share of the volume (which is right). Two dull reasons are possible: short sellers sell into rises and the rise goes on (momentum), or the numbers are late.

## Cycle 14 (short): rising short interest, and prices rise?

**Expected:** with the return of the last quarter and year held constant a half is left (0.5); the change over one month weaker; nothing at all where no convertible bond or merger is likely (can't be tested cleanly here). If more than 0.8 is left after momentum it is a question for the next round. Only 5.7 years, t about 2.2, and found by chance: no candidate whatever comes out.

**Results** (own scorer, 8 scores, April 2018 to 2023; here bought where short interest rose).

| | 2018-23 | 2020-23 | Without shorts dear to borrow |
|---|---|---|---|
| rise over 21 / 63 / 126 sessions | 1.13 / 0.93 / 0.51 | 1.65 / 1.37 / 0.52 | 0.72 / 0.56 / 0.14 |
| 63, returns of 63 and 252 sessions constant / issue too / level too | 0.74 / 0.74 / 0.81 | 1.10 / 1.07 / 1.13 | 0.39 / 0.38 / 0.46 |
| 63, used 21 sessions later | 0.26 | 0.42 | 0.04 |
| level of short interest, rise constant | -0.18 | -0.09 | |

**What it means.** More is left than I expected (0.74), and the change over a month is stronger, not weaker; it is gone after a month. But 2019 loses, the two best years are 2021 and 2022, a third to a half hangs on stocks that are dear to borrow, and net of flat costs it is about zero. An open question, no candidate. Likeliest reading: the crowd of short sellers is late and sells into a rise, while the daily share of short sales (right, slow) is mostly something else, the sales of market makers to buyers.

## With the slow alphas of other areas

Daily gain of #488 against #240 (company), #314 (peers), #305 (resid), #348 (factor): correlation -0.06, 0.06, 0.23, -0.11. Equal-risk mix of the four 3.33 gross (18-23 3.11), with #488 3.75 (3.52); largest loss from 1.03 to 0.73 years of volatility. All five were picked as the best of their areas on these same years, so the level is too high; that they are unrelated is the part to believe.

## The whole family, for the luck bar

26 entries in the lab: 5 stopped on my mistake (#432-436), 10 void for look-ahead or rounding and repaired (#437-441, #463, #464, #466, #468, #469), 11 valid (#465, #467, #470-475, #486-488; all that I rely on pass the look-ahead check). Besides: about 160 scores with my own scorer and about 15 event tables, all in this notebook. The years 2009-11 were new when I began, but I saw them beside every result from the first cycle on.

# Second round (from 2 January 2027, 10:05)

Task from the coordinator: who are the sellers that report to nobody; then slow opinions as a filter on the slower cash and release books. Rising short interest is left alone. #488 is not touched.

**What is on disk.** Form 4 with every kind of act and the 10% holders (1.4 million sales 2009-23); first listings (1,564 IPOs) and ends of lock-ups; resale prospectuses (120 to 450 a year); 13D and 13G; retail trades by their print. **Form 144 is no use before 2023:** it was filed on paper (100 to 150 a year on EDGAR, then 20,796 in 2023), so there is nothing to fetch either. Names of sellers in resale prospectuses are not in a table; I ask before fetching any.

## Cycle 15: the account of a quarter

**Question.** Shares that other institutions added = shares the company issued + sold by hedge funds + sold by officers and directors + sold by 10% holders (founders, private equity) + sold by private investors through brokers (retail prints) + lent and sold short + a rest. Cycle 12 set the issue of the last 63 sessions against lists of an earlier quarter; here everything is from the same quarter, known 50 days after its end, and held until the next. After whose sales do prices fall?
**Expected.** (1) Of the differences between stocks the issue explains most (20 to 30%), hedge funds 10%, all the others together below 10%; the rest stays above half. (2) Sold by 10% holders, no issue: falls, Sharpe 0.5; by officers and directors 0.2 (they sell always); private investors selling: zero, they know nothing. (3) The rest, those who report nothing at all: 0.5. (4) Companies listed less than three years ago, where founders and early investors hand over to institutions: twice as much as in old ones.
**Wrong if** the line is as good where no seller can be named and in old companies with no insider left: then it is not "who sold" but "what institutions like" (they are late buyers of a story).

**Results** (48 quarters 2012-23, one line a quarter, known 50 days after its end; 6 seller regressions, 14 scores, 12 groups by 2 sides).

| Who sold to them | Share of the differences explained, alone | Sold after this seller sold: 2012-23 | 12-17 / 18-23 | 2020-23 |
|---|---|---|---|---|
| company (issue) | 9% | 0.21 | 0.30 / 0.16 | 0.08 |
| hedge funds | 7% | 0.82 (their purchases, bought) | 1.02 / 0.69 | 0.79 |
| officers and directors | 2% | -0.21 | -0.46 / -0.04 | 0.09 |
| 10% holders | 2% (only 7% of stocks have any) | -0.12 | 0.11 / -0.30 | -0.21 |
| private investors through brokers | 0% | -0.05 | -0.18 / 0.05 | 0.05 |
| short sellers (23 quarters) | 11% | left alone | | |
| all five / with short sales | 21% / 37% | | | |
| **gifts of insiders (only looked at)** | | **-0.77** | -0.54 / -0.95 | -0.97 |
| the rest, nobody reports | 63% | 0.32 | 0.24 / 0.39 | 0.50 |

| What the others added, sold | 2012-23 | 12-17 / 18-23 | 2020-23 |
|---|---|---|---|
| as it is / issue constant / all known sellers constant | 0.59 / 0.68 / 0.55 | 0.72 in 18-23 (all constant) | 0.99 / 1.21 / 1.08 |
| only stocks without an issue | 0.94 | 0.38 / 1.36 | 1.76 |
| IPO less than 3 years ago | **-0.25** | 0.03 / -0.51 | -0.58 |
| listed less than 5 years / longer | -0.34 / **0.82** | 0.62 / 0.97 (longer) | -0.25 / 1.28 |

Own return in the quarter held, stocks without an issue, 2018-23, where the others added most: -72 bp (t -3.0); with 10% holders selling -98 (t -1.2), with officers selling -1, **with no insider trading at all -73** (t -2.2). Where they sold most: +50 (t 2.5).

**What it means. My story is refuted by its own test.** I had written: wrong if the line is as good where no seller can be named and in old companies. It is exactly so: as good without any insider, good only in companies listed for more than five years, and no group of sellers is right except hedge funds. Founders and private equity who sell are not followed by falls, private investors know nothing in either direction. So point 4 of my first report ("the sellers who are right probably report to nobody") must be taken back: **it is not who sold, it is the buyer who is late or too fond.** And there is nothing to fetch from EDGAR for this question: more names of sellers would not help.
Two things to note: the strength lies in 2018-23 (0.38 before, without an issue), and the line reads the lists of other institutions, so it is a statement about them. Gifts of shares (founders' families) go before gains, not falls, the opposite of what is usually written; seen by chance, one of 14, not followed.

## Cycle 16: then what do the other institutions buy that disappoints?

**Question.** Which of them, and what makes them buy? **Expected.** (1) Advisers of mutual funds worst (0.6), other advisers 0.3, the unmatched (banks, insurers, index giants) 0.3; by size of the list no difference. (2) If they run after what went up, the part explained by the returns of the quarter and the year before should carry half (0.3), the part that is not explained 0.5. (3) Buying that lasts four quarters is worse than one quarter's (0.7 against 0.6), because a crowd takes time. (4) Many buyers, each little, are worse than one large one. **Wrong if** one-off purchases of a few large lists carry it: then it is pressure on the price that comes back, and it should come back on any day, not at releases.

**Results** (own scorer, 21 scores; the issue of the same quarter held constant; sold where bought).

| | 2012-23 | 12-17 / 18-23 | 2020-23 |
|---|---|---|---|
| all other institutions | 0.68 | 0.43 / 0.86 | 1.21 |
| mutual fund advisers / other advisers / unmatched | 0.45 / -0.15 / 0.44 | 0.54 / -0.20 / 0.51 (18-23) | 0.89 / 0.05 / 0.87 |
| lists of $100bn and more / 10-100 / 1-10 / below 1 | **0.50 / 0.41** / 0.17 / **-0.37** | 0.67 / 0.71 / 0.28 / -0.40 (18-23) | 1.04 / 0.87 / 0.50 / -0.41 |
| new positions / raised / **cut** / closed | -0.61 / -0.14 / **0.83** / 0.08 | -0.46 / -0.14 / 1.09 / -0.16 (18-23) | -0.74 / -0.02 / 1.36 / 0.01 |
| breadth (raisers less cutters) / with shares constant / shares, breadth constant | 0.21 / 0.04 / 0.73 | 0.94 in 18-23 (shares) | 1.33 (shares) |
| explained by past returns / not explained | -0.05 / 0.78 | 0.54 / 0.96 (not explained) | 1.29 |
| half or more by one list / nobody above 30% | **0.96** / -0.44 | 1.35 / -0.21 (18-23) | 1.58 / 0.23 |
| **four quarters together** / the three before, last one constant / the quarter a year ago | **1.00** / 0.66 / 0.16 | **1.18 / 0.92** | 1.37 |

**What it means.** Right: mutual fund advisers bad, and four quarters worse than one. **Wrong three times:** it is not running after returns (nothing in it); not the crowd but the **single large list**; and size matters very much: above $10 billion wrong, below $1 billion slightly *right*. And the strongest single part is not what they bought but what they **cut**: where large institutions reduce (not close) a position, the price rises afterwards. I named this as the sign against me: a few large lists push the price, and it comes back. Against pure pressure stands that the gain came on release days (cycle 10).

## Cycle 17: large lists, a year of it: pressure or error?

**Question.** If it is pressure, the price must have moved with their trades in the year they traded, and the way back must be larger where it did. If it is a wrong opinion, it pays at releases, wherever the price went.
**Expected.** (1) The year's trades of lists of $10 billion and more, issue constant: 1.1; of smaller ones 0. (2) Price moved with them: 0.9; against them: 0.5. (3) Release days again 3 times or more the gain of other days. (4) In place of the quarter's line in the mean of five: 1.95 (1.88 now), by less turnover. **Wrong if** (1) is below 0.9: then the split by size was luck of one cut.
**To the lab** whatever comes out, once: the year's line of large lists, and of all.

## Cycle 18: a slow opinion as a filter on what is held after a release

Written before any look. Opinion = the mean of five as in #488, its best and worst third. **(A) Cash** (#476, closing auction): from the second session on (age 1 and more) a long position in a stock of the worst third, or a short one in a stock of the best third, is given up. Control: the same number of positions given up where the opinion *agrees*. **(B) The move of the release**, held from the second close for 20 sessions, sign of the move; only where the opinion agrees. Control: the opinion alone in the same stocks and sessions.
**Expected.** (A) Most of #476 is made on day 1, where the filter does nothing. So little: 2.97 to 3.05, net +0.05; control 2.85. (B) The plain move has been dead since 2018: 0.3; with agreement 0.9; the opinion alone in the same stocks 0.8. So the move adds next to nothing. **Worth it only if** (A) beats #476 by 0.15 and the control by 0.3 in both halves, and (B) beats the opinion alone by 0.3. Four tests, no variants.

**Results of cycle 17** (own scorer 7 scores and a split by days, then 3 in the lab).

| Own scorer, sold where bought over four quarters, issue constant | 2012-23 | 12-17 / 18-23 | 2020-23 |
|---|---|---|---|
| lists of $10 billion and more / smaller / all | 0.88 / 0.16 / **1.00** | 0.66 / 0.30 / 0.92 (18-23) | 1.03 / 0.54 / 1.37 |
| large lists, price went along with them / **against them** | 0.08 / **0.76** | 0.03 / 0.64 (18-23) | 0.01 / 1.08 |
| mean of five with the year of large lists / of all in place of the quarter | 1.97 / 1.98 | 1.89 / 1.95 (18-23) | 2.12 / 2.19 |

| Lab (close) | Gross | 12-17 / 18-23 | 2020-23 | After styles | Turnover | Net at $1M |
|---|---|---|---|---|---|---|
| #499 all others, a year | 1.10 | 1.19 / 1.06 | 1.51 | 1.39 | 8% | 0.58 |
| #500 only lists of $10 billion and more | 1.01 | 1.20 / 0.90 | 1.28 | 1.36 | 7% | 0.55 |
| **#501 mean of five with the year** | **2.04** | 2.20 / 2.01 | 2.23 | 1.95 | 7% | **1.47** (#488: 1.28) |

Gain per day on release days against others, all lists: 4.7 to 0.33 bp (12-17), 6.7 to 0.34 (18-23); 34% and 41% of the whole gain.

**What it means. It is an error, not pressure.** (2) came out the other way round: their trades are no good where they went *against* the price, buying what fell and cutting what rose; where the price went along there is nothing to come back. And it is paid when the company reports. On the whole they buy what rose (rank correlation 0.11 with the return of the same year, and the lab finds #499 short of momentum, -0.45), and that costs them nothing; the part that leans against the price is the wrong one. Careful: that part is by its making short of losers and long of winners, so some of its 0.76 is plain momentum. The whole line is not: it is better with the styles taken out (1.39) and with past returns held constant (0.78 against 0.68 in cycle 16). The split by size failed by my own rule (0.88): all lists together are as good. (4) as expected, 1.98. #501 is 0.95 the same as #488; the difference (0.11, net 0.19) is small and one of two tries.

**Results of cycle 18** (4 tests in the lab, as announced; then one table and regressions to understand (A)).

| Lab (close) | Gross | 12-17 / 18-23 | 2020-23 | Turnover | Net at $1M |
|---|---|---|---|---|---|
| #476 cash as it is | 2.97 | 4.04 / 2.18 | 1.58 | 16% | 1.45 |
| **#502 (A) given up where the opinion is against it** | **3.70** | 4.47 / **3.18** | **2.58** | 23% | **1.66** |
| #503 control: given up where the opinion agrees | 2.36 | 3.80 / 1.22 | 0.45 | 23% | 0.10 |
| #504 (B) move of the release, where the opinion agrees, 20 sessions | 0.63 | 1.06 / 0.36 | 0.57 | 25% | 0.74 (half-life 60) |
| #505 control: the opinion alone, same stocks and sessions | 0.96 | 1.06 / 0.90 | 1.30 | 25% | 1.24 (half-life 60) |

**(A) passes the rule written before, by much more than I expected (3.05).** But look at what it is. Dropping what the opinion is against also *leans the book towards the opinion* (correlation with #488 0.41). Fair comparison, gross, equal risk: cash fading fast (#478) and #488 side by side have 3.76 (18-23 3.08, 20-23 2.65). So the filter is **as good as holding both books**, not better. What it has beyond #476, #478 and #488 is 0.79 (t 2.7): nothing until 2017 (0.07), 1.43 (t 3.5) in 2018-23, 1.23 (t 2.5) in 2020-23.

Where that comes from, own return of the next session, bp, 2018-23, worst / middle / best third of the opinion:

| Age of the number | Good cash | Bad cash |
|---|---|---|
| 0 (first close) | 22 / 15 / 16 | -28 / -12 / -20 |
| **1** | -2 / 2 / 3 | **-14** (t -3.2) / -11 / **+4** (t 1.3) |
| 2 to 5 | -1 / 0 / 0 | 1 / 1 / 1 |
| 6 to 20 | 0 / -1 / 1 | -2 / 0 / 0 |
| 21 to 62 | -1 / 0 / 2 | -1 / 0 / 1 |

On the second session the opinion decides whether a bad number goes on falling. From the third on the cash says nothing any more since 2018 and only the opinion is left. In 2012-17 the second session went on whatever the opinion was.
**(B) fails:** the move of the release makes the opinion worse (0.63 against 0.96), and the opinion in the 20 sessions after a release is just #488 in fewer stocks (nothing left after it, -0.03). **So point 5 of my first report is taken back:** the opinion doesn't outlast the news in any special way, it is as good after a release as at any time, and the sign of the news says nothing.

## The family of the second round

7 entries in the lab (#499 to #505). Look-ahead on real data: #499, #501 and #502 pass; the controls #500, #503, #505 were still waiting when I stopped, #504 is below the bar and not checked. Besides: 42 scores with my own scorer, 6 regressions and 24 cells of the account of a quarter, one table of 30 cells by age of the cash number (times three periods), and regressions of the daily gains of #502, #503, #504, #505 on #476, #478, #488. Nothing was fetched from EDGAR.
