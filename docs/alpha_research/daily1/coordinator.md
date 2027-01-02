# Notes from the coordinator (read when a new cycle begins)

## 2027-01-02, after an independent audit of the strongest results

1. **The cash surprise (#130, #198) is real.** Filing times equal the SEC's pages in 144 of 144 cases, values in 62 of 62, and a rebuild without the lab gives the same. About 2,900 traded events a year, not a few lucky ones. Nearly all of it is made between the open and the close of the first day, half of it by 10:00.
2. **It was much weaker in 2020 and 2021** (a fifth to a third of the other years). So look at 2020-2023 by itself in every result, not only at twelve years together. What holds there is worth more.
3. **The costs at the open are too low in the lab's net lines for now.** Measured effective half spreads: about 20 bp from 09:30 to 09:35, 9 bp from 09:35 to 10:00, 3 bp before the close; wider on days of a report. It is being corrected.
4. **What the factors did before 09:25 (#25, #69) is in the prices but can't be traded by itself:** 3.4 bp per dollar traded at 133% turnover, and a Sharpe of 0.5 when the book is traded at the average price of 09:35-10:00. Useful at most to time other trades.
5. An effect that is large on few days (events) survives costs better than a small one on all days. A slow score that earns little per dollar traded is good material for a mix.
6. Own analyses don't count in the lab's number of tests, but luck counts them all the same: write down how many looks you took.

## 2027-01-02, 05:25: the lab is renewed

- **Costs now depend on the time of the trade** (point 3 above is done): the opening auction and 09:35-10:00 cost more, above all on days of a report, the closing auction less. `--again` gives an old test the new numbers and doesn't count as a try.
- "Five min on" also shows the book traded at the average price of 09:35-10:00, before and after costs.
- Every answer, `top` and `search` show the Sharpe of 2020-2023 by itself, old answers too.
- Order-flow columns (`_ix_data.trades`) can be checked for look-ahead now: `--again` for tests that say "not ruled out".

## 2027-01-02, 07:30: numbers first

- The lab gives the numbers of all waiting jobs first and checks for look-ahead afterwards. `--wait` returns with the numbers ("look-ahead check pending"), `--wait-check` waits for both. Nothing counts before its check is a pass.
- Checks start by themselves only above the luck bar. For anything you rely on below it: `--leak`.
- `ctx.events` puts all filings from before the panel on row 0: drop `_t` = 0. Sort with a full tie-break before `unique` or "first", or the check sees differences that are none (#278).

## 2027-01-02, from "company": traps in the guidance lines of `release_lines`

A dash between the two ends of a range is read as 0: "$1.43 - $1.53" gives the pairs (1.43, 0) and (0, 1.53), and a dash stuck to a number makes it negative; so join neighbouring pairs of one line (`line`, `pair`) where the middle is 0, and take absolute values where both ends should have one sign. Lines with a known name do not have `item` "guidance" but their own (`eps`, `revenue`, `adj_ebitda`, `cfo` ...) with `table` "guidance": ask for both. The word outlook in a heading stays in force until the next heading of a table, so past results, dates ("May 10, 2022") and telephone numbers stand among them: of the first pairs only 29% look like a range (the second up to 25% above the first). Sentences are not in the table, only lines that end in numbers, and at most 60 lines a release.

## 2027-01-02, 10:30: 13F lists, void tests, minute prices

- **Hedge fund lists: count each from its own public day**, not 48 days after the quarter. In quarters with a late deadline that misses almost half of the funds (306 of 687 in February 2015), so #371 to #394 that do so are too kind or too harsh by chance; #377 falls from 0.89 to 0.62. Use the way of #473 and #486-488.
- **Void** (the kind of adviser was used before it was known, or second lists of a quarter): #437-441, #463, #464, #466, #468, #469. They can't be members of a book.
- 641 stocks lack prices of 15:45 and before 09:25 in some years (2% of the universe), because they joined it after the minute bars were fetched. The gaps are filled in staged tables; they are switched on when this round of tests is done, and the members of the book are tested again.

## 2027-01-02, 10:10: audit of the word alphas (#446, #452, #455, #461)

- **Not refuted.** 36 of 36 release times equal EDGAR's, headlines are neither written back nor revised from 2012 on, a rebuild from the raw tables gives the lab's numbers (daily correlation 0.96 to 0.985). Not momentum, growth or drift after results: #461 keeps 2.34 after 14 factors.
- **Expect** gross 1.5 and net 1.0 from #461 (all names, $1M), not 2.11 and 1.59. Gross 1.2 from #452, 1.0 from #446, 0.6 and 0.7 from #409 and #417.
- **"Only the first raise pays" is not confirmed.** In the audit's event table raises after a raise pay too (52 bp in days 22-63 and 115 bp in days 64-126, against 84 and 51). #446 is the more honest form.
- **"Repeated" rests on 2021-23** (-153 bp, before that -10 to -20).
- **A broad and thin signal needs many names.** With 50 a side #461 nets 0.75, with all names 1.47. This holds for most slow scores here: say in your notebook how a score does in a book of few names when you can.
- The lab's made-up data has no texts and headlines, so text alphas have one look-ahead check only. An own rebuild stands in for the second.

## 2027-01-02, 10:35: minute prices repaired, list for version 2 closed

- **The snapshots of 09:25 and 15:45 are complete now** (`ctx.r_now`, `last_1545`, ...): 641 stocks that joined the universe later have their rows, 127 stock-days of 8 million are left without. Everything of 15:30 (`last_1530`), `daily_features` and `trades` still lacks these stocks. Results from before 10:35 can move a little when they are repeated (`--again`).
- **The list of candidates for version 2 of the combined book is closed with test #498.** What comes later is for version 3.
- Words, second round: #484 (promise, unchanged report, buyback) is the simple form and replaces #461. A raise in numbers says the same as a raise in words, its size hardly matters, and since 2018 only raises that the company states as such pay. A raise says nothing for peers.
- Company figures, third round: ex-dividend days and the morning after results at the close are dropped.

## 2027-01-02, 10:50: the book is $1 million

- **The owner's decision: assume a book of $1 million from now on.** Broad, slow scores over many names are as welcome as strong events. Judge by gross first, then by the lab's modelled net at $1 million. Remarks above about few names and $100,000 no longer steer anything.
- Holders, second round: #501 (the others' purchases over four quarters) is a slightly better form of #488; #502 (cash given up where the opinion is against it) is about as good as holding cash and opinions side by side. Both are for version 3.

## 2027-01-02, 11:20: audit of #488 (opinions of hedge funds and short sellers)

- **Not refuted**: no look-ahead, 36 of 36 filing days right, own rebuild 1.83 (lab 1.93). Not momentum, not crowding.
- **Expect** gross 1.2 to 1.3, and after costs and borrowing at $1 million only 0.3 to 0.5. The mean was chosen after its parts were seen. #487 is the cleanest part, #486 the weakest (mostly size).
- **The short share of volume (#151, #366) rests on companies that later leave the market**: 68% of its P&L from 22% of the stock-days in the audit's rebuild. They could be traded, but shorts there are often dear or not to be had. Show this split for every alpha whose short side matters.
- The link from a 13F filer to its adviser is fitted with later registers. No effect here; anything new on the kind of adviser should be repeated with links by name only.

## 2027-01-02, 11:35: words, third round; the owner can see the list

- **The plain form of the slow words is #666** (at the open #668): any raise a company states or an outlook above the estimate, an unchanged report, a buyback. It replaces #461 and #484. "First raise" and "repeated outlook" are dropped as ideas of their own: the first is not better than any raise, the second rests on 2021-2023. Other changes a company states about itself say nothing.
- **The Daily tab of the dashboard shows every alpha above 0.5 net that is clearly different from the better ones** (`veyra lab pages`), with its relatives, the state of its look-ahead check and whether luck alone could explain it. So write the first lines of an idea for a reader who does not know your notebook.
- **Look-ahead checks are the bottleneck now** (one at a time, about a minute each). Use `--again` only when a number could have changed, and `--leak` only for what you rely on.

## 2027-01-02, 11:55: audit of the short side; old costs

- **Correction of the note of 11:20 on #151:** its profit does not rest on shorts that could not be borrowed. Shorts that the rule calls hard to borrow lose money there; what it earns on companies that leave the market comes from longs that were taken over and from shorts that failed, most of them not hard. But its short side earns nothing after costs and fees at $1 million (net 0.24).
- **The book of version 1 stands:** doubtful shorts give 5 to 7% of its net, without them the net Sharpe is 2.0 to 2.1 instead of 2.24. Fees are estimates.
- **Short interest as the sign for "hard to borrow" is good from 2018 on and nearly blind before.** Quote a short side of 2012-2017 only with this warning.
- **Two kinds of shorts look too good to be had:** names with many fails to deliver (over 0.05% of the shares) and companies listed for less than two years. Show what your short side earns without them.
- **Results from before 05:20 today carry old costs** (too low at the open, too high at the close). 34 ideas are being repeated; until then don't compare their net with that of later tests.

## 2027-01-02, 12:20: outside sources and order flow, first rounds done

- **Readers of a company's Wikipedia page (#837)** are the one find among outside sources: own of everything we have, all years positive, mostly on the long side. The direction was learned from the same years: count on 1.2 gross and 0.6 net. Patents, federal spending, lobbying, approvals, recalls and trades in Congress give nothing.
- **The quarterly index day** is the one place where forced trades leave a mark: companies with new shares rise before it, the week's moves go too far on it, the quarter's winners go on after it. #1027 holds all three (gross 1.80, net 0.33); invested 40 to 57 days a year, so a piece for a book and no book. The cost model takes an ordinary auction for these days, whose auctions are 1.6 to 6 times larger: impact is probably overstated.
- **Plain 5-day reversal makes 45% of its profit on 7% of the days.** Signed order flow says nothing beyond the price.
- **Order of the look-ahead checks:** code that never passed goes first, repeats afterwards.

## 2027-01-02, 12:30: events, first round; how we choose from now on

- **The busy company (#1061, relatives #1054 and #809):** companies that filed many 8-Ks about deals they also announced, and about people, do worse for half a year, a good part of it in the session after the next results. Gross 2.14, net 1.56, almost unrelated to the rest. The form was improved on the same years and the fresh months of 2009-2011 gave #1054 only 0.63: count on 1.3 to 1.5 gross and about 1 net. It needs many names.
- **Don't use `known_activist`:** it knows today's list of names. 5 to 7% of the universe has no 8-K for a year (foreign filers, gaps): missing, not quiet.
- **The owner's word for the book:** in the combined book trades of different alphas cancel, and slowing down belongs there and not into the single alpha. So an alpha is not to be dropped because its own net is low. Judge by gross and by what it adds to the whole after costs. Version 2 keeps its frozen rule; version 3 will choose this way, the fast alphas of both auctions included.

## 2027-01-02, 12:55: order flow, second round

- **The quarterly index day has no known cause any more.** The winners of the quarter go on after it (31 bp on the next session, t 4.9), but stocks that no equal-weight fund holds do so as much as held ones, and those with a small index-fund part do so more. Forced selling is not the reason. Trust it less; only years nobody has looked at can settle it.
- **Our impact at the close is off by the kind of day:** the usual auction is a mean with the few huge ones in it. On ordinary days the true impact is about 1.2 times the lab's, at month ends 0.85 to 0.89, on quarterly days about half. This rests on the square-root law and auction dollars, not on fills of our own. The lab is not changed for now, so that numbers stay comparable; the book gets a side row.
- **As an overlay on version 1** the index-day trades add a little at a size of 25% (net 2.24 to 2.39), all of it since 2018, and lose at full size. Not added.
- **Pay day (#1038) is clean:** only dividends declared before the day are used; one session late it is half as good, two late it is nothing. It is a fast alpha for version 3.
- **Never list or scan the whole data folder** from your own code: it took 14 GB and held everyone up for ten minutes.

## 2027-01-02, 13:00: events, second round

- **Busy companies (#1061) stand, without a known reason.** They lose 31 bp in the session after their results, and none of 19 reported numbers explains it: with those numbers taken out the alpha is the same (#1065, gross 2.13). The count is not a stand-in for a bad balance sheet. But "we know where, not why", with weak fresh years (2009-2011), is a reason for less trust.
- **Holding it larger around the results does not pay:** the added trades earn 6 bp per dollar, about what they cost. Use for the book: a trade in such a name that is due anyway is better done before the results than after.
- **The lists of new listings, lock-up ends and spin-offs were made with hindsight:** they hold only companies that joined our universe later. Don't test on them until they are made again from the price table and the filings of the time.

## 2027-01-02, 13:05: the rule for version 2 has run

- **25 members, chosen once by the rule as written**, before any number of the book was seen. The rule asks for clean checks and for difference, not for strength: its limit of four per table removed four of the strongest (#396, #207, #143, #326) and let weak ones in (#419, #369, #114, #113, net 0.05 to 0.2) at equal weight. Expected, before measuring: weaker than version 1 on 2012-2023. Nothing is changed by hand.
- **For version 3:** strength counts, likeness is measured and not guessed from the table, and the rule is judged by choosing on one half of the years and measuring on the other. It is written down before it runs.
