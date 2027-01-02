# words: what is written about a company (round 1)

Gross Sharpe, unsmoothed, 2012-2023, neutral to industry, beta, volatility and size, unless said otherwise. "Own" = my own scripts (looks are counted at the end of each cycle). bp = basis points of the stock's own return (without market, industry, beta, volatility, size).

## What I believe now

(After round 3, in-sample 2012-2023 only. Strong = several independent looks agree; half = one look, or a check that did not fit.)

1. **Strong: at the close only good words pay later; bad ones are taken in at once.** Seen with news tone, a lowered outlook, an outlook below the estimate, new bad words in reports and in the first lines of releases. I took "we repeat our outlook" for the one exception; **that is withdrawn** (cycle 19): in 2021-23, where its gain is, the same companies fell as much when they did not repeat.
2. **Strong: a raised outlook is followed by about 60 to 85 bp over the next quarter**, late (days 22 and after), with or without a headline, whether the price rose or fell on it. It is not distrust; nobody draws the line on. Round 2: a second reading, by the numbers of the ranges themselves (about 2,200 releases a year), says the same. But since 2018 only raises that the company *states* as such pay; those one must find by comparing two releases pay nothing. The size of the raise hardly matters, and a repeat after a good quarter is no hidden cut.
3. **Level or change of tone?** It depends on the yardstick. Plain tone: both dead at the close beyond day 1. Raised outlook: the change, by the words (first raise 85 bp, next 24); less sure since round 2, as by the numbers alone first and next raise are alike (58 and 56), though a first statement that is also a turn in the numbers gives 119. Good words in general: about equal, the change less tied to known factors. Outlook in numbers: the level against the market's estimate beats the change against the own past.
4. **Half to strong: a report whose text was left alone does better** than a rewritten one; risk factors carry it; which words are new does not matter.
5. **Half: a headline on a buyback** is followed by 36 bp in days 22-63, only programs of 5% and more; programs read from the release text without a headline did not repeat it, and over 10% it is weaker.
6. **These stories hardly move together**, so their plain mean is much steadier than any. **Use #666 / #668**: any stated raise or an outlook above the estimate, unchanged report, buyback; 1.98 at the close, 1.42 net. #484 (2.12) still holds "first" and "repeated", #461 good words as well. I would count on about 1.5 gross and 1.0 net, like the audit, as its parts were chosen on the same years.
7. **Not worth more work at the close:** tone of news in any form, kinds of news other than buyback and outlook, analysts' changes, words that agree or disagree with the price, silence on the outlook, promotional headlines.
8. The gain is smaller in the most liquid third (about half), larger at the open by the first night, which costs eat for most of them at $1M.
9. **Round 2: a raise speaks for the one company only.** Peers that have not reported yet do not follow (0.01), and what peers say adds nothing to #395 or to the own word. Half: a raise pays more when few peers raise, a repeat costs more when many do.
10. **Round 3: "a change the company states itself" is no general rule.** Spending plans, savings targets, new programs and price increases give nothing that holds; only a started dividend leaves a trace (28 a year). The outlook is special, perhaps because it speaks of the profit itself.

## Cycle 0: what is there, and does any kind of news say where a stock goes?

**The data, as they are.**
- Benzinga: 110,000 to 260,000 articles a year, most about one company. Most are flashes of one line: the median text has 5 to 18 words in 2012-2020 and 60 to 110 since 2021. So a tone of *texts* compares two different things before and after 2020; the headline is the only part that is there in all years.
- Headlines are written from templates. So their kind can be read with plain patterns (47 kinds: target price raised or lowered, upgrade, guidance raised, offering, contract, court, a boss leaves ...). I wrote the patterns from masked templates and counts, before any look at returns.
- The template changes: headlines on target prices are many in 2012-13 and from 2018 on, few in 2014-17 (500 to 4,000 a year). "Beats estimate" is there from 2019 only.
- Massive's articles begin in April 2021, and their sentiment labels are empty before 2024: too short, and closed. Not used.

**Question.** After which kind of headline does a stock go on, after which does it come back, from the first auction on?
**Expected, before the look.** (1) Changes of opinion by analysts go on for weeks, less since 2018. (2) Headlines that only tell of a move ("shares up 8%") come back. (3) Offerings, courts, bosses who leave: down for weeks. (4) Most kinds: nothing. With 47 kinds and 4 windows about 10 of 188 cells have a t over 2 by luck.

**Seen** (own event tables, 47 kinds, close and open, 4 windows, 3 periods; bp after the first auction; t with days as the unit). Most cells are nothing. What stands out at the close:

| Headline | events a year | day 1 | days 2-5 | days 6-21 | days 22-63 | 2018-23 in the same order |
|---|---|---|---|---|---|---|
| **buys back its own shares** | 650 | 12 (5.4) | 6 (1.3) | 20 (2.9) | 36 (2.4) | 17, 9, 30, 26 |
| target price lowered | 4,200 | 1 | 7 (1.9) | 21 (2.4) | 19 (1.1) | 2, 8, 24, 26 |
| upgrade | 2,800 | 5 (3.6) | 5 (2.1) | 2 | 22 (2.4) | 4, 0, 4, 18 |
| downgrade | 3,090 | -2 | 6 (2.2) | 1 | 9 | 0, 9, 4, 31 |
| guidance raised | 550 | 6 (1.8) | 7 (1.5) | 18 (1.9) | 29 (1.9) | 3, 13, 25, 4 |
| company sees the coming quarter at ... | 2,260 | 2 | 3 | 0 | 31 (3.4) | 5, 1, 1, 35 |
| guidance repeated | 400 | 0 | 10 (1.9) | -5 | -57 (-3.2) | -4, 15, -26, -84 |
| sells a part of itself | 690 | -9 (-3.0) | -10 (-2.0) | -11 | -14 | -8, -16, -23, 45 |
| partnership, agreement | 1,400 | -3 (-1.7) | -8 (-2.1) | -20 (-2.2) | -3 | -4, -7, -23, 20 |
| unusual options | 2,360 | -3 (-1.8) | -6 | -24 (-2.2) | -9 | -5, -4, -21, -2 |
| shares move up / down | 1,730 / 1,190 | -3 / -4 | -4 / -7 | -2 / 7 | 5 / 41 | |

- (1) **wrong**: what analysts say does not go on at the close; after bad words from analysts the stock comes back. At the open upgrades and downgrades are worth 9 bp (t 6), 13 before 2018 and 3 since.
- (2) hardly: headlines on moves say nothing at the close.
- (3) mostly wrong: offerings fall for a week (-17, t -2.7), courts and leaving bosses say nothing after the first auction (a boss who leaves: -28 bp, t -6.5, on the first day at the open).
- Takeover headlines fall afterwards (-33, t -3.2), but a target is pinned at its price and has no market risk any more: that is the yardstick, not an alpha.

Looks: 47 kinds x 2 auctions x 4 windows, each in 3 periods.

## Cycle 1: is it the level of the tone or its change? (the owner's question)

**Question.** Good words or words that are better than usual: which of the two says where a stock goes, in which kind of text, and for how long?
**Expected, before the look.** The level says next to nothing: it is style (lawyers, trade, size) and, in the news, what the price has done already. The change says something for days in what the company writes itself, less in the news. Wrong if the level is as good as the change.

**Three sources, each with level and change.** Loughran-McDonald word lists, (good - bad) / words. *News*: sign of the headline, averaged per stock with half-life 3, 21 or 126 sessions, change = fast less slow mean; all headlines, only news of the company (without analysts, options, moves, previews), and analysts alone (+1 raised, upgrade, new with buy; -1 the reverse). *Release* (EX-99) and *10-Q / 10-K* by section: against the last one, the same quarter of last year, the mean of the last eight.

**News, as a book in all stocks** (own copy of the lab's book; Sharpe):

| | close | 12-17 / 18-23 | open | 12-17 / 18-23 | after momentum and reversal, close / open |
|---|---|---|---|---|---|
| all headlines, level, half-life 3 | 0.22 | 0.78 / -0.16 | 0.76 | 1.45 / 0.32 | 0.07 / 0.73 |
| level, 21 | 0.31 | 0.77 / 0.00 | 0.69 | 1.29 / 0.31 | 0.08 / 0.57 |
| level, 126 | 0.25 | 0.50 / 0.09 | 0.38 | 0.68 / 0.21 | -0.08 / 0.07 |
| change, 3 less 126 | -0.31 | -0.29 / -0.34 | 0.08 | 0.26 / -0.02 | 0.03 / 0.53 |
| change, 21 less 126 | -0.19 | 0.27 / -0.51 | 0.44 | 1.01 / 0.07 | -0.03 / 0.65 |
| own news only, all five forms | -0.11 to 0.13 | | -0.04 to 0.35 | | -0.25 to 0.17 / -0.18 to 0.38 |
| analysts, level 3 | 0.32 | 1.35 / -0.14 | 0.90 | 2.44 / 0.20 | 0.36 / 1.22 |
| analysts, change 3 less 126 | -0.35 | -0.72 / -0.15 | -0.21 | | 0.14 / 0.41 |
| number of articles, 21 | 0.48 | 0.55 / 0.45 | 0.76 | 1.07 / 0.56 | 0.41 / 0.68 |

Both level and change of the news are dead at the close. The level is momentum (correlation 0.57 to 0.87). At the open analysts were worth a lot until 2017 (2.4) and nothing since.

**What the company writes** (bp per unit held, ranks among the filings of the last 63 sessions, close; t):

| | day 1 | days 2-5 | days 6-21 | days 22-63 |
|---|---|---|---|---|
| release: level | 2.3 (2.1) | 1 | 3 | 11 (1.5) |
| release: against the last | 3.6 (3.1) | -2 | 0 | 4 |
| release: against the same quarter | 3.9 (3.4) | 2 | 0 | 11 (1.6) |
| release: against its own mean | **4.1 (3.7)** | 0 | 0 | 12 (2.2) |
| 10-Q, management's part: level | 0 | 2 | 5 | 15 (1.6) |
| against the last / same quarter / mean | 3.1 (2.6) / 1 / 1 | -2 / 2 / 2 | -5 / -6 / -3 | 8 / 17 (1.9) / 13 (1.8) |
| 10-K, management's part: level | 3 | 1 | 5 | 4 |
| against the last / mean | 1 / 3.8 (2.1) | 5 / -1 | 8 / 12 (2.0) | -5 / -13 |

**Answer so far.** In releases the change beats the level on the first day, as I expected; the best yardstick is the company's own mean, not the last release. After that day neither says anything until the weeks before the next release. In the news and in the parts of 10-Q and 10-K neither does.

**A surprise in the same table.** Not the tone but **how much is rewritten**: 10-Q management's part like the last one, days 6-21: +10.7 (t 3.4; 9 / 12 in the halves); risk factors of the 10-Q like the last: +14 (2.3) and +16 (1.7); risk factors of the 10-K that got longer: -10 (-1.6) and -20 (-3.5; -20 / -20). That is a slow effect, and slow is what the costs allow. Cycle 3.

Looks: 19 news forms x 2 auctions; 70 filing forms x 4 windows at the close.

## Cycle 2: words against the price, and two kinds of headline that last

**Question.** "resid" found that moves with an article do not come back. Does it matter whether the words agree with the move?
**Expected, before the look.** A move with words of the same sign stays, a move against the words comes back (nobody knows a reason for it). Wrong if the two are alike.

**Seen** (own event table; own move of the day to 15:45 of one deviation or more, no release that day or the day before; + goes on; bp, t):

| | a year | day 1 | days 2-5 | days 6-21 |
|---|---|---|---|---|
| own news, words with the move | 1,215 | -1 | 2 | -14 (-1.6) |
| words say nothing | 5,124 | 2 | -2 | -1 |
| words against the move | 897 | 1 | -2 | -1 |
| no article | 78,000 | -2.1 (-3.5) | -4.1 (-2.5) | -4.0 (-2.8) |
| **analysts, with a rise** | 1,906 | -1 | 3 | **11 (2.1)**; 9 / 13 |
| **analysts, with a fall** | 1,465 | 0 | **-10 (-1.8)** | **-30 (-3.6)**; -11 / -46, 2020-23 -55 |
| analysts against the move | 700 | -3 | -4 | -8 |
| release, change of tone with the move | 1,872 | **8.0 (3.6)**; 13 / 3 | -2 | 4 |
| flat / against | 1,938 / 1,542 | 1 / 1 | 0 / -1 | 6 / 9 |

**Meaning.** Wrong for the news: whether the words agree with the move makes no difference. Right for releases, for one day only, and mostly before 2018. What I did not expect: **a fall that analysts confirm (target cut, downgrade) comes back in the next weeks, a rise that they confirm goes on.** So their words push sellers out too late after a fall. Cells: 27 x 3.

**The two kinds that last, looked at closely** (own, about 45 rows x 4 windows, before the lab; bp, t, close):

| | a year | day 1 | days 2-5 | days 6-21 | days 22-63 |
|---|---|---|---|---|---|
| **buyback headline**, first in 21 days | 607 | 12 (5.2) | 6 | 21 (3.0) | 38 (2.6) |
| amount under 3% of the market cap | 98 | 6 | -13 | 25 | -28 |
| 3 to 7% | 167 | 11 | -6 | 16 | 25 |
| **7% and more** | 168 | **24 (5.0)** | **31 (3.8)** | **38 (2.8)** | **44 (1.5)** |
| after a fall that day / after a rise | 131 / 337 | 21 / 11 | 24 / -2 | 54 (3.3) / 13 | 39 / 38 |
| control: a release, no buyback | 8,423 | 0 | 1 | -4 | 5 |
| control: dividend raised | 478 | 6 (2.9) | 3 | -4 | -17 |
| **target cut or downgrade**, 5-day own move under -3 deviations | 1,509 | 5 | 16 (2.0) | 32 (2.9) | 39 (1.8) |
| -3 to -1 / -1 to 1 / 1 to 3 | | 1 / -3 / -7 | 5 / 4 / 1 | 17 / 7 / 3 | -3 / 8 / -4 |
| control: the same fall, no analyst | 30,336 | 2 | 6 | 11 (2.7) | -3 |

Buybacks: more when it is larger, both halves, all thirds of liquidity (liquid: 9, 4, 20, 27), 11 of 12 years above zero over 63 days. The market reads the headline and not how large it is against the company. Cuts after a fall: the comeback is about four times that of a fall that no analyst confirms; best in 2016, 2018 and 2020, below zero in 2013 and 2015.

**In the lab.** Expected, written in the files before sending: large programs more than small ones, a raised dividend nothing; cuts after a fall above both controls.

| Test | What | Auction | Sharpe | t | 12-17 / 18-23 | 2020-23 | Turnover | Net $1M |
|---|---|---|---|---|---|---|---|---|
| #409 | buyback headline in the last 63 sessions | close | **1.13** | 3.8 | 1.50 / 0.90 | 0.93 | 5% | **0.63** |
| #410 | same | open | 1.57 (09:35-10:00: 1.36) | 5.2 | 1.88 / 1.41 | 1.43 | 5% | 0.02, later 0.14 |
| #411 | only 5% of the market cap or more | close | **1.08** | 3.8 | 1.54 / 0.83 | 0.53 | 6% | **0.65** |
| #412 | same | open | 1.43 (1.24) | 5.2 | 1.89 / 1.22 | 0.91 | 6% | 0.07, later 0.24 |
| #413 | control: under 5% | close | -0.15 | -0.5 | 0.17 / -0.40 | -0.36 | 6% | |
| #414 | control: raised dividend | close | -0.17 | -0.6 | | | 6% | |
| #406 | target cut after a fall, 21 sessions | close | 0.36 | 1.2 | -0.10 / 0.68 | 0.60 | 12% | 0.01 |
| #407 | control: cut without a fall | close | -0.01 | 0.0 | | | 12% | |
| #408 | control: fall, no analyst | close | 0.44 | 1.4 | 0.27 / 0.55 | 0.73 | 12% | |

(#397 to #405 failed: I had opened the news table by hand.)

**Meaning.** The buyback holds all its predictions: a large one 1.08, a small one nothing, a dividend nothing. About 150 names, all on the long side, 1.2 after momentum and reversal, 1.0 after all styles, and paid for after costs at the close. 2020 and 2023 about zero. **The cut after a fall fails**: no better than the fall alone. My table had t 2.9 from a few stormy months; the book gives each day the same size. Dropped.
**Next.** If the story is right it must also hold for programs that stand in the company's own release and that no news headline names: same size rule, other events. That is as near to fresh data as I can get.

## Cycle 3: what is rewritten, and the change of tone, held until the next filing

**Question.** A company that rewrites its report has a reason, usually a bad one, and nobody compares 30 pages with last quarter's (Cohen, Malloy and Nguyen, "Lazy prices"). Is the slow effect of cycle 1 there in a plain book, and does the tone of the release, against the company's own past, do anything when it is held?
**Expected, before the test.** Like the last one (share of common words, mean rank over all sections, held to the next filing): 0.6. Not longer than the last one: 0.5. Both: 0.7 at 3 to 4% turnover. Control, the *release* like the last one: 0 (a release reports numbers, it must change). Tone of the release against its own mean: 0.5; its level: less. Wrong if the control does as well, or if the two together stay under 0.4. To be fair: I have seen the event table for these on the same years.

| Test (close) | What | Sharpe | t | 12-17 / 18-23 | 2020-23 | Turnover | Net $1M, best |
|---|---|---|---|---|---|---|---|
| #415 | words in common with the last report | 0.75 | 2.4 | 0.48 / 0.95 | 0.91 | 4% | 0.62 |
| #416 | not longer than the last | 0.72 | 2.5 | 1.10 / 0.45 | 0.31 | 6% | 0.09 |
| **#417** | **mean of the two** | **1.09** | 3.8 | 1.15 / 1.08 | **0.97** | 5% | **0.54** |
| #418 | control: release like the last one | 0.28 | 1.0 | 0.40 / 0.21 | 0.46 | 4% | -0.03 |
| #419 | tone of the release less the usual tone, held | 0.39 | 1.3 | 0.31 / 0.45 | 0.64 | 4% | 0.11 |
| #420 | level of the tone, held | 0.37 | 1.2 | 0.00 / 0.66 | 0.43 | 3% | 0.08 |

**Meaning.** Better than I expected (1.09 against 0.7). Both sides earn, 11 of 12 years are above zero, no weaker since 2018, 1.18 after all styles, and nothing in the lab looks like it. It sits in the two less liquid thirds (0.66, 0.89; liquid 0.28). The control says little. **Held tone is nothing, neither level nor change** (0.37, 0.39), and the change is half momentum.
**Next.** What kind of new words does it: bad ones (then it is news nobody read), or any (then it is disorder)?

## Cycle 4: which new words; and buybacks that no headline names

**Question A.** Is it bad news nobody compared, or any rewriting? **Expected:** growth of bad words carries it, growth of good words nothing. Wrong if good words hurt as much.

| Test (close) | What | Sharpe | t | 12-17 / 18-23 | 2020-23 | Net $1M, best |
|---|---|---|---|---|---|---|
| #421 | minus growth of negative, uncertain, legal words | 0.51 | 1.8 | 0.97 / 0.18 | 0.03 | -0.12 |
| #422 | control: minus growth of positive words | 0.15 | 0.5 | 0.87 / -0.37 | -0.62 | -0.42 |
| #423 | unchanged, only risk factors | 0.91 | 3.2 | 0.64 / 1.13 | 0.88 | 0.51 |
| #424 | unchanged, without risk factors | 0.88 | 3.0 | 1.15 / 0.69 | 0.65 | 0.41 |
| #425 | like, not longer, no new bad words | 0.88 | 3.1 | 1.14 / 0.72 | 0.58 | 0.36 |

**Meaning.** My expectation is half wrong. Bad words count for more than good ones, but counting them is worse than simply asking how much was rewritten, and adding them takes 0.2 away. So the sign is not in the kind of word; that there was something to rewrite is the news. The two halves of the report say it independently (correlation of their P&L 0.36), each with about 0.9: that speaks for the effect. #417 stays as it was.

**Question B, before the look.** New programs named in the text of the release with an amount, not seen in the company's releases of the last 400 days, and without a headline on a buyback within five sessions. **Expected:** if the market misses the size and not only the headline, large ones (5% of the cap and more) gain 60 bp or more in 63 sessions, small ones nothing. Wrong if large ones without a headline give under 30.

**Seen** (own, 14 rows x 5 windows; about 380 new programs a year read in releases, 28% with a headline near; bp, t):

| | a year | day 1 | days 2-5 | days 6-21 | days 22-63 | days 64-126 |
|---|---|---|---|---|---|---|
| with a headline, 5% of the cap and more | 73 | 16 (1.9) | 39 (2.9) | 43 (2.2) | 26 | -16 |
| **no headline, 5% and more** | 147 | 7 (1.2) | 23 (2.7) | 16 (1.2) | **-48 (-1.7)** | 20 |
| no headline, 3 to 5% | 46 | 5 | 17 | 47 (1.8) | 59 (1.4) | -32 |
| no headline, under 3% | 77 | -10 | 12 | 1 | 52 | -3 |

**Wrong by my own limit**: about 0 bp in 63 sessions where I asked for 60. The first month is there (46 bp, mostly before 2018), then it goes back, and size says nothing. So "the market does not read the size" is not confirmed outside the headlines. Two readings: a program told in a sentence of a release is often one that was known (my reader cannot tell for sure), or #409 to #412 are partly luck. I lower my trust in them from fairly sure to half.

## Cycle 5: the outlook, as numbers in a headline

**Question.** Headlines give what a company sees for the coming quarter or year beside the estimate printed on that day (no later edits, unlike the table of consensus). About 5,000 such numbers a year from 2013, 600 a year before. Is an outlook above the estimate taken in late? And does it say more than the results beside it?
**Expected, before the look.** Outlook above less below: 20 bp per unit held over 21 to 63 sessions at the close, more for sales than for profit, weaker since 2018. Results against the estimate: nothing at the close ("release" found that drift dead). Wrong if the outlook is no better than the results.

**Seen** (own, 21 rows x 4 windows, close and open; outlook or result less the estimate, over the estimate; bp, t, close):

| | a year | day 1 | days 2-5 | days 6-21 | days 22-63 | the last in 12-17 / 18-23 / 20-23 |
|---|---|---|---|---|---|---|
| **outlook, all: 1% above or more** | 628 | 15 (3.8) | 0 | 9 | **84 (4.7)** | 82 / 86 / 93 |
| 1% below or more | 737 | -3 | 9 (1.8) | -11 | -10 | -8 / -13 / -33 |
| by rank | 1,846 | 9 (3.6) | -1 | 10 | 42 (3.4) | 44 / 40 / 61 |
| sales of the coming quarter, above | 283 | 3 | -10 | 28 (1.8) | **125 (3.6)** | 108 / 135 / 95 |
| profit of the coming quarter, above | 290 | 15 (3.0) | 7 | 21 | 72 (3.3) | 37 / 102 / 118 |
| profit of the year, above | 237 | 14 (2.7) | 6 | 8 | 51 (2.3) | 94 / 24 / 47 |
| control: results, profit by rank | 2,530 | 5 (2.4) | -5 | -1 | 8 | |
| control: results, sales by rank | 2,338 | 2 | -5 | 0 | 15 (1.6) | |

Twice what I had expected, and not weaker since 2018. Nothing happens for a month, then most of it comes in the weeks in which the next release falls. So the outlook is believed too little: who promises more than expected delivers it, and only then the price moves. At the open the same (90 in days 22-63).
**Before the lab.** Expected: outlook held 63 sessions 1.0, sales better than profit, results as printed under 0.3; most of it after the first month.

| Test | What | Auction | Sharpe | t | 12-17 / 18-23 | 2020-23 | Turnover | Net $1M, best |
|---|---|---|---|---|---|---|---|---|
| **#426** | **outlook against the estimate, 63 sessions** | close | **0.97** | 3.2 | 0.77 / 1.13 | **1.04** | 6% | **0.51** |
| #427 | same | open | 1.16 (09:35-10:00: 1.04) | 3.8 | 0.97 / 1.33 | 1.23 | 6% | -0.57 |
| #428 | only sales | close | 0.63 | 2.2 | 0.39 / 0.83 | 0.79 | 6% | 0.41 |
| #429 | only profit | close | 0.85 | 2.8 | 0.76 / 0.93 | 0.89 | 6% | 0.31 |
| #430 | control: only the first month | close | 0.39 | 1.4 | 0.02 / 0.70 | 0.91 | 19% | 0.40 |
| #431 | control: results as printed | close | 0.14 | 0.5 | 0.59 / 0.03 | 0.17 | 7% | 0.22 |

**Meaning.** As written down before: 0.97 for an expected 1.0, results nothing, most of it after the first month. 0.92 after momentum and reversal, though it goes along with momentum (0.52). 2012 and 2013 are thin because few numbers were printed. The liquid third is weak (0.23). Wrong: sales are not better than profit.

## Cycle 6: when is the promise paid, and is it the level or the change?

**Question.** (a) If disbelief is the reason, the gain must come at the next release (the proof) and shortly before, not evenly. (b) The owner's question again, now with numbers: some companies always promise little, so an outlook above the estimate should say more when it is better than the company's own usual one. **Expected:** (a) a third or more of the gain in the few days around the next release; (b) outlook less own mean of the last eight better than the plain one. **Wrong if** (a) it is spread evenly, (b) the plain one is as good.

**Seen** (own; clock to the next release; 92% of the outlooks come with a release, the next one is 63 sessions later in the median; bp, t):

| Outlook above by 1% or more (7,353) | sessions | bp | 12-17 / 18-23 / 20-23 |
|---|---|---|---|
| first 5 | 5 | 12 (1.4) | 16 / 10 / -3 |
| from then to 11 before the next release | 43 | 37 (2.4) | 34 / 39 / 54 |
| 10 to 2 before it | 9 | **21 (3.0)** | 32 / 14 / 20 |
| the 4 around it | 4 | **20 (1.6)** | 7 / 28 / 21 |
| 3 to 21 after | 19 | 21 (2.1) | 16 / 24 / 25 |
| 22 to 63 after | 42 | 30 (1.7) | 31 / 30 / 32 |
| *below* by 1% or more, sold: all six | | -6, 14, 2, 8, -4, -7 | |

Own books (18): hold 21, 42, 63, 90, 126 sessions: 0.39, 0.50, 0.99, 0.82, 0.84. Sign alone 0.90. **Only above, long: 1.08** (1.07 / 1.09, 2020-23 1.00; net $1M 0.76). Companies with a past of three outlooks: plain 0.92 (2018-23 1.29), **less the own usual outlook 0.49**, the usual alone 0.32, less the last outlook 0.44.

**Meaning.** (a) Half right: per session the days around the next release pay two to five times as much as the others, but they make only a third of the whole; it goes on for half a year. (b) **Wrong: here the level wins, not the change.** The estimate already knows how a company usually talks. So the answer to the owner's question gets a shape: words need a yardstick for what was expected. Where a market estimate stands beside them it is the best yardstick; where none is there (tone), the company's own past is the second best, and it is a weak one.
(c) New: good promises are believed too little, bad ones at once. Only the long side pays.

## Cycle 7: the same promise in the company's own words

**Question.** Most releases with an outlook get no headline with an estimate. If a good promise is believed too little, then a release that says in words that the outlook is *raised* must do the same, also where no such headline was printed: other events, no number, no estimate. Words "raises / increases ... guidance / outlook / forecast" in the first 1,500 characters of the EX-99 (about 600 a year), the same for lowered (50) and repeated (470).
**Expected, before the look.** Raised: 60 bp in 63 sessions at the close, in both halves, most after the first month, and as well without a headline on an outlook above the estimate. Lowered: about nothing. Repeated: nothing or less. **Wrong if** raised without a headline gives under 30.

**Seen (own study, close, core model; 13 event rows, 9 books).** bp after the decision, t, and the two halves / 2020-23:

| Event | a year | days 2-5 | 6-21 | 22-63 | 64-126 |
|---|---|---|---|---|---|
| raised, first lines | 556 | 6 | 15 (1.4) | **62 (3.8)**, 88/43/66 | 52 (2.4), 94/22/27 |
| of these, no outlook headline near | 373 | 13 (2.2) | 24 (2.0) | **57 (2.7)**, 88/32/75 | 63 (2.9) |
| raised, further down | 279 | 3 | -4 | 46 (2.2) | 30 (1.0) |
| lowered, anywhere | 190 | -3 | 9 | 52 (1.5) | 24 (0.7) |
| **repeated**, first lines | 385 | 11 | -27 (-3.2) | **-52 (-2.6)**, -14/-92/-129 | -44 (-1.8) |
| repeated, anywhere | 628 | -3 | -17 (-2.4) | -48 (-2.9), -19/-82/-116 | -32 |
| an outlook, none of these | 4,479 | 4 | -3 | 6 (1.2) | 10 |
| headline above, not raised in words | 502 | 1 | 12 | 74 (4.0), 59/83/96 | 38 |

Books: raised until the next release 1.17 (1.37/1.02; 2020-23 1.11; net 0.87; 1.20 after momentum), the same for 126 sessions 1.44 (1.81/1.16; net 1.22), repeated -0.87 (-0.53/-1.13; 2020-23 -1.23), raised less lowered 0.91, raised or headline above 1.43 (1.72/1.25; net 1.17).

**Meaning.** As expected (60): the raised outlook pays about 60 bp, late and not at once, and without a headline as well, so this is not a fault of one news vendor's estimates. Lowered gives nothing, as expected; the book "raised less lowered" is worse than raised alone. Repeated was written down as "nothing or less" and is clearly less, mostly since 2018; the headline kind "guidance repeated" of cycle 0 said the same (-57). So three steps: raised up, repeated down, lowered nothing. Two warnings: the longer hold was not predicted (I wrote 63) and was the better of two seen; and the raised book is 0.41 like momentum, though it stays after it.

**To the lab (`c7_raised.py`), expected before:** raised 63 sessions 1.1 at the close and 1.2 at the open; raised held 126: 1.3 (chosen after seeing, so count it lightly); repeated short 0.8, and weak before 2018; raised less repeated 1.3; outlook above the estimate only 1.0; control "an outlook, neither raised nor repeated" 0.3.

| Test | What | Sharpe (t) | 12-17 / 18-23 | 2020-23 | Turnover | Net $1M, best half-life |
|---|---|---|---|---|---|---|
| #442 | raised, 63, close | 1.17 (4.0) | 1.34/1.04 | 1.16 | 5% | 1.00 (5) |
| #443 | same, open | 1.47 (4.9); 09:35-10:00 1.40 | 1.54/1.43 | 1.66 | 5% | -0.00 |
| #444 | raised, up to 126, close | 1.44 (5.0) | 1.78/1.19 | 1.29 | 5% | 1.06 (0) |
| #445 | repeated, short, close | 0.88 (3.1) | 0.51/1.15 | 1.30 | 6% | 0.90 (60) |
| **#446** | raised less repeated, close | **1.28 (4.6)** | 1.24/1.34 | 1.50 | 6% | 1.11 (10) |
| **#447** | same, open | **1.57 (5.5)**; 09:35-10:00 1.47 | 1.37/1.74 | 1.99 | 6% | 0.57 (5); from 09:35-10:00 0.72 |
| #448 | control: an outlook, neither | 0.41 (1.4) | 0.45/0.39 | 0.07 | 5% | 0.06 |

**Meaning.** All five as written down beforehand (1.1, 1.3, 0.8, 1.3, 0.3). #446 is positive in all 12 years, long and short side earn alike (0.50, 0.60), and 1.40 is left after styles. It pays in the middle third by liquidity (1.39), less in the liquid one (0.48). Fewer than 1,100 events a year, so each year rests on few names. The gain at the open over the close is again the first night.

## Cycle 8: change or level, belief, and is the pattern a lucky one?

**Question 1, the owner's.** Raised after a raise last quarter, or for the first time; repeated after a raise, or as always. If change is what matters, the first raise and the first "only repeated" carry it all. **Expected:** first raise 80 bp against 45 in 63 sessions; repeated after a raise -80, habitual -40.
**Question 2, belief.** Raised and the price fell until the decision, against raised and it rose. If too little belief is the reason, the distrusted raise pays more: 80 against 45. If drift is all there is, the other way round.
**Question 3.** Neighbours of the pattern: first 750, 1,500, 3,000, 6,000 characters, 3, 7, 12 words between verb and noun, holds 21 to 190, only the strict words (raises, reaffirms). **Expected:** all within 0.3 of #446, weaker the further down the text. **Wrong if** it lives on one setting.

**Seen (own, close; 14 event rows, 17 books).** bp in days 22-63 (t), halves, 2020-23:

| Event | a year | 22-63 | 12-17 / 18-23 / 20-23 |
|---|---|---|---|
| raised, last release did not | 343 | **85 (4.3)** | 99/74/117 |
| raised, last raised too | 214 | 24 (1.2) | 67/-4/-10 |
| raised, last only repeated | 57 | 135 (3.0) | 78/187/295 |
| repeated, last raised | 42 | -3 | |
| repeated, last repeated | 108 | -73 (-2.6) | -60/-88/-107 |
| repeated, last neither | 233 | -50 (-2.2) | 3/-108/-161 |
| neither, last repeated | 216 | -74 (-2.5) | -87/-59/-116 |
| raised, price down / flat / up | 165/61/326 | 64 / 59 / 62 | |
| repeated, price down / flat / up | 169/55/157 | -31 / -117 / -51 | |

Books: first raise 1.30 (1.39/1.25; 2020-23 1.60), **raised again 0.13**; patterns with 1,500 to 6,000 characters and 3 to 12 words 1.27 to 1.38, only 750 characters 0.97, strict words 0.93; holds 21/42/63/90/126/190: 0.38/0.79/1.29/1.55/1.56/1.56.

**Meaning.** (1) For the owner's question: on the good side it is the change. The first raise pays all of it, a raise after a raise nothing since 2018. On the bad side it is the state: a company that keeps repeating goes on falling behind, and "only repeated after a raise", where I expected the most, gives nothing (42 a year, so a weak answer). Half right. (2) My story of distrust is **wrong as told**: the raise pays the same whether the price fell or rose on it. So it is not that readers doubt this message; rather nobody draws the line on from it. (3) The pattern does not live on one setting. The gain needs to be held until the next release; 63 was cautious, everything from 90 up is the same because the next release ends it. Lowering down-text or more words changes little.

**To the lab (`c8_first_raise.py`), expected before:** first raise, until the next release 1.3; raised again 0.2 (control); first raise less repeated, until the next release 1.5; outlook above the printed estimate, long only 1.0; the plain mean of the two ways to see a good promise (words, headline) 1.6.

| Test | What | Sharpe (t) | 12-17 / 18-23 | 2020-23 | Turnover | Net $1M, best half-life |
|---|---|---|---|---|---|---|
| #449 / #450 | first raise, to the next release, close / open | 1.35 (4.7) / 1.77 (5.9), 09:35-10:00 1.59 | 1.63/1.16; 1.92/1.65 | 1.39 / 2.13 | 6% | 1.02 (5) / 0.25, from 09:35 0.46 |
| #451 | control: raised again | 0.55 (1.9) | 0.91/0.24 | 0.17 | 5% | 0.45 |
| **#452** | first raise less repeated, close | **1.64 (5.7)** | 1.61/1.70 | 2.04 | 6% | 1.33 (5) |
| **#453** | same, open | **2.08 (7.0)**, 09:35-10:00 1.93 | 1.91/2.24 | 2.76 | 6% | 0.43; from 09:35 0.66 |
| #454 | headline above the estimate, long only, close | 1.07 (3.9) | 1.04/1.10 | 1.01 | 6% | 0.74 (10) |
| **#455** | sum of #452 and #454, close | **1.70 (6.0)** | 1.79/1.68 | 1.84 | 5% | 1.25 (0) |
| **#456** | same, open | **2.17 (7.4)**, 09:35-10:00 1.97 | 2.23/2.17 | 2.30 | 5% | 0.65; from 09:35 0.76 |

**Meaning.** All five within 0.35 of what I wrote (1.3, 0.2, 1.5, 1.0, 1.6). #452 and #455 are positive in every one of the 12 years; after styles 1.78 and 1.96; long and short side earn the same; in the liquid third 0.68 and 0.95. Honest discount: "first" and "until the next release" were picked with the event table of the same years in sight, #446 (1.28) is the version written before that look. I would count on 1.2 to 1.3 at the close.

## Cycle 9: other words of the first lines, and silence

**Question.** Is "the turn counts, the habit does not" a rule for other words too? Fourteen groups of plain words in the first 1,500 characters of a release, each split in: new (not in the last release), again, gone (in the last one, not in this). And silence: the last release named an outlook anywhere, this one does not.
**Expected.** New good words (record, strong, above guidance, backlog) +20 to 30 bp in days 22-63, again 0, gone -20. New bad words (challenging, despite, impairment) nothing, as bad news is taken in at once. Silence on the outlook -40. With 14 x 3 rows one or two at |t| 2.5 come by luck, so only the pattern over the good group counts, or a |t| over 3.5.

**Seen (own; 48 event rows, 12 books).** bp in days 22-63, "new / again / gone":

| Good words | new | again | gone | | Bad words | new | again | gone |
|---|---|---|---|---|---|---|---|---|
| record ... revenue | 20 | 23 | -4 | | challenging, headwind, weak | 20 | 10 | 7 |
| strong | 12 | 12 | 2 | | despite | 8 | 93 (2.5) | 3 |
| above guidance | 44 (1.7) | 53 (1.8) | -7 | | restructuring | 20 | 21 | -11 |
| backlog, orders | 34 (1.6) | -9 | -20 | | impairment | 22 | -5 | -9 |
| accelerat- | **71 (3.9)**, 56/80/88 | 40 | 20 | | decline | -1 | -14 | 8 |
| double-digit | 19 | -2 | 29 | | **Others:** dividend up | -12 | 5 | 23 |
| margins up | 34 (2.2) | 32 (2.0) | -1 | | buyback | 15 | 10 | -5 |
| **mean of the good** | **33** | **21** | **3** | | outlook named at all | 31 | 7 | **2 (silence)** |

Books: count of good words 0.97 (1.16/0.89; 2020-23 0.96; turnover 2.6%; net 0.76), change of the count 0.94 (0.73/1.13), new ones 0.78; bad words count -0.18, change 0.04; single new words -0.24 to 0.75.

**Meaning.** All seven good groups are positive when new, as expected (33 against 20 to 30). But "again" pays 21 as well, so for ordinary words level and change are about equal: the turn rule is particular to the raise. Bad words say nothing in any form, as expected, and this is the fourth time (news tone, lowered outlook, outlook below the estimate, words of the first lines): **at the close only good words pay later.** Silence on the outlook gives 2 bp instead of -40: **wrong**. The exception on the bad side is the friendly word for "no news" (repeated).

## Cycle 10: the slow word scores together

**Question.** Good words of the first lines, the promise (#455), the buyback headline (#409) and the unchanged report (#417) have different stories and hardly any correlation. What do they give as a plain mean (each over its own spread across stocks, equal weights, nothing fitted)?
**Expected.** Good words count 0.95 and its change 0.9 at the close, each 0.3 to 0.4 like the promise. The mean of four 2.2 at the close, net 1.7, 2.6 at the open; without the promise 1.6.

| Test | What | Sharpe (t) | 12-17 / 18-23 | 2020-23 | Turnover | Net $1M, best half-life |
|---|---|---|---|---|---|---|
| #457 / #458 | count of good words, close / open | 0.98 (3.8) / 1.31 (4.9) | 1.13/0.91; 1.41/1.28 | 1.01 / 1.38 | 4% | 0.48 / -0.38 |
| #459 | change of the count, close | 0.94 (3.3) | 0.71/1.13 | 1.31 | 6% | 0.23 |
| #460 | mean of good words, buyback, unchanged | 1.77 (6.1) | 1.94/1.70 | 1.70 | 5% | 1.20 (0) |
| **#461** | the same with the promise, close | **2.11 (7.3)** | 2.45/2.00 | 2.04 | 5% | **1.59 (0)** |
| **#462** | same, open | **2.65 (8.8)**, 09:35-10:00 2.43 | 3.02/2.52 | 2.51 | 5% | 0.79; from 09:35 0.90 |

**Meaning.** As expected (0.95, 0.9, 1.6, 2.2, 2.6). #461 is positive in all 12 years, 2.27 after styles, both sides earn (2.09 long, 1.55 short), liquid third 1.05. Level (0.61 after styles, tied to profit growth) and change (0.98 after styles, tied to nothing) of the good words are 0.44 alike: the level is half known from the numbers, the change is the cleaner one.

## Cycle 11: trying to break it

**Questions and expectations.** (1) Are texts missing for companies that later vanished? Then "no good word" would mark the dead. Expected: same coverage within 3 points. (2) The mean of four one and five sessions late: 2.0 and 1.9, since it is slow; a large fall would mean the gain is really the first day. (3) Buyback headline, holds 21 / 42 / 126, size over 3 and 7%: all between 0.8 and 1.2. (4) Promotional headlines (partnership, unusual options) as a slow negative, held 21: 0.5. (5) The four parts only where a release exists: no change.

**Seen (own copy of the book, close; coverage table and 21 books).**

| Form | Gross | 12-17 / 18-23 / 2020-23 | Net $1M |
|---|---|---|---|
| mean of four (#461: 2.11) | 2.13 | 2.50/2.00/2.00 | 1.84 |
| one / five / 21 sessions later | 1.95 / 1.80 / 1.52 | 18-23: 1.81/1.61/1.41 | 1.65/1.50/1.22 |
| only stocks with a release in 110 sessions | 2.18 | 2.49/2.08/2.15 | 1.88 |
| without good words / promise / buyback / unchanged | 2.13 / 1.78 / 1.81 / 1.95 | | 1.81/1.46/1.54/1.69 |
| buyback headline, hold 21 / 42 / 63 / 126 | 0.94 / 1.01 / 1.15 / 0.90 | | 0.05/0.55/0.85/0.72 |
| buyback over 3 / 5 / 7 / 10% of the cap | 0.90 / 1.07 / 1.07 / 0.54 | 2020-23: 0.49/0.53/0.67/0.08 | |
| promotional: partnership / unusual options / three kinds, 21; 63 | 0.75 / 0.14 / 0.39; 0.34 | | 0.10/-0.36/-0.19; 0.06 |

(My copy uses simpler costs than the lab: net 1.84 here is 1.59 there. Take the lab's.)

**Meaning.** (1) My expectation on coverage was wrong: a release within 110 sessions is there for 90 to 92% of the stock-days of companies that stay, and 81 to 89% of those that later vanish. But the mean of four without the stocks that lack one is as good (2.18), so this is not where the gain comes from. (2) It is slow: three quarters of it are left one month late. (3) The buyback has no lucky hold; over size it breaks at 10%, which the story does not explain. (4) Promotional headlines: 0.34 to 0.39 as a group instead of 0.5, closed; partnership alone 0.75 is the best of three and not to be used. (5) The good words add nothing to the mean once the promise is in it: three parts (promise, buyback, unchanged) are enough.

## Look-ahead checks (2027-01-02, about 09:20)

Pass on real data: #409 to #412, #417, #423 to #427, #442 to #444, #446, #447, #450, #452, #453, #455 to #458, #460 to #462. Still waiting: #445, #449, #454, #459 (#449 has passed as its open twin #450; #454 and #445 are parts of #455, which passed). The second check, on made-up data, is "not possible" for all of them, since made-up data has no texts: so each rests on one check and not two. Under the bar and unchecked: #415, #416, #428, #429 and the controls.

## How often I looked

About 1,660 cells of event tables and own books over all cycles (376 in cycle 0 alone), and 47 lab results (9 more failed for a fault in my code). The lab's luck bar of 0.87 counts only the lab's own tests. Against 1,660 looks, mostly alike, a t of about 3.5 is what luck gives; #446 (4.6), #452 (5.7), #455 (6.0), #461 (7.3) and the open twins are over it, #409 (3.8) and #417 (3.8) only just, #426 (3.2) is not by itself.

## Next questions

1. Read the outlook as numbers from the release itself (range now against the range of the last release, for the same year). It gives the size of the raise, needs no news vendor, and says whether "repeated" after a beaten quarter is a hidden cut. Expected: size adds to the first raise; repeated after a beat is the worst.
2. Does the raise of one company speak for its peers that have not reported, and does a repeat count more when the peers raise? Peers by words or industry, first raises of the last 21 sessions.
3. What is rewritten in the risk factors: new paragraphs found one by one (customer, debt, cash, court), and the same quarter of last year as the yardstick instead of the last report.

---

# Round 2

**Disclosure.** In round 1 I printed the first 9 KB or so of `docs/alpha_research/daily1/book.md` by mistake, a file on the closed list (content 2012-2023 only). The coordinator knows; I do not build towards that book. A search over `docs/` also showed me one line each of `PROJECT_CONTEXT.md` and `audit_2026-12-23.md`; nothing about 2024 or later.

## Cycle 12: the simple version of the mean

Good words added nothing in my own copy, so the mean is registered with three parts: promise, unchanged report, buyback headline, equal weights as before. **Expected:** 2.1 at the close (net 1.6), 2.6 at the open. This is a simplification after the fact, not a new test.

**Seen.** #484 close 2.12 (t 7.1; 2.42/2.02; 2020-23 2.05; turnover 5%; net 1.54 at half-life 0; 2.35 after styles; liquid third 1.02; every year positive), #485 open 2.51 (t 8.3; 2.82/2.40; 2020-23 2.39; net 0.53, from 09:35-10:00 0.73). As expected, and as good as #461 with one part less. **Use #484 instead of #461.**

## Cycle 13: the outlook as numbers, read from the release

**What can be read (no returns looked at).** The table of release lines is no help: of about 60,000 "guidance" lines a year most are phone numbers, people and results of the quarter; 1,000 to 1,500 releases a year have a line on profit per share there and the headings settle under a tenth. The running text is better: a pattern for ranges ("$a to $b", with unit, loss, brackets), the metric named last before it, the period named last before it (quarter or year), adjusted or GAAP, and whether the text calls it the earlier range (`words/gn.py`, 20 seconds a year). 4,400 to 5,100 of about 10,800 releases a year have a range; 1,100 to 2,100 one for the year's profit per share, 1,200 to 2,200 for the year's sales.
- **By hand**, 54 windows in three years: numbers right in all but two or three, metric in about nine of ten, period wrong in eight of the first 40 (mostly "third quarter of 2018" read as the year; repaired, then one or two of 14).
- **By machine**, the better check: where a release itself names the earlier range (5,753 cases), it is exactly the one I read in the release before in 87% for profit, 86% for sales, 94% for EBITDA. A mistake in either reading breaks this.
- Matched with the last release (same metric, same kind, same fiscal year, within 35%): about 2,200 releases a year, 46% up, 32% the same to the cent, 22% down. Median raise 4 to 5% of the year's profit, 2% of its sales. 34% of those up say "raised" in the first lines and 7% of the same; of those that say "repeated" nearly all are the same. So numbers find about twice as many raises as words, and quiet ones above all.

**Expected, before the look** (bp in days 22-63, close).
1. Up 45, same -25, down 0. Raised in numbers but not in words 30 (a quiet raise is a smaller one); raised in both 70.
2. **Size**: up by less than 2% / 2 to 6% / more than 6% of the year's profit: 25 / 45 / 80. Wrong if flat.
3. **Hidden cut**: the year's range is the same though the quarter beat the estimate, so the rest of the year was cut by as much: -50; the same without a beat -10. And in general, the change of the year less the beat of the quarter ("the rest of the year") orders the returns better than the change of the year alone.
4. First raise in numbers against a raise again: 65 against 20, as for the words.

**Seen** (own, close, 41 event rows x 5; bp in days 22-63 (t), then 12-17 / 18-23 / 2020-23):

| Event | a year | 22-63 | halves | expected |
|---|---|---|---|---|
| numbers up / same / down | 834 / 558 / 401 | 57 (4.0) / -39 (-2.5) / -29 (-1.4) | 99/23/34; -40/-37/-76; -29/-28/-36 | 45 / -25 / 0 |
| up and raised in words | 293 | 69 (3.2) | 96/50/83 | 70 |
| up, **not in words** | 541 | 51 (2.9) | 101/**8/4** | 30 |
| raised in words, no numbers read | 202 | 46 (2.1) | 75/25/51 | |
| same and repeated in words / silent about it | 178 / 338 | -70 (-2.4) / -30 (-1.5) | -21/-120/-213; -63/6/5 | |
| profit up under 2% / 2-6% / over 6% | 183/180/252 | 26 / 42 / 57 (1.2, 1.8, 2.6) | 18-23: 2/0/30 | 25/45/80 |
| sales up under 1% / 1-3% / over 3% | 114/132/121 | 83 / 122 / 44 | | |
| same range, **quarter beat** / no beat | 214 / 114 | -29 (-1.8) / **-84 (-2.9)** | | -50 / -10 |
| rest of the year over price, fifths 1 to 5 | 230 each | 7 / 8 / -9 / 5 / 19 | | in order |
| change of the year over price, fifths 1, 3, 4, 5 | 250 each | -2 / -23 / 46 / 46 | | |
| up after an up / after none or other | 392 / 443 | 56 (2.8) / 58 (3.2) | 107/19; 93/28 | 20 / 65 |

**Meaning.** (1) Numbers confirm the raise and the repeat by a second, independent reading, so the finding is about outlooks and not about a turn of phrase. (2) **Size**: the order is as expected for profit but flat within its error, and there is none for sales. A raise is a yes or no. (3) **The hidden cut is wrong**: the same range after a beat is no worse, if anything better than after none, and what the change implies for the rest of the year orders nothing. (4) The surprise: since 2018 a raise that the company does not put into its first lines gives 8 bp, and one that it does 50; and a repeat that is not said gives 6, a said one -120. **It is what the company chooses to say, more than what the numbers do.** (5) "First against again" does not hold in numbers (58 and 56). So either the first *mention* is the news, or the first-raise result of cycle 8 was partly luck. This must be cut open.

## Cycle 14: is it the first raise or the first time it is said?

**Expected, before the look.** Raised in words for the first time, though the numbers had gone up last time already: 70. Raised in words again, numbers up again: 25. If instead the first one is weak (under 40) where the numbers were up before, the turn is what counts and numbers are too noisy. Books: numbers up less same, to the next release 1.1 (1.5/0.8), worse than words (1.64); numbers only where words say nothing 0.6; mean of words and numbers 1.7, no real gain. If so numbers are closed as an alpha and stay as a proof.

**Seen** (own, close, 11 event rows, 12 books).

| Event, bp in days 22-63 | a year | | 12-17 / 18-23 / 20-23 |
|---|---|---|---|
| first raise in words | 343 | 85 (4.3) | 99/74/117 |
| - numbers had gone up last time already | 61 | 64 (1.5) | 104/32/102 |
| - numbers had not | 84 | **119 (3.3)** | 110/126/170 |
| again in words, numbers up | 124 | 46 (1.8) | 94/16/12 |
| numbers up, words silent, last time said | 64 | 14 (0.3) | 159/-79/-26 |
| numbers up, words silent, last time not said | 477 | 55 (3.2) | 94/21/9 |
| repeated in words, numbers up last / not | 60 / 112 | -56 / -65 | 25/-146; -34/-103 |

| Book, until the next release | Gross | 12-17 / 18-23 / 20-23 | After the words: all, 18-23 |
|---|---|---|---|
| words (#452) | 1.66 | 1.65/1.70/2.02 | |
| numbers: up less same | 1.43 | **2.14/0.95**/1.06 | 0.84, 0.30 |
| numbers: first up less same | 1.35 | 1.97/0.92/1.04 | 0.81, 0.33 |
| numbers only where words are silent | 1.09 | 1.83/0.55/0.42 | 0.85, 0.30 |
| words + numbers | 1.80 | 2.39/1.42/1.56 | 0.93, 0.41 |
| words with which the numbers agree | 1.57 | 1.66/1.54/1.91 | 0.01 |
| change of profit / of sales outlook, by size | 0.83 / 0.75 | 1.04/0.67; 1.17/0.43 | 0.46 / 0.39 |

**Meaning.** The turn is real where both readings can be had: a first raise in words that is also a turn in the numbers pays 119 bp, in both halves, with t 3.3 on 84 a year. Said again or up again pays less, above all since 2018. Where the words are silent, the numbers were worth 1.83 until 2017 and 0.55 since: programs that read numbers came, and what is left sits in what the company puts in front. My expected 1.1 for numbers was too low, 1.7 for both about right (1.80), but since 2018 both together are worse than the words alone (1.42 against 1.70). Size makes it worse, not better. **Numbers are closed as an alpha: they prove the words and add nothing lately.** Not sent to the lab (reading the ranges takes 4 to 5 minutes, over its limit of 180 seconds).

# Peers' words

## Cycle 15: does one company's first raise speak for those that have not reported yet?

**Question.** A company turns because its customers do, and its peers sell to the same ones. Peers: the 20 nearest 10-K texts, and the form of the researcher of peers (#395: nearness times how much larger the peer is). What the peers' *prices* did is his; I ask what their *words* add to it.
**Expected, before the look.** He found that everything else a group says is in the peers' prices already, so I start sceptical. Mean of the peers' states (first raise less repeated, to their next release): 0.7 gross, 0.4 after #395 and #232. Only fresh words (21 sessions) for followers that have not reported for 42 sessions: 0.6; for followers that just did: 0. Random companies of the same two-digit industry: 0.2. **Wrong if** random does as well, or nothing is left after #395.
**And for the own word:** a repeat while many peers raise -90 in days 22-63, while few do -40; a raise among raising peers 60, alone 100 (nobody else says it).

**Seen** (own, close, 6 event rows, 12 books; then each book after the stored P&L of #395, #232 and #452). Peers' raises are rare: in a typical case 5 to 10% of a stock's 20 peers stand at a first raise.

| bp in days 22-63 (t), 12-17 / 18-23 / 2020-23 | few peers raise | middle | many |
|---|---|---|---|
| own first raise | 109 (3.7), 82/130/164 | 119 (3.2), 165/78/157 | **37 (1.2)**, 80/6/48 |
| own repeat | **-14 (-0.5)**, 33/-72/-126 | -79 (-2.9), -44/-121/-126 | -67 (-2.0), -20/-109/-160 |

| Book | Gross | 12-17 / 18-23 / 20-23 | After #395 | After #395, #232, #452 |
|---|---|---|---|---|
| peers' words, state, 20 nearest texts | 0.24 | -0.24/0.62/0.40 | 0.20 | -0.08 |
| the same, weighted to larger peers | 0.15 | -0.23/0.49/0.25 | 0.25 | 0.05 |
| random companies of the industry (control) | -0.48 | -0.34/-0.59/-0.70 | -0.47 | -0.30 |
| only raises / only repeats | 0.20 / 0.12 | 0.16/0.24; -0.28/0.40 | 0.41 / -0.15 | 0.23 / -0.32 |
| fresh words, follower due / just reported / all | 0.01 / 0.13 / 0.47 | | -0.06/0.05/0.38 | -0.14/-0.03/0.24 |
| own word less the peers' | 0.69 | 0.98/0.48/0.70 | 0.65 | 0.25 |

**Meaning.** **No: a first raise says nothing for the peers that have not reported** (0.01 where I expected 0.6; the state 0.2 where I expected 0.7). It is not that the peers' prices have it already, as the series has no correlation with #395 (0.02) and there was nothing before taking it out. So it adds nothing to the work on peers. The turn belongs to the one company, which fits that its raise pays when few peers raise and not when many do. The second half of the question went the way I wrote down: a repeat is worse when peers raise (-67 against -14), a lone raise better (109 against 37). But each difference is only 1 to 2 standard errors.

## Cycle 16: two loose ends

**Question.** (1) "Said" in cycle 13 meant the first 1,500 characters. Is a raise that is said further down as good, and is one that is said nowhere worth nothing? If the silent ones are only other words for the same ("now expects"), the finding is about my list of verbs. (2) The own word weighted by the peers (a raise by how few raise, a repeat by how many), one form, linear in the rank, no tuning.
**Expected.** (1) Said in characters 1,500-6,000: 55, since 2018 40; said nowhere in 30,000: 45, since 2018 0. (2) 1.75 against 1.66: inside the noise, so not worth the peers' table.

**Seen** (own, close, 8 event rows, 3 books).

| Year's range up, and ... (bp in days 22-63) | a year | | 12-17 / 18-23 / 20-23 |
|---|---|---|---|
| said in the first 1,500 characters | 293 | 69 (3.2) | 96/50/83 |
| said in 1,500-6,000 | 68 | 81 (2.2) | 68/91/102 |
| said after 6,000 | 28 | 54 (0.9) | 112/-10/40 |
| **said nowhere** | 445 | 46 (2.4) | 104/**-5/-15** |
| - but the earlier range is named beside it | 68 | 94 (2.2) | 165/24/122 |
| - not even that | 377 | 37 (1.8) | 92/-10/-36 |

Own word 1.66; weighted by the peers 1.68; raise and repeat anywhere in 6,000 characters 1.75 (1.77/1.77; 2020-23 1.90).

**Meaning.** As expected. Since 2018 a raise pays only when the company *states that it is one*, and then also far down the page or by naming the old range beside the new. A reader who has to fetch the last release to see it gains nothing any more. So it is the statement and not its place, and not my list of verbs alone. The form with 6,000 characters is a neighbour of #452 on the flat part, and I do not switch to it. The peers' weight changes nothing: closed.

## Cycle 17: new paragraphs in the risk factors: not done, and why

The coordinator asked for it only if 1 and 2 leave me convinced. They don't. (1) Cycle 4 has most of the answer: which words are new does not matter (#421 0.51, with 0.18 since 2018), that something is new does (#423 0.91). Sorting new paragraphs into customer, debt, cash and court is the same question with finer bins and fewer events each. (2) The yardstick of last year's quarter matters for text with seasons, which is management's discussion and not the risk factors; most 10-Qs only refer to the 10-K there. (3) Twice now a finer reading (size of the raise, rest of the year, peers) was worse than the plain yes or no. If it is taken up later, then for the discussion section of the 10-Q only, as one test, expected 0.1 over #424.

## Round 2: how often I looked

About 360 more cells and books (205, 67, 42, 43 by cycle) and 2 lab results: about 2,020 and 49 in all. No lab alpha came from cycles 13 to 16.

**Checks at the end:** #449, #454, #459, #484 and #485 have passed on real data; the lab now calls #445 weak (0.88, no longer over the luck bar).

## Next questions after round 2

1. **Other statements of change.** If what counts is that a company states a change itself, the same should hold for stated changes of other plans: capital spending, store openings, savings targets, dividend policy, each as first stated or repeated. A plain word list, one family, all reported.
2. **Who repeats?** The short side rests on 385 events a year and nearly all of it on 2018-2023. Is it the repeat, or the kind of company that repeats (late in the year, covered by few, paying dividends)? A control by matched companies with an outlook and no repeat.
3. **Trading it dearer or cheaper**: the gain comes after day 22, so the trades could be spread over two or three weeks and taken only in the closing auction; what does #484 keep at $10M?

---

# Round 3

The audit (`coordinator.md`, 10:10) did not refute the word alphas but says to expect gross 1.5 from the mean and 1.2 from #452, does not confirm "only the first raise pays", and finds that "repeated" rests on 2021-23. I take all three over.

## Cycle 18: other changes of plan that a company states itself

**Counted first, no prices.** Nineteen kinds of statement in the first 8,000 characters of a release, a year, new against the last release, and the share of these in the liquid third: dividend raised 348 (0.46), buyback program 365 (0.41), debt paid 326, long-term targets 204, price increases 171, closings 148, dividend started 132, layoffs 91, new savings program 86 (0.31), hiring 66, strategic review 49, special dividend 43, dividend stopped 33, production outlook raised 21 (0.58), capital spending lowered 16 and raised 11 (0.45), savings target raised 15 (0.45), margin target 12, openings raised 9. Then I read a few windows of nine kinds: price increases tell of the past quarter, long-term targets are mostly boilerplate, new programs are mostly "previously announced", openings are talk of growth, "dividend stopped" caught debt reductions. Raised dividends and buybacks are known from cycle 2.

**Chosen, four kinds, patterns made tighter before any look at prices:**
1. **Capital spending** of the year raised or lowered: stated in words, or the range in dollars changed against the last release (cycle 13's reader; 59 up and 70 down a year).
2. **Savings or synergy target raised.**
3. **Dividend policy**: started or taken up again; suspended or cut.
4. **A new savings or restructuring program**, without "previously".

**What this sample can show at all.** A stock's own move over two months has a spread of about 15 to 18%. With 20 events a year the error of the mean is about 110 bp, with 130 a year 45. So with few events only effects over 250 bp can be told from nothing.

**Expected, before the look** (bp, days 22-63, close): spending up -20 and down +30 (companies that invest more do worse later, and restraint is believed late); savings target raised +60; dividend started +80, stopped 0, as bad news is taken at once; new program -20. In the liquid third the same signs and half the size. **Wrong if** stated good changes (target raised, dividend started) give nothing: then the raise of the outlook is special and "stating a change" is no rule.

**Changed before any look at prices:** the owner now assumes a book of $1 million, so few and large events are no longer preferred; gross comes first, then the lab's net at $1 million. The four kinds stay, and the free fifth place goes to a broad one: **price increases stated** and not in the last release (171 a year, 0.35 liquid). It tells of the past quarter more than of a plan, so I expect little: +15. Each kind is also judged as a book held to the next release: good statements together 0.6 gross expected, prices 0.3.

## Cycle 19: "repeated": the repeat, or the kind of company?

**One design, one look.** For every repeat (first 1,500 characters) two controls. *The same company at another time*: its release nearest in time, within six quarters, that gives a range for the year but says neither raised nor repeated nor lowered. *An alike company at the same time*: a release of the last five sessions, same two-digit industry, with a range but none of these words, nearest in ranks of size, volatility, half-year return and the move on the release. Difference of own moves, days 22-63 and 2-63.
**Expected.** Repeats -52 in days 22-63. Same company otherwise -20, so the repeat itself -30; alike company -5, so -45. In 2021-23 the difference to both -80 or more, before 2021 about -15. **Wrong, and the short side goes,** if the same companies do as badly when they do not repeat.

**Cycle 18, seen** (own, close, 28 event rows, 6 books; bp; the tighter patterns leave fewer events than counted above).

| New statement | a year | days 2-5 | 6-21 | 22-63 (t), 12-17 / 18-23 | 64-126 | expected, 22-63 | liquid third, 22-63 |
|---|---|---|---|---|---|---|---|
| spending up (words or range) | 54 | -6 | 22 | 41 (0.8), 44/38 | 18 | -20 | -15 (-0.2) |
| spending down | 68 | 29 | -31 | -31 (-0.9), -6/-54 | 20 | +30 | -10 (-0.1) |
| savings target raised | 15 | 39 | -34 | -6 (-0.1) | -215 (-1.7) | +60 | -189 (-1.9) |
| **dividend started** | 28 | 36 (2.2) | 31 | 60 (1.0), 31/83 | **161 (2.7)**, 181/146 | +80 | 67 (0.6) |
| dividend stopped or cut | 12 | 34 | 1 | -11 (-0.1) | -99 | 0 | -92 (-0.5) |
| new program | 12 | -5 | 34 | 9 (0.1) | 26 | -20 | 80 (0.6) |
| price increases stated | 171 | 14 (1.7) | 2 | 41 (1.7), 84/7 | -9 | +15 | 17 (0.4) |
| for comparison: outlook raised | 557 | 6 | 14 | 61 (3.8), 87/43 | 52 (2.4) | | 23 (1.2) |
| first raised | 343 | 10 | 20 | 85 (4.3), 99/74 | 34 | | **58 (2.5)**, 59/56 |
| repeated | 385 | 11 | -27 | -52 (-2.6), -14/-92 | -44 | | -37 (-1.4) |

Books, to the next release: spending down less up -0.11, savings target 0.29, dividend started 0.18, new program -0.21, price increases 0.51 (0.64/0.40; net 0.18), the three good ones together 0.35 (0.54/0.17; net 0.05). Expected 0.6 for these and 0.3 for prices.

**Meaning.** **"A change the company states itself" is no general rule.** Spending goes against both of my signs, a raised savings target gives nothing, prices are weak and older than 2018, and no book is near the luck bar. The raise of the outlook is special: it is a statement about the profit itself. The one trace is the dividend that is started or taken up again: plus in all five windows and in both halves, about 310 bp over half a year, day 1 included, but on 28 events a year and with no book to show for it (0.18). Ten rows and five windows give such a row by luck easily enough. Closed from the side of words; dividends themselves are a table and need no words.

**Cycle 19, seen** (4,621 repeats of 1,068 companies; 4,009 have the same company at another time, in the median one quarter away, 3,671 an alike one; t by months).

| bp | all | 12-17 | 18-20 | 21-23 |
|---|---|---|---|---|
| **days 22-63:** repeats with the same company | -71 (-3.4) | -45 | -29 | **-166 (-3.8)** |
| the same company, no repeat | -36 (-1.7) | 26 | -36 | **-170 (-4.2)** |
| **difference** | **-35 (-1.2)** | -71 (-2.3) | 7 | **4 (0.1)** |
| repeats with an alike one | -55 (-2.8) | -17 | -28 | -159 (-3.7) |
| alike company, same time | 1 (0.1) | -9 | 21 | 5 |
| difference | -56 (-1.8) | -8 | -49 | -163 (-2.4) |
| **days 2-63:** difference to the same company | -60 (-1.9) | -89 (-2.7) | -32 | -24 (-0.4) |
| difference to the alike one | -89 (-2.5) | -22 | -88 | -232 (-2.7) |

**Meaning. It is the kind of company.** In 2021-23, where nearly all of the gain is, the same companies fell as much after releases in which they did not repeat. Size, volatility, half-year return, the move on the release and the industry do not explain that kind: the alike ones did nothing. What remains for the repeat itself is -35 with a t of 1.2, and it comes from 2012-17. I had written that the short side goes in this case, and it goes. One reservation: the control is mostly the quarter next to it, and a company that has just repeated still is in the same state, so the control may take away a part of a true effect. That is no reason to keep money on it.

## Cycle 20: the mean without "first" and without "repeated"

The audit does not confirm "first", and the control does not confirm "repeated". So the promise becomes: **any stated raise, until the next release, plus the headline above the estimate**; with unchanged report and buyback as before, equal weights. Nothing else is changed. **Expected:** 1.8 at the close, net 1.25; 2.2 at the open. It will look worse than #484 (2.12) in the sample, by about what the two doubtful parts added there, and less in 2021-23 above all.

**Seen.**

| Test | What | Sharpe (t) | 12-17 / 18-23 | 2020-23 | Turnover | Net $1M (half-life) | Liquid third |
|---|---|---|---|---|---|---|---|
| **#666** | plain mean: stated raise or outlook above the estimate, unchanged report, buyback; close | **1.98 (6.7)** | 2.37/1.80 | 1.77 | 5% | **1.42 (0)** | 0.95 |
| **#668** | same, open | 2.38 (7.8), 09:35-10:00 2.23 | 2.76/2.21 | 2.12 | 5% | 0.49 (0); from 09:35 0.67 | 1.08 |
| #670 | its first part alone, close | 1.60 (5.6) | 1.95/1.38 | 1.43 | 4% | 1.20 (0) | 0.99 |
| #672 | same, open | 2.04 (6.7), 09:35-10:00 1.85 | 2.31/1.87 | 1.87 | 4% | 0.76 (0); from 09:35 0.82 | 1.12 |

**Meaning.** Expected 1.8 and 2.2, got 1.98 and 2.38: dropping both doubtful parts costs 0.14 (#484: 2.12), most of it since 2020 (1.77 against 2.05), where "repeated" had its gain. Positive in all 12 years; 2.16 after styles; 0.96 like #484. **#666 / #668 are now my form of record.** Of what the audit or my own control has put in doubt it holds only the buyback, which I trust by half. I would still count on about 1.5 gross and 1.0 net.

## Round 3: how often I looked

About 230 more cells and books (146 in cycle 18, 84 in the one design of cycle 19) and 4 lab results: about 2,250 and 53 in all.

**Look-ahead checks:** #666, #668, #670 and #672 are still waiting (about 11:25, behind 180 others). Their parts have passed in the same or nearly the same form: #444 (raised, longer hold), #454, #417, #409 at the close. They count only once their own check is a pass.

## Next questions after round 3

1. Dividends started or taken up again, from the table of dividends and not from words, with all companies and not only those that say it in a release of results: the one trace of cycle 18.
2. Why did the companies that repeat their outlook fall by 1.7% a quarter in 2021-23? Something they have in common, which industry, size, volatility and half-year return do not show, was sold in those years. That would be a risk factor for the book more than an alpha.
3. Nothing more from words at the close until new data come (transcripts of calls, texts of 8-Ks without results).
