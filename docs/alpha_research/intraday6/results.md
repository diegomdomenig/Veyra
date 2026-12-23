# Round 6: results

**Idea and test agents must not open this page.** It shows 2018-2021.

Each idea was tested on 2012-2017 first. Its rules and a bar for later years were then fixed and committed, and only then was
2018-2021 priced, once. 2022-2023 has not been looked at for any of these trades. Numbers are basis points per trade before
costs (gross), the t-statistic, and the modelled cost. "Ex-6" is the gross result without the six best days.

## Falls and jumps within the day

| Trade | 2012-17 | 2018-21 | Trades | Ex-6 | Cost | Against its bar |
|---|---|---|---|---|---|---|
| FA-04: down 8%, no news, bought a minute later, sold at the close | 42.9 / 3.5 | **55.5 / 3.9** | 4,341 | 28.0 | 13.5 | **passes** (30; 17 ex-6; no worse than PF45) |
| FA-04 marks: only falls with two or three marks of a forced seller | 48.8 / 3.5 | 46.0 / 3.3 | 2,626 | 19.7 | 11.8 | trade earns; the marks add nothing (-4.6 against the other falls, bar +10) |
| OF-03: down 8% while shorts are locked out | 72.9 / 4.0 | 34.3 / 1.7 | 1,487 | 3.5 | 21.7 | **fails** (45; 15 over control: -11.4) |
| PF45 on days with five or more earlier fallers | 62.9 / 2.8 | **65.4 / 3.0** | 2,502 | 23.8 | 12.4 | **passes** (35; 10 over the other falls: +42.2, t 2.1; 16 ex-6). About 75 against 19 without March 2020 |
| SH-02: fourth or later stock of a sector to fall 8% that day, hedged with the sector fund | 57.5 / 2.9 | **92.2 / 4.1** | 966 | 48.8 | 12.5 | **passes** (40; 18 ex-6; over the first three: +57.1, t 3.2) |
| PX-06 repair: resting bids below fair value after a fall of 8.5%, to the close | 47.2 / 3.7 | **35.9 / 1.7** | 5,103 | 12.3 | 4.8 | **passes, just** (25; 12 ex-6; net per dollar traded 31.1 against 9.3 for buying at the market) |
| WC-01: unexplained fall yesterday, sold short at the open | 19.6 / 1.4 | 4.5 / 0.3 | 303 | - | 4.4 | **fails** (10; over its control: -13.9) |
| SH-10 repaired: up 8% yesterday, gaps up 2% or more, sold short from the open to the close | 93.8 / 3.6 | **62.1 / 1.9** | 934 | 20.2 | 5.5 | **passes** (40; 30 over control: +51.5; ex-6 above 0) |

- FA-04 is PF45 with a cleaner entry, not a new trade: +7.7 over PF45 (t 3.8). PF45's own 2018-2021 had been seen in earlier rounds.
- For stocks that have just fallen 6-8%, real spreads are 1.7-2 times the model's: add 1-5 bp to the cost of every fall trade.
- SH-10 as first written (no news, no limit on names per day) fell from 129.4 to 7.0 (t 0.2, ex-6 -34.3). The repair was made on
  2012-2017 only, but the pass is thin (t 1.9), and shares to borrow after such jumps can be scarce or dear: not in the cost.
- The count of fallers is a cut of the same trades as FA-04, not a second trade. Its 2,502 trades fall on 163 days, so it is
  a few large days a month: position limits for the day matter more than the average per trade. The condition was suggested by
  three days of 2015-2016.
- PX-06's own story (short sellers are locked out, so only owners sell to us) failed on 2012-2017. What passed is the saving on
  the spread. Its bids are filled in the weaker names, so it earns more per dollar used, not more in total.
- **All of these fall trades are one bet**: stocks that dropped hard in the session and are bought until the close. Many of their
  trades are the same trades. The most promising form is the one that asks for company: several stocks, best of one
  sector, falling together.
