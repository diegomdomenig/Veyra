# events: what happens to a company besides its results

All numbers 2012-2023. "Residual" = the stock's return without market, industry (sic2), beta, volatility and size (model `core`), in basis points (bp). Event tables are my own scripts (looks are counted here); Sharpe ratios come from the lab. The book is $1 million: gross first, then the lab's modelled net at that size, and the size of the stocks concerned.
Time of a table row: "day 0" is the session of the first closing decision that may know the event; the columns after it begin at that close. `o->c` and `10->c`: from the opening auction, or from the average of 09:35-10:00, to the close, in the session of the first opening decision that may know it.

## What I believe now

(empty: nothing tested yet)

## Cycle 1: every kind of filing once

Written before any look (2027-01-02, 10:55).

**Question.** Which events besides results go on moving the price after one could know them? I look at every kind once with a sign and a horizon said before, so that luck can be counted.

| Kind | Sign | Where I expect it | Reason, and who is on the other side |
|---|---|---|---|
| Shares sold at a fixed price (424B5, 424B4) | - | days 22-63; in days 1-5 rather a small relief (+) | companies sell when the price is high; the buyers of the deal believe the story told. The relief: the stock was pressed until the deal was placed |
| Resale by holders (424B7), private sale (8-K 3.02) | - | 6-63 | holders who got shares cheaply sell for weeks |
| Shelf S-3 | - | 6-63 | a small company that files one needs money soon. S-3ASR (large companies, a formality) is the control: nothing |
| Lock-up end | - | days -5 to +1 | known date, sellers all at once. Should be known to everybody by now |
| New listing | - | 22-63 | optimists set the price, shorts are dear |
| Spin-off listed | + | 22-63 | holders of the parent throw away what they never chose |
| Buyer in a takeover (S-4, 425, proxy) | - | 6-63 | overpaying; in deals for shares arbitrageurs short the buyer |
| Target | + | 1-63, small | the spread to the offer price is the pay for the risk that it fails |
| Own tender offer | + | 1-21 and after | the company knows its value |
| 13D, proxy fight | + | 1-21 | somebody makes the managers work; the price takes weeks to believe it |
| 8-K: agreement signed 1.01, new control 5.01 | + | 1-21 | good news without a number is hard to value |
| 8-K: agreement ended 1.02, debt due 2.04, restructuring 2.05, impairment 2.06, listing at risk 3.01, auditor 4.01, old accounts 4.02, officers 5.02 | - | 2-63 | bad news told in dry words late in the day; funds that hold it sell slowly |
| 10-K/A, late filing, form 25, form 15 | - | 2-63 | trouble with the books |
| 7.01, 8.01, 5.03, 5.05, 5.07, 5.08, 13G | + / - | nothing | controls |

Wrong if: no kind outside the controls is beyond a t of 3 in the window named, or the controls are as strong as the rest.
