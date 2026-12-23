# Round 6, third wave: how the public trades, in detail

*2026-12-23. For two idea pairs and their critics. Read `brief.md`, then `brief2.md`: hard limits, cost table, format and lessons hold here too. This page adds a new data source.*

## New data, never used for an idea

`veyra.intraday.retail_prints` (read its docstring; `RP.scan([2016])` gives a lazy frame; **use 2012-2017 only**, the files go on to 2021). One row per name, session and 5-minute bucket (-1 before the open, 0-77, 78 after the close; bucket k is
known at 5(k + 1) minutes after 09:30), from off-exchange prints. Until now we only had shares and number of retail buys and sells per bucket. Now also:

| Columns | What they say |
|---|---|
| `imp_buy`, `imp_sell` | price improvement: shares x tenths of a cent. Over `retail_buy_vol` / `retail_sell_vol` of `trade_buckets` it is what the wholesaler gave the customer per share: his own price for being on the other side |
| `odd_*_n`, `large_*_n`, `large_*_vol` | tickets under 100 shares, tickets of $20,000 or more, by side. Odd lots are only on the tape since December 2013: `odd_*` is near zero before |
| `nn_bb`, `nn_bs`, `nn_sb`, `nn_ss` | prints by sub-penny side (first letter) and tick rule (second): did the public buy into a rising or a falling price? |
| `tick_*` | the same prints signed by the tick rule, so that all flow *less* retail is now clean (`rules/_flow_clean.py`: `tbuy`, `tsell`, also for the panels) |
| `mid_n`, `mid_vol` | off-exchange prints near the half cent: midpoint trades, mostly institutions in dark pools and some wholesalers |
| `op_n`, `op_vol`; `op1_n`, `op1_vol`; `op_big_vol` | small prints at *exactly* the opening auction's price in its first five minutes: orders the public left overnight, filled by the broker at the official open; the same one cent off (the control for chance); blocks at that price |
| `cl_n`, `cl_vol`; `cl1_*`; `cl_big_vol` | the same at the closing auction's price in the 30 minutes after it (row of bucket 78): the public's on-close orders, and blocks done at the close (index and agency trades) |

Counts (no returns were looked at): 2013: 29 million rows, 164 million retail prints, 1.3 million `op_n` against 1.1 million `op1_n`; 2017: 33 million rows, 220 million prints, 1.9 against 0.8 million. So `op_n` less `op1_n` is weak in 2013 and good in 2017.
In 2017 60% of name-days have an `op_n` over 0, 8% have ten or more; 28% have ten or more `cl_n`; half have five large tickets a day. `op_*` and `cl_*` have **no side**. `op_*` is known at 09:35, `cl_*` at about 16:30.
Sub-penny marks of many small stocks are missing in parts of 2016-2018 (tick pilot): use `D.retail_ok` as the older rules do.

## What is known about the public so far (2012-2017)

- The deepest opening gaps go on falling only in names with much retail trading (twenty deepest gaps, top 15% by retail share: 49.9 / 6.8 / 5.3; other names nothing). The share beat holders, turnover, fails and short share as a mark.
  Sold at 09:41 instead, if the public bought the first ten minutes: 22.1 / 3.3 at 17. **Why it happens is still open.**
- After a rating change, prices in names the public trades go on after the open, in fund names they come back: 35.6 a pair (t 3.4), same broker, direction and week. All of it in downgrades.
- Heavy retail buying held over night, runs of one-sided days and "noticed yesterday" (news, big move, volume) with a high retail share, sold the next day, have been traded in many forms (search the lists for retail, household, public).
- Signed order flow as such has added little in every round. So an idea must say what the *new columns* know that shares bought and sold didn't.

Also taken, beside the two lists: the 61 ideas of the second wave (`queue2.md`, `talks/w2_*/theses.md`).

## What we want

**8 to 10 ideas an area**, sober about the cost. Best are ideas where a new column measures something that no other data of ours can: who was waiting before the bell, what the wholesaler charges for the other side, whether big or small customers act, when the dark pools go quiet.
Entries at the bell, from 09:36 on, in the closing auction and at the next open are all welcome; at least a third should start or end inside the session. Conditions that sharpen a trade which already works (`results6_2012_2017.tsv` and the bullets above) count as ideas if the column gives a reason.
