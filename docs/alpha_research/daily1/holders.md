# Notebook: holders (who holds, buys, sells and shorts a stock)

Newest cycle last. Gross, neutral to industry, beta, volatility and size, close to close, unless said. "Own scorer" = my copy of the lab's steps (`hs.py`, scratch folder `round1/holders`), flat costs of 3.5 bp a side plus borrowing (0.5% a year, 4% for stocks with short interest of 15% of the shares or 10 days of volume, known from 2018). "09-11" are the years before the lab's window, October 2009 to 2011: nobody has looked at them, so they are a small fresh test.

## What I believe now

(filled in at the end of each cycle)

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

