# Round 4: every variant, 2012-2021

> **Outdated rows (2026-12-22):** all limit-on-close variants (FL12, TS88, FL43, PF4, PF25, CF38) were hedged a night late. The corrected
> figures are in `../intraday5/rerun_after_repair.md`.

Generated from the ledger. Gross in bp per dollar traded, hedged; cost modelled; `t` clustered by day; halves are
trade-weighted averages of the years; years: positive of those with trades. Sizes are ranks by dollar volume.
A `main` variant was written from its thesis before any result; others include controls and later additions.
Thesis ids: `ideas/*.md`. What to make of it: `summary.md`.


## F186 Dividend days against ordinary days

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CF1 | ordinary days, yield under 0.5% | 834,071 | 0.3 | 0.5 | 4.8 | -0.7 | 1.3 | 5/10 |  | 0.3 | 0.8 | 0.6 | -2.0 |
| CF1 | 10 sessions after the ex-date, yield over 1% | 8,914 | 3.7 | 1.5 | 4.8 | 1.9 | 5.8 | 6/10 |  | 3.7 | 5.6 | 1.3 | 2.2 |
| CF1 | ordinary days, yield over 1%, ranks 1-500 | 52,565 | -0.7 | -0.7 | 4.8 | -1.1 | -0.4 | 1/10 |  | -0.7 | -0.7 |  |  |
| CF1 | ordinary nights, yield over 1%, long close to open | 208,485 | 1.6 | 1.8 | 5.0 | 0.0 | 2.8 | 7/10 | 1.6 |  | 0.2 | 2.0 | 2.2 |
| CF1 | **main: ordinary days, yield over 1%, short open to close** | 206,751 | -0.2 | -0.2 | 4.8 | -0.6 | 0.2 | 4/10 |  | -0.2 | -0.7 | 1.0 | -0.7 |
| CF1 | ordinary days, yield 0.5-1% | 648,193 | -0.3 | -0.6 | 4.8 | -1.8 | 1.5 | 5/10 |  | -0.3 | -0.1 | 0.3 | -2.3 |
| PF41 | ex-date, yield over 1%, short open to close | 4,186 | 16.1 | 5.0 | 4.8 | 13.8 | 18.2 | 8/10 |  | 16.1 | 18.0 | 24.3 | 5.9 |
| PF41 | pay date, yield over 1%, short open to close | 4,176 | 16.0 | 4.6 | 4.8 | 8.5 | 23.7 | 9/10 |  | 16.0 | 21.1 | 6.8 | 17.9 |
| PF41 | ex-date, yield over 0.75% | 9,037 | 10.6 | 5.3 | 4.8 | 9.3 | 12.2 | 10/10 |  | 10.6 | 12.9 | 12.3 | 4.2 |
| PF41 | pay date, yield over 0.75% | 8,961 | 9.6 | 4.3 | 4.8 | 6.7 | 13.0 | 10/10 |  | 9.6 | 13.8 | 0.3 | 12.4 |

## F200 One reversal score, one trade a day

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FT26 | many big movers have news (control) | 17,677 | 3.2 | 5.5 | 5.5 | 3.6 | 2.6 | 9/10 | 4.2 | 2.2 | 3.3 | 2.6 |  |
| FT26 | few big movers have news | 19,695 | 4.8 | 6.7 | 5.4 | 4.3 | 5.5 | 10/10 | 5.9 | 3.7 | 4.6 | 5.7 |  |
| FT34 | worst fifth (control) | 18,266 | 2.7 | 4.3 | 5.4 | 4.1 | 0.4 | 8/10 | 4.1 | 1.4 | 2.9 | 1.7 |  |
| FT34 | best fifth of the last five sessions' books | 17,663 | 4.4 | 6.1 | 5.4 | 3.7 | 5.5 | 10/10 | 5.5 | 3.2 | 4.3 | 4.9 |  |
| LK65 | no hedge, all four agree, next open | 67,455 | 6.3 | 8.2 | 6.0 | 7.6 | 4.4 | 10/10 | 11.4 | 1.5 | 6.1 | 6.6 |  |
| LK65 | all four agree | 67,483 | 5.1 | 11.5 | 7.0 | 5.0 | 5.2 | 10/10 | 6.2 | 4.0 | 4.3 | 5.9 |  |
| LK65 | three of four gaps agree, 15 a side, ranks 1-1000 | 73,713 | 4.4 | 10.3 | 6.7 | 4.6 | 4.0 | 10/10 | 5.5 | 3.2 | 3.9 | 4.9 |  |
| PF17 | under 10 reports (control) | 52,255 | 3.8 | 10.0 | 5.5 | 3.6 | 4.2 | 10/10 | 4.0 | 3.7 | 3.8 | 3.7 |  |
| PF17 | 40 or more reports this morning, uninvolved names | 1,842 | 4.1 | 2.3 | 5.8 | 5.6 | 1.8 | 8/10 | 8.4 | -0.2 | 2.9 | 10.3 |  |
| PF23 | no hedge, beyond 2.5 deviations, next open | 17,690 | 5.5 | 3.8 | 4.6 | 7.8 | 1.8 | 8/10 | 11.3 | 0.2 | 5.2 | 7.0 |  |
| PF23 | no hedge, to the close | 91,436 | 3.5 | 10.3 | 4.5 | 3.7 | 3.1 | 10/10 | 3.5 | 3.5 | 3.6 | 2.9 |  |
| PF23 | 14:30 | 89,900 | 2.8 | 13.4 | 5.3 | 2.8 | 2.9 | 10/10 | 3.1 | 2.6 | 3.0 | 1.9 |  |
| PF23 | 14:00 | 90,410 | 3.3 | 13.0 | 5.4 | 3.3 | 3.3 | 10/10 | 3.6 | 3.0 | 3.5 | 2.4 |  |
| PF23 | part alone: slow | 87,474 | 1.4 | 4.8 | 5.5 | 2.0 | 0.5 | 8/10 | 1.6 | 1.2 | 1.4 | 1.2 |  |
| PF23 | part alone: vwap | 82,967 | 2.4 | 7.9 | 5.6 | 2.6 | 2.2 | 10/10 | 3.1 | 1.8 | 2.5 | 1.7 |  |
| PF23 | part alone: pca | 96,210 | 2.8 | 9.7 | 5.5 | 2.9 | 2.7 | 9/10 | 3.4 | 2.3 | 3.0 | 2.0 |  |
| PF23 | part alone: text | 75,106 | 2.8 | 9.9 | 5.3 | 3.1 | 2.3 | 9/10 | 3.5 | 2.1 | 2.9 | 1.9 |  |
| PF23 | part alone: corr | 96,114 | 3.2 | 12.0 | 5.4 | 3.5 | 2.7 | 10/10 | 3.7 | 2.8 | 3.2 | 3.2 |  |
| PF23 | **main: five parts, 13:00, cheap list, to the close** | 91,436 | 3.6 | 12.0 | 5.4 | 3.9 | 3.1 | 10/10 | 4.0 | 3.2 | 3.6 | 3.1 |  |
| PF23 | next close | 91,399 | 3.3 | 4.1 | 5.6 | 4.9 | 0.8 | 8/10 | 3.6 | 3.1 | 3.7 | 1.3 |  |
| PF23 | next open | 91,399 | 5.4 | 11.8 | 5.6 | 6.8 | 3.2 | 9/10 | 5.6 | 5.2 | 5.5 | 4.9 |  |
| PF23 | beyond 2.5 deviations | 17,697 | 4.8 | 6.9 | 6.2 | 5.6 | 3.4 | 9/10 | 5.8 | 3.8 | 5.1 | 2.9 |  |
| PF23 | no hedge, to the next open | 91,399 | 5.1 | 10.0 | 4.6 | 6.8 | 2.4 | 9/10 | 9.1 | 1.1 | 5.2 | 4.6 |  |
| PF23 | with news, faded (control) | 25,845 | 2.2 | 2.6 | 5.8 | 1.8 | 2.8 | 9/10 | 1.7 | 2.8 | 2.5 | 0.5 |  |
| PF23 | ranks 601-1000 | 73,070 | 5.4 | 10.9 | 8.5 | 6.0 | 4.6 | 10/10 | 6.6 | 4.3 |  | 5.4 |  |
| PF23 | ranks 1-600 under $20 (control) | 6,366 | 4.6 | 2.9 | 9.2 | 5.8 | 1.5 | 8/10 | 8.0 | 1.2 | 4.3 | 5.3 |  |
| PF25 | 1.5 units, against, next close | 19,764 | 5.0 | 1.5 | 4.5 | 2.7 | 8.5 | 7/10 | 3.7 | 6.4 | 6.5 | -2.2 |  |
| PF25 | 2.5 units, not stretched (control) | 37,509 | 8.5 | 1.7 | 2.5 | 7.8 | 9.5 | 7/10 | 6.4 | 11.6 | 8.7 | 7.4 |  |
| PF25 | 1.5 units, not stretched (control) | 119,807 | 4.8 | 2.1 | 2.5 | 4.7 | 5.0 | 7/10 | 6.6 | 2.5 | 4.9 | 4.4 |  |
| PF25 | 2.5 units, against the stretch | 7,011 | 11.0 | 1.7 | 2.5 | 9.5 | 13.3 | 8/10 | 6.6 | 16.9 | 12.1 | 5.9 |  |
| PF25 | 1.5 units, with the stretch, next open | 21,930 | 3.4 | 1.7 | 2.5 | 1.8 | 5.9 | 8/10 | 6.8 | -0.6 | 4.2 | -0.3 |  |
| PF25 | **main: 1.5 units, against the stretch, next open** | 19,764 | 7.7 | 2.4 | 2.5 | 6.9 | 8.9 | 8/10 | 6.7 | 8.8 | 8.4 | 4.2 |  |
| PF26 | ranks 1-500 | 2,229 | 15.1 | 2.1 | 6.7 | 10.8 | 20.7 | 7/10 | 22.3 | 7.2 | 15.1 |  |  |
| PF26 | in 30 minutes on under 3x volume, any peers | 8,610 | 13.6 | 2.8 | 7.6 | 3.6 | 24.0 | 8/10 | 20.5 | 6.4 | 11.8 | 15.6 |  |
| PF26 | falls bought only | 2,500 | 23.0 | 3.3 | 8.0 | 12.8 | 34.0 | 8/10 | 23.0 |  | 20.8 | 25.2 |  |
| PF26 | **main: 5 deviations in an hour, price over $20, peers flat, to the close** | 4,620 | 18.4 | 3.6 | 7.9 | 11.0 | 28.1 | 9/10 | 25.3 | 11.0 | 15.1 | 21.7 |  |
| PF26 | peers moved too (control) | 2,776 | 18.7 | 2.5 | 7.9 | 2.6 | 36.1 | 7/10 | 25.9 | 7.2 | 18.3 | 19.1 |  |
| PF26 | price under $20 (control) | 607 | -0.4 | -0.0 | 11.3 | -0.8 | 0.2 | 7/10 | 17.9 | -15.9 | 0.1 | -0.6 |  |
| PF28 | moves made on exchanges, sweeps and retail, faded | 123,938 | 3.4 | 8.1 | 6.8 | 3.6 | 3.1 | 10/10 | 3.9 | 2.8 | 3.4 | 3.4 |  |
| PF28 | moves made off exchange and in blocks, faded (control) | 124,229 | 0.8 | 1.8 | 6.8 | 1.3 | -0.1 | 8/10 | 1.8 | -0.2 | 0.9 | 0.6 |  |
| PF29 | buys only | 45,840 | 4.0 | 8.6 | 6.8 | 5.0 | 2.4 | 9/10 | 4.0 |  | 4.1 | 3.3 |  |
| PF31 | neither | 40,040 | 2.4 | 6.0 | 5.3 | 2.6 | 1.9 | 9/10 | 2.3 | 2.5 | 2.5 | 1.9 |  |
| PF31 | VIX and today's variance both high | 18,133 | 5.4 | 6.5 | 5.4 | 5.9 | 4.7 | 10/10 | 6.8 | 3.9 | 5.6 | 4.0 |  |
| PF31 | one of the two | 33,263 | 4.0 | 8.4 | 5.5 | 4.6 | 3.2 | 10/10 | 4.4 | 3.5 | 4.0 | 4.1 |  |
| PF32 | ten sessions and today on one side | 24,876 | 3.4 | 5.2 | 6.4 | 4.5 | 1.9 | 8/10 | 4.1 | 2.8 | 3.7 | 2.3 |  |
| PF32 | the two disagree (control) | 281 | 2.6 | 0.7 | 7.0 | 6.4 | -3.3 | 6/10 | 7.2 | -0.1 | 3.0 | -0.0 |  |
| PF33 | **main: heavy breakout of ten sessions, cheap list, to the close** | 31,663 | 8.3 | 8.7 | 7.2 | 8.4 | 8.2 | 10/10 | 12.4 | 4.8 | 8.5 | 7.6 |  |
| PF33 | inside the ten-session range (control) | 168,298 | -0.5 | -2.0 | 6.9 | -0.8 | -0.1 | 2/10 | 1.1 | -2.0 | -0.5 | -0.8 |  |
| PF33 | 60 minutes | 31,663 | 3.7 | 7.1 | 9.3 | 3.3 | 4.4 | 10/10 | 4.9 | 2.6 | 3.7 | 3.4 |  |
| PF33 | ranks 1-300 | 13,673 | 6.5 | 5.5 | 6.5 | 7.0 | 5.4 | 10/10 | 10.2 | 3.2 | 6.5 |  |  |
| PF33 | under $20 (control) | 10,286 | 7.7 | 3.3 | 11.4 | 6.7 | 10.1 | 9/10 | 13.8 | 2.5 | 2.8 | 9.8 |  |
| PF34 | mostly index funds, few hedge funds | 25,316 | 3.6 | 9.0 | 5.3 | 4.2 | 2.8 | 9/10 | 3.5 | 3.7 | 3.8 | 2.3 |  |
| PF34 | the opposite third (control) | 23,424 | 4.3 | 6.7 | 6.4 | 4.9 | 3.6 | 8/10 | 5.2 | 3.4 | 4.5 | 3.6 |  |
| PF35 | the style part followed, close to open | 92,934 | 2.6 | 4.4 | 3.2 | 0.8 | 5.6 | 9/10 | 2.9 | 2.4 | 2.7 | 2.4 |  |
| PF35 | both together, faded (control) | 96,202 | 2.6 | 7.6 | 5.6 | 3.1 | 1.8 | 9/10 | 3.0 | 2.1 | 2.6 | 2.3 |  |
| PF35 | the style part, faded | 95,826 | -1.5 | -3.4 | 6.3 | -0.8 | -2.5 | 2/10 | -2.2 | -0.8 | -1.6 | -0.9 |  |
| PF35 | the move without its style part, faded | 96,202 | 2.8 | 8.8 | 5.6 | 3.0 | 2.5 | 10/10 | 3.2 | 2.4 | 3.0 | 2.0 |  |
| PF46 | on volume under 1.5x (control) | 3,693 | -1.9 | -1.1 | 6.4 | -0.8 | -3.6 | 4/10 | -4.0 | 0.0 | -1.9 |  |  |
| PF46 | **main: overshot the sector's jump on 2x volume, to the close** | 1,636 | 4.9 | 1.7 | 6.6 | 2.1 | 9.3 | 5/10 | 7.5 | 2.0 | 4.9 |  |  |
| PF46 | falls only | 896 | 6.7 | 1.5 | 6.7 | 3.1 | 11.3 | 7/10 | 6.7 |  | 6.7 |  |  |
| PF5 | **main: industry baskets, to the close** | 218 | 1.4 | 0.2 | 7.2 | -11.3 | 19.7 | 3/10 | -1.9 | 4.6 | -13.4 | 18.0 |  |
| PF5 | under a quarter bought or sold (control) | 907,098 | 1.1 | 7.8 | 6.6 | 1.1 | 1.1 | 10/10 | 1.7 | 0.5 | 0.9 | 1.3 |  |
| PF6 | no hedge, the market moved, to the next open | 11,824 | 9.9 | 6.1 | 4.5 | 11.7 | 7.0 | 10/10 | 13.6 | 6.2 | 9.3 | 12.8 |  |
| PF6 | no hedge, the market moved, to the close | 11,824 | 6.7 | 6.1 | 4.4 | 6.5 | 6.9 | 10/10 | 8.7 | 4.6 | 6.4 | 8.0 |  |
| PF6 | the morning's fades lost: entered at 13:00 | 5,883 | 3.9 | 2.9 | 5.3 | 5.7 | 1.0 | 7/10 | 3.8 | 4.1 | 3.7 | 5.0 |  |
| PF6 | the market moved instead (control) | 11,824 | 7.5 | 8.2 | 5.3 | 7.6 | 7.3 | 10/10 | 9.1 | 5.9 | 7.5 | 7.6 |  |
| PF6 | the morning's fades lost: entered at 14:00 | 5,829 | 5.4 | 3.0 | 5.3 | 6.1 | 4.3 | 9/10 | 6.0 | 4.8 | 5.4 | 5.6 |  |
| PF6 | yesterday's book lost | 5,632 | 3.4 | 2.5 | 5.3 | 2.9 | 4.3 | 8/10 | 4.6 | 2.2 | 3.0 | 5.7 |  |
| PF7 | **main: 8 or more jumps at once, to the close** | 82,536 | 3.8 | 3.5 | 8.2 | 2.0 | 6.3 | 10/10 | 7.1 | 0.9 | 3.9 | 3.6 |  |
| PF7 | one or two at once (control) | 58,628 | 1.0 | 2.0 | 8.4 | 1.4 | 0.6 | 6/10 | 1.3 | 0.8 | 0.9 | 1.1 |  |
| PF7 | 15 or more | 28,498 | 7.0 | 2.5 | 8.3 | 1.1 | 13.5 | 8/10 | 11.8 | 2.0 | 7.8 | 6.2 |  |

## F201 The night book: one order at the close

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CF34 | groups count the same | 330,619 | 5.2 | 10.1 | 3.1 | 5.3 | 5.1 | 10/10 | 7.2 | 3.2 | 6.4 | 5.7 | 3.9 |
| FT25 | ranks 1001-2000 | 82,237 | 0.0 | 0.0 | 5.3 | -2.7 | 3.1 | 4/10 | 0.0 |  |  |  | 0.0 |
| FT25 | volatile hour, usual spread (control) | 48,829 | 1.1 | 1.3 | 5.3 | 0.3 | 2.1 | 7/10 | 1.1 |  | 0.7 | 1.4 | 1.1 |
| FT25 | **main: spread wider than usual, no news, bought** | 164,261 | 0.9 | 1.4 | 5.3 | -0.8 | 3.2 | 4/10 | 0.9 |  | 0.4 | 0.6 | 1.3 |
| FT37 | **main: laggards of the extreme industries at 15:40** | 299,144 | 1.6 | 3.8 | 3.6 | 2.0 | 1.1 | 9/10 | 1.3 | 1.8 | 1.9 | 1.8 | 1.2 |
| FT37 | leaders of the same industries (control) | 292,629 | 2.3 | 3.3 | 3.8 | 1.6 | 2.9 | 6/10 | 2.5 | 2.1 | 2.0 | 2.9 | 2.1 |
| LK54 | **main: text peers' nights, close to open** | 556,036 | 0.2 | 0.4 | 2.9 | 0.4 | -0.1 | 5/10 | 0.1 | 0.2 | 0.0 | 0.0 | 0.5 |
| LK54 | random peers (control) | 557,099 | 0.3 | 0.8 | 2.8 | 0.6 | -0.1 | 5/10 | -0.0 | 0.6 | -0.1 | 0.3 | 0.6 |
| LK54 | own nights agree | 320,479 | 0.7 | 1.0 | 3.1 | 1.1 | 0.1 | 5/10 | 0.4 | 0.9 | 0.3 | 0.2 | 1.6 |
| LK54 | reversed by day | 558,664 | 0.5 | 0.6 | 2.5 | 0.3 | 0.8 | 6/10 | -1.7 | 2.8 | 0.8 | -0.3 | 1.2 |
| NE59 | only lists and round-ups (control) | 25,540 | 3.3 | 1.3 | 3.7 | 3.4 | 3.2 | 8/10 | 4.8 | 0.6 | 3.2 | 9.0 | -1.5 |
| NE59 | ranks 1001-2000 | 28,451 | 8.0 | 7.7 | 3.8 | 7.4 | 8.6 | 10/10 | 7.1 | 9.7 |  |  | 8.0 |
| NE59 | two events or more | 42,851 | 7.0 | 8.5 | 3.6 | 5.3 | 9.4 | 9/10 | 5.1 | 10.3 | 3.9 | 6.3 | 9.9 |
| NE59 | **main: residual over 1.5 with an event of its own** | 67,865 | 5.2 | 6.9 | 3.4 | 3.6 | 7.7 | 9/10 | 4.3 | 6.9 | 4.2 | 2.5 | 8.0 |
| NE59 | first event after 13:00 | 2,277 | 10.1 | 2.0 | 4.5 | 7.2 | 14.7 | 8/10 | 11.0 | 8.5 | 5.3 | 16.1 | 14.4 |
| PF12 | **main: three days of one-sided flow, open to close** | 137,340 | 2.2 | 3.7 | 2.7 | 3.3 | 0.8 | 9/10 | 2.8 | 1.8 | 2.3 | 2.1 | 11.7 |
| PF12 | three days of retail flow (control) | 111,955 | -3.9 | -4.9 | 2.8 | -3.9 | -3.8 | 1/10 | -6.5 | -1.2 | -4.3 | -3.2 | -10.0 |
| PF12 | five days | 30,805 | 1.3 | 1.2 | 3.0 | 4.3 | -2.6 | 6/10 | 4.3 | -1.4 | 2.2 | 0.3 | -5.8 |
| PF16 | ETF bought too (control) | 2,377 | 2.1 | 0.4 | 8.4 | 2.3 | 2.7 | 7/10 | 2.1 |  | 4.2 | 0.2 |  |
| PF16 | **main: ETF sold, member bought, 14:00 to the next close** | 1,114 | 9.1 | 1.1 | 8.1 | -5.1 | 27.3 | 5/10 | 9.1 |  | 14.5 | 3.6 |  |
| PF36 | part alone: style | 221,389 | 4.2 | 6.0 | 3.3 | 2.0 | 7.5 | 10/10 | 5.7 | 2.7 | 4.3 | 4.2 |  |
| PF36 | part alone: vol | 338,287 | 1.5 | 2.2 | 3.3 | 1.8 | 1.1 | 5/10 | 2.7 | 0.5 | 1.4 | 1.5 | 1.6 |
| PF36 | **main: seven parts, 5% tails, close to open** | 332,900 | 5.4 | 9.1 | 3.2 | 5.3 | 5.5 | 10/10 | 7.3 | 3.4 | 5.9 | 5.3 | 4.6 |
| PF36 | part alone: news | 51,827 | 5.4 | 5.3 | 3.2 | 4.5 | 6.6 | 10/10 | 5.4 | 5.5 | 6.0 | 4.4 | 5.8 |
| PF36 | part alone: habit | 331,449 | 2.2 | 4.3 | 3.0 | 3.1 | 1.2 | 9/10 | 3.3 | 1.1 | 2.8 | 1.4 | 2.5 |
| PF36 | part alone: lag | 310,387 | 0.7 | 1.9 | 2.8 | 0.8 | 0.4 | 6/10 | 0.7 | 0.7 | 0.8 | 0.4 | 0.8 |
| PF36 | part alone: retail | 327,159 | 3.6 | 9.9 | 2.8 | 3.9 | 3.2 | 10/10 | 5.1 | 1.9 | 5.0 | 3.8 | 2.6 |
| PF36 | shuffled within sectors (control) | 336,389 | -0.4 | -1.7 | 2.7 | -0.1 | -0.8 | 4/10 | -0.4 | -0.4 | -0.1 | -0.4 | -0.7 |
| PF36 | 2% tails | 129,426 | 7.5 | 8.4 | 3.3 | 6.7 | 8.6 | 10/10 | 11.0 | 3.9 | 8.3 | 7.9 | 5.5 |
| PF36 | to the next close | 332,900 | -0.3 | -0.3 | 3.2 | -0.7 | 0.3 | 3/10 | -2.3 | 1.6 | -0.3 | -0.5 | -0.2 |
| PF36 | ranks 1-500 | 114,153 | 6.0 | 7.1 | 3.2 | 4.7 | 8.0 | 9/10 | 8.2 | 3.8 | 6.0 |  |  |
| PF36 | with the no-news follow of F203 | 334,373 | 5.3 | 9.0 | 3.2 | 5.1 | 5.5 | 10/10 | 7.3 | 3.3 | 6.0 | 5.3 | 4.2 |
| PF36 | without the news part | 335,710 | 5.0 | 9.0 | 3.1 | 5.3 | 4.7 | 10/10 | 7.1 | 3.0 | 5.5 | 5.0 | 4.3 |
| PF40 | **main: crowded by three measures and down, sold** | 78,024 | 3.4 | 3.7 | 5.9 | 3.5 | 3.1 | 8/10 |  | 3.4 | 4.8 | 3.7 | 2.6 |
| PF40 | down, not crowded (control) | 383,547 | 1.0 | 1.7 | 5.2 | 0.5 | 1.7 | 7/10 |  | 1.0 | 0.8 | 0.9 | 1.3 |
| PF40 | ranks 1-500 | 12,882 | 4.8 | 3.0 | 5.8 | 1.7 | 10.9 | 9/10 |  | 4.8 | 4.8 |  |  |
| PF49 | all signed flow (control) | 190,194 | -0.3 | -0.8 | 2.8 | -0.7 | -0.1 | 6/10 | 1.1 | -1.8 | -0.9 | 0.1 | -0.4 |
| PF49 | retail over 10% of volume | 22,510 | 6.8 | 4.3 | 3.3 | 4.6 | 9.1 | 10/10 | 11.6 | 0.7 | 3.4 | 11.9 | 5.7 |
| PF49 | **main: 2% most and least bought by retail** | 184,112 | 4.2 | 7.6 | 2.9 | 4.1 | 4.4 | 10/10 | 6.7 | 1.4 | 5.3 | 6.6 | 3.2 |

## F202 The day book: one order at the open

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FT21 | close to open | 470,058 | 0.2 | 0.8 | 2.8 | 0.9 | -0.8 | 5/10 | -0.1 | 0.4 | 0.7 | 0.6 | -0.5 |
| FT21 | ranks 501-2000 | 350,415 | 4.6 | 5.4 | 3.3 | 6.1 | 3.1 | 8/10 | 4.8 | 4.4 |  | 5.0 | 4.0 |
| FT21 | **main: shorting beyond retail buying, open to the next close** | 471,618 | 3.4 | 5.5 | 3.2 | 5.2 | 1.3 | 8/10 | 4.1 | 2.8 | 2.3 | 4.9 | 3.9 |
| FT21 | without news | 418,221 | 3.3 | 5.6 | 3.2 | 4.7 | 1.6 | 9/10 | 4.3 | 2.2 | 2.1 | 5.1 | 3.3 |
| FT21 | the raw short share (control) | 478,996 | 3.0 | 3.7 | 3.3 | 4.3 | 1.6 | 9/10 | 6.7 | -0.7 | 3.2 | 3.4 | 2.6 |
| FT39 | 2a, cluster alone: company | 98,694 | 2.8 | 2.8 | 3.6 | 2.1 | 3.6 | 7/10 | 1.6 | 4.6 | 3.1 | 0.7 | 5.3 |
| FT39 | links alone, own gap already there (control) | 22,537 | 2.8 | 0.5 | 4.5 | -0.2 | 6.1 | 6/10 | -0.1 | 6.3 | -3.0 | 11.6 | 13.4 |
| FT39 | 2a shuffled within sectors (control) | 348,504 | 0.1 | 0.2 | 3.0 | 0.3 | -0.2 | 4/10 | -1.2 | 1.3 | -0.4 | 0.6 | 0.8 |
| FT39 | version 2a: eleven clusters, equal weights | 341,811 | 3.7 | 5.0 | 3.0 | 3.7 | 3.7 | 10/10 | 2.4 | 5.2 | 3.3 | 2.7 | 6.8 |
| FT39 | 2a, events only | 123,431 | 5.9 | 5.4 | 3.3 | 6.3 | 5.4 | 9/10 | 4.7 | 7.2 | 4.2 | 2.8 | 17.2 |
| FT39 | 2a, 2% tails | 133,148 | 5.4 | 5.0 | 3.3 | 6.4 | 4.0 | 9/10 | 4.0 | 6.9 | 6.1 | 1.6 | 10.0 |
| FT39 | 2a, cluster alone: results | 26,057 | 7.5 | 2.5 | 3.6 | 7.7 | 7.3 | 8/10 | -0.2 | 16.3 | 3.9 | 7.3 | 16.4 |
| FT39 | links alone, random peers of the sector (control) | 104,477 | -2.1 | -1.6 | 4.1 | -0.6 | -3.9 | 3/10 | -2.0 | -2.3 | -0.7 | -3.1 | -5.9 |
| FT39 | 2a, cluster alone: links | 106,621 | 8.4 | 5.9 | 4.1 | 7.2 | 9.8 | 10/10 | 6.7 | 10.8 | 4.9 | 10.2 | 14.7 |
| FT39 | links alone, no news of its own | 91,582 | 9.3 | 6.6 | 4.1 | 7.9 | 11.0 | 10/10 | 7.2 | 12.3 | 5.2 | 11.2 | 16.4 |
| FT39 | links alone, entered at 09:35 | 101,965 | 3.9 | 3.3 | 13.5 | 4.3 | 3.3 | 9/10 | 3.2 | 4.9 | 1.4 | 3.8 | 9.6 |
| PF37 | out at 12:00 | 337,993 | 3.6 | 3.1 | 8.2 | 4.0 | 3.1 | 9/10 | 1.3 | 6.4 | 3.7 | 4.0 | 2.7 |
| PF37 | ranks 1-500 | 115,371 | 3.5 | 2.5 | 3.2 | 3.7 | 3.2 | 7/10 | 2.0 | 5.0 | 3.5 |  |  |
| PF37 | without gaps | 332,935 | 2.3 | 1.5 | 3.0 | 3.4 | 1.0 | 8/10 | 0.2 | 4.7 | 2.5 | 2.6 | 0.9 |
| PF37 | habit and risk held close to open (control) | 329,473 | -0.9 | -1.4 | 3.5 | -1.0 | -0.9 | 5/10 | -0.1 | -1.8 | -0.9 | -0.1 | -1.8 |
| PF37 | shuffled within sectors (control) | 342,356 | 0.1 | 0.3 | 3.0 | 0.1 | 0.1 | 5/10 | -1.4 | 1.7 | 0.5 | 0.3 | -1.4 |
| PF37 | part alone: gap | 30,534 | 2.9 | 1.2 | 4.0 | 1.4 | 4.9 | 6/10 | 1.5 | 4.3 | 9.3 | 1.2 | -7.9 |
| PF37 | part alone: risk | 333,247 | 2.8 | 1.7 | 3.1 | 4.1 | 1.0 | 8/10 | 0.9 | 5.2 | 2.8 | 3.0 | 2.8 |
| PF37 | part alone: habit | 333,619 | -0.5 | -0.4 | 2.9 | 0.1 | -1.0 | 4/10 | -3.4 | 2.7 | -0.0 | -0.3 | -1.6 |
| PF37 | **main: four parts, 5% tails, open to close** | 337,993 | 2.5 | 1.8 | 3.1 | 3.2 | 1.7 | 7/10 | 0.9 | 4.5 | 3.5 | 2.7 | -0.5 |

## F203 Large moves without news go on overnight

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LK53 | the same, all, next close | 194 | -17.1 | -0.5 | 5.2 | 11.0 | -69.8 | 3/10 | -19.7 | -9.3 |  |  | -17.1 |
| LK53 | ranks 1001-2000, 4 deviations on 5x, peers flat, next close | 84 | 5.8 | 0.1 | 5.2 | -41.3 | 59.7 | 3/10 | 13.4 | -19.5 |  |  | 5.8 |
| LK68 | 1-1.5 units, any volume, next close (control) | 332,915 | -1.0 | -1.4 | 3.3 | -1.3 | -0.6 | 3/10 | -2.1 | 0.1 | -0.8 | -1.1 |  |
| LK68 | low off-exchange share, next close (control) | 11,421 | -3.4 | -0.9 | 4.1 | -0.8 | -6.8 | 4/10 | -8.0 | 2.2 | -2.1 | -4.7 |  |
| LK68 | 2.5 units, any volume, next close | 101,734 | 4.4 | 2.3 | 3.7 | 3.7 | 5.3 | 9/10 | 1.8 | 7.0 | 3.2 | 5.4 |  |
| LK68 | high off-exchange share, next open | 19,243 | 3.6 | 3.3 | 3.9 | 2.5 | 5.3 | 7/10 | 4.1 | 3.1 | 4.1 | 3.2 |  |
| LK68 | high off-exchange share, next close | 19,243 | 8.1 | 3.3 | 3.9 | 6.4 | 10.7 | 10/10 | 7.2 | 9.0 | 6.7 | 9.4 |  |
| LK68 | text peers flat, next close | 31,754 | 1.9 | 1.2 | 3.5 | -1.4 | 7.3 | 5/10 | -1.1 | 5.5 | 1.9 | 1.9 |  |
| LK68 | text peers moved too, next close | 45,449 | 6.8 | 2.3 | 4.2 | 7.0 | 6.5 | 10/10 | 5.5 | 7.9 | 4.5 | 9.2 |  |
| NE67 | with news, next close (control) | 28,761 | -4.6 | -1.7 | 3.6 | -4.1 | -5.2 | 3/10 | -9.8 | 2.8 | -3.6 | -5.9 |  |
| NE67 | next open | 23,360 | 2.9 | 2.0 | 3.8 | 2.0 | 4.4 | 9/10 | 1.6 | 4.3 | 3.2 | 2.6 |  |
| NE67 | next 10:00 | 23,360 | 7.6 | 3.1 | 7.9 | 7.8 | 7.3 | 9/10 | 5.3 | 10.0 | 8.5 | 6.8 |  |
| NE67 | volume under 1x, next close (control) | 8,285 | 8.2 | 1.8 | 4.4 | -1.6 | 18.1 | 5/10 | 6.4 | 9.7 | 8.3 | 8.0 |  |
| NE67 | over half of it after 14:00, next close | 852 | -0.1 | -0.0 | 4.9 | 18.2 | -35.4 | 4/10 | -1.5 | 1.3 | -0.2 | -0.0 |  |
| NE67 | ranks 1001-2000, next close | 21,375 | -0.6 | -0.1 | 4.2 | -3.6 | 2.4 | 5/10 | 0.4 | -2.1 |  |  | -0.6 |
| NE67 | **main: 3 units, volume over 1.5x, no news, next close** | 23,360 | 4.5 | 1.4 | 3.8 | 7.0 | 0.2 | 6/10 | 2.9 | 6.1 | 4.1 | 4.8 |  |
| PF24 | faded at 13:00 and still out at 15:40, next close | 24,856 | 7.6 | 2.6 | 3.9 | 6.9 | 8.7 | 10/10 | 5.5 | 9.7 | 5.9 | 9.2 |  |
| PF24 | came back by 15:40, next close (control) | 106 | -25.3 | -0.9 | 4.9 | 21.9 | -89.5 | 5/10 | -116.4 | 40.8 | 5.2 | -45.3 |  |

## F204 Big fallers that did not open there

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CF25 | other sells 4x then calm (control) | 21,287 | 17.7 | 1.3 | 16.3 | 6.8 | 22.6 | 8/10 | 17.7 |  | 27.5 | 17.2 | 13.7 |
| CF25 | **main: retail sells 4x then calm** | 15,245 | 8.3 | 1.0 | 16.9 | -1.8 | 14.7 | 5/10 | 8.3 |  | 8.6 | 9.0 | 7.2 |
| FT32 | sector ETF down under 3% | 5,690 | 43.0 | 4.3 | 13.7 | 37.9 | 46.7 | 10/10 | 43.0 |  | 51.9 | 37.7 |  |
| FT32 | sector ETF down over 3% | 1,124 | 52.4 | 2.2 | 11.6 | 53.3 | 52.1 | 9/10 | 52.4 |  | 56.1 | 49.3 |  |
| LK36 | **main: peers of a report's target, next session's close, 5 sessions** | 43 | -142.5 | -0.9 | 5.8 | -324.2 | 186.1 | 5/10 | -142.5 |  | -45.7 | 172.1 | -387.6 |
| LK36 | peers that did not fall (control) | 397 | 5.5 | 0.1 | 5.8 | -15.1 | 24.7 | 6/10 | 5.5 |  | 78.0 | 3.2 | -27.8 |
| LK36 | from the same close | 43 | -211.8 | -1.5 | 5.8 | -370.2 | 60.3 | 3/10 | -211.8 |  | -127.6 | 59.2 | -422.8 |
| NE68 | the same without news (control) | 2,248 | 32.3 | 0.6 | 5.1 | -61.5 | 58.5 | 4/10 |  | 32.3 | 42.3 | 31.7 | 17.9 |
| NE68 | mirror: 8% up, bought in the auction | 7,050 | 0.8 | 0.1 | 5.3 | 21.7 | -17.9 | 6/10 | 0.8 |  | -23.0 | 12.3 | 8.7 |
| NE68 | 15% down, sold in the auction | 1,710 | 103.7 | 4.4 | 5.2 | 103.5 | 103.2 | 8/10 |  | 103.7 | 42.8 | 109.5 | 125.7 |
| NE68 | 4-8% down, sold in the auction | 9,669 | 21.5 | 3.3 | 5.1 | 26.2 | 17.0 | 7/10 |  | 21.5 | 16.1 | 24.0 | 27.6 |
| NE68 | other news, 8% down, sold in the auction | 2,128 | 84.2 | 4.5 | 5.3 | 67.5 | 98.8 | 9/10 |  | 84.2 | 64.6 | 80.5 | 108.5 |
| NE68 | results, 8% down, sold in the auction | 3,572 | 63.1 | 4.6 | 5.1 | 71.6 | 51.8 | 9/10 |  | 63.1 | 79.9 | 38.9 | 70.9 |
| NE68 | 8% down, sold at 09:35 | 225 | 78.0 | 2.9 | 17.8 | 108.3 | 36.0 | 7/10 |  | 78.0 | 47.2 | 55.7 | 138.3 |
| NE68 | 8% down, sold at the open to 10:30 | 5,700 | 37.7 | 4.4 | 14.1 | 37.7 | 37.4 | 10/10 |  | 37.7 | 34.5 | 32.9 | 43.7 |
| NE68 | news and 8% down before the open, sold in the auction | 5,701 | 70.9 | 6.3 | 5.2 | 70.0 | 71.2 | 10/10 |  | 70.9 | 72.7 | 53.9 | 82.5 |
| NE68 | 8% down, sold at the open to the next close | 5,700 | 84.8 | 5.7 | 5.5 | 89.6 | 79.9 | 10/10 |  | 84.8 | 83.6 | 81.8 | 88.0 |
| PF45 | next open | 6,814 | 26.0 | 2.0 | 13.6 | 35.4 | 20.5 | 9/10 | 26.0 |  | 28.3 | 24.6 |  |
| PF45 | opened 8-10% down, bought 09:35 (control) | 1,432 | -4.6 | -0.2 | 15.6 | -34.2 | 16.4 | 4/10 | -4.6 |  | 23.3 | -34.3 |  |
| PF45 | **main: down 8% in the session, no news, to the close** | 6,814 | 44.6 | 4.3 | 13.4 | 39.1 | 47.9 | 10/10 | 44.6 |  | 52.7 | 39.4 |  |
| PF45 | with news (control) | 4,408 | 31.7 | 4.5 | 12.1 | 19.2 | 40.8 | 9/10 | 31.7 |  | 31.8 | 31.6 |  |
| PF45 | ranks 1-500 | 2,497 | 52.7 | 4.2 | 10.9 | 40.2 | 59.1 | 9/10 | 52.7 |  | 52.7 |  |  |
| PF45 | first 10 of a session | 4,411 | 28.2 | 3.8 | 14.1 | 30.0 | 27.0 | 9/10 | 28.2 |  | 28.9 | 27.7 |  |
| PF45 | mirror: up 8%, no news, sold | 6,330 | 11.4 | 1.9 | 14.0 | 19.8 | 7.3 | 8/10 |  | 11.4 | 12.1 | 11.0 |  |
| PF45 | ranks 1001-2000 | 8,370 | 36.6 | 4.4 | 21.9 | 23.7 | 47.6 | 8/10 | 36.6 |  |  |  | 36.6 |
| PF45 | down 6% | 19,174 | 19.6 | 4.3 | 12.7 | 20.0 | 19.6 | 10/10 | 19.6 |  | 22.1 | 17.9 |  |

## F205 Retail frenzies held overnight

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FT28 | gap down, bought | 807 | 12.9 | 1.2 | 4.8 | -2.0 | 30.2 | 6/10 | 12.9 |  | 10.1 | 17.5 |  |
| FT28 | no move the day before | 523 | -6.1 | -0.5 | 4.8 | 2.2 | -18.5 | 5/10 |  | -6.1 | -9.1 | -1.8 |  |
| FT28 | views under 1.5x, same gap (control) | 108,032 | -0.1 | -0.0 | 4.8 | -1.2 | 1.1 | 4/10 |  | -0.1 | 1.1 | -2.5 |  |
| FT28 | **main: views over 3x, gap up, sold open to close** | 877 | 11.1 | 1.2 | 4.8 | 8.9 | 13.3 | 6/10 |  | 11.1 | 6.6 | 17.3 |  |
| PF14 | **main: retail rate under 30% of its peak, to the close** | 9,102 | -0.4 | -0.1 | 10.7 | 0.5 | -1.6 | 4/10 |  | -0.4 | -0.3 | 3.4 | -6.7 |
| PF14 | all trades instead of retail (control) | 16,023 | -9.2 | -3.8 | 13.3 | -9.3 | -9.2 | 0/10 |  | -9.2 | -9.0 | -0.9 | -13.8 |
| PF14 | 60 minutes | 9,102 | -0.2 | -0.1 | 16.1 | -0.3 | -0.1 | 5/10 |  | -0.2 | 0.2 | 0.5 | -2.0 |
| PF14 | no news | 2,281 | 2.9 | 0.6 | 11.0 | 2.5 | 3.7 | 5/10 |  | 2.9 | 6.4 | 4.2 | -2.2 |
| PF14 | mirror after a fall, bought | 9,391 | -4.2 | -1.2 | 10.3 | -7.3 | 1.4 | 3/10 | -4.2 |  | 2.5 | -4.0 | -15.8 |
| PF39 | all members, plain night (control) | 4,882,092 | -0.1 | -0.2 | 5.3 | -0.8 | 0.8 | 3/10 | -0.1 |  | -0.1 | -0.2 | -0.1 |
| PF39 | **main: retail buying over 5x, up 2 deviations, close to open** | 12,853 | 19.8 | 3.9 | 5.4 | 10.6 | 33.0 | 9/10 | 19.8 |  | 32.2 | 14.4 | 18.2 |
| PF39 | retail under 2x, same rise (control) | 21,659 | 1.4 | 0.9 | 5.2 | 0.0 | 2.9 | 5/10 | 1.4 |  | 1.9 | -0.1 | 2.1 |
| PF39 | retail 1-3x on total volume over 3x (control) | 871 | -4.8 | -0.7 | 5.3 | -1.8 | -8.9 | 3/10 | -4.8 |  | -6.7 | -20.8 | 1.7 |
| PF39 | at a beta of 1 | 12,853 | 20.8 | 4.1 | 5.0 | 11.3 | 34.6 | 9/10 | 20.8 |  | 33.4 | 15.3 | 19.4 |
| PF39 | over 3x | 23,097 | 15.5 | 4.6 | 5.4 | 10.4 | 22.4 | 7/10 | 15.5 |  | 22.3 | 11.8 | 14.8 |
| PF39 | over 10x | 5,093 | 25.7 | 2.9 | 5.4 | 11.3 | 45.8 | 8/10 | 25.7 |  | 56.8 | 30.3 | 15.6 |
| PF39 | no news | 3,843 | 24.9 | 5.8 | 5.3 | 21.1 | 30.2 | 10/10 | 24.9 |  | 12.8 | 31.5 | 24.3 |
| PF39 | ranks 1-500 | 2,100 | 32.2 | 2.3 | 5.3 | 5.7 | 71.6 | 9/10 | 32.2 |  | 32.2 |  |  |
| PF39 | out at 09:35 | 12,853 | 12.2 | 2.2 | 21.5 | 5.5 | 22.1 | 8/10 | 12.2 |  | 28.1 | 8.1 | 9.1 |
| PF39 | next close | 12,853 | 6.9 | 1.2 | 5.4 | 6.4 | 7.3 | 7/10 | 6.9 |  | 10.7 | -3.1 | 10.3 |
| PF39 | mirror: retail selling over 5x into a fall, sold | 5,550 | 10.9 | 5.4 | 5.2 | 11.8 | 9.9 | 9/10 |  | 10.9 | 12.8 | 17.1 | 6.7 |
| PF8 | **main: retail bought before the open, 09:35 to the close** | 7,955 | 3.4 | 0.9 | 12.1 | 9.8 | 0.7 | 9/10 |  | 3.4 | 7.3 | -2.5 |  |
| PF8 | retail sold a gap down, bought | 6,568 | -10.8 | -2.4 | 12.1 | 0.7 | -16.1 | 4/10 | -10.8 |  | -7.9 | -15.5 |  |
| PF8 | no news | 3,075 | 4.6 | 1.1 | 12.3 | 14.8 | 0.4 | 8/10 |  | 4.6 | 7.9 | 0.6 |  |
| PF8 | out at 10:30 | 7,955 | 5.7 | 2.3 | 16.0 | 9.4 | 4.2 | 10/10 |  | 5.7 | 8.3 | 1.9 |  |
| PF8 | as much volume, retail balanced (control) | 1,027 | -5.2 | -0.4 | 12.3 | 23.9 | -12.7 | 4/10 |  | -5.2 | -17.1 | 19.2 |  |
| PF9 | bottom fifth of retail share, faded too (control) | 4,989 | -22.5 | -4.1 | 10.8 | -27.6 | -14.7 | 1/10 | -24.0 | -21.2 | -17.2 | -35.3 | -19.6 |
| PF9 | followed: bottom fifth, open to close | 12,433 | 9.9 | 2.3 | 4.1 | 7.5 | 12.5 | 7/10 | 1.4 | 19.9 | 5.0 | 17.2 | 12.5 |
| PF9 | followed: bottom fifth of retail share, open to 10:30 | 12,433 | 8.5 | 2.6 | 10.1 | 8.8 | 8.2 | 8/10 | 2.9 | 15.1 | 6.0 | 13.5 | 8.4 |
| PF9 | **main, no news** | 162 | -1.1 | -0.1 | 9.5 | 8.0 | -4.3 | 5/10 | -27.7 | 20.0 | 0.9 | 49.4 | -83.6 |
| PF9 | **main, any opening price** | 1,912 | -8.1 | -0.7 | 9.5 | 1.8 | -11.7 | 6/10 | -26.2 | 4.0 | -10.7 | 10.5 | -25.8 |
| PF9 | **main, to the close** | 437 | -20.3 | -0.6 | 4.5 | -7.2 | -25.4 | 6/10 | 33.3 | -55.0 | -6.2 | 36.6 | -120.8 |
| PF9 | followed: middle of retail share, open to 10:30 | 20,462 | -0.2 | -0.1 | 9.0 | 1.6 | -1.0 | 6/10 | -10.9 | 13.9 | 0.8 | 3.0 | -9.5 |
| PF9 | middle of retail share, faded too (control) | 7,218 | -6.6 | -1.3 | 9.7 | -10.5 | -4.4 | 3/10 | -19.6 | 4.2 | -2.8 | -9.9 | -14.0 |
| PF9 | followed: bottom fifth, no news | 3,181 | 6.4 | 1.6 | 9.5 | 12.3 | 4.3 | 8/10 | 2.1 | 11.9 | 6.6 | 7.5 | 3.7 |
| PF9 | **main: evening move on retail prints, faded at the open to 10:30** | 437 | 12.0 | 0.6 | 10.5 | 14.7 | 11.1 | 6/10 | 26.5 | 2.6 | 16.5 | 21.2 | -10.4 |
| PF9 | followed: bottom fifth, news | 9,252 | 9.1 | 2.2 | 10.4 | 8.3 | 10.4 | 8/10 | 3.1 | 16.1 | 5.7 | 15.2 | 9.3 |

## F206 The dividend as a mechanical event

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CF15 | under $1.5bn, open to close | 410,677 | 1.5 | 0.8 | 2.4 | 3.0 | -0.1 | 8/10 | 0.5 | 2.3 | 0.7 | 2.1 | 2.9 |
| CF15 | pay date, open to close | 615,173 | 1.2 | 0.7 | 2.4 | 3.2 | -0.6 | 7/10 | 1.2 | 1.1 | 0.6 | 1.2 | 2.6 |
| CF15 | **main: pay date, close to the next close** | 609,347 | -0.7 | -0.5 | 2.6 | 0.3 | -1.5 | 6/10 | 7.5 | -8.9 | -3.7 | -2.4 | 2.7 |
| CF15 | over $1.5bn paid, open to close | 204,496 | 0.5 | 0.2 | 2.4 | 3.4 | -1.6 | 6/10 | 2.6 | -1.2 | 0.5 | -0.6 | 2.1 |
| CF15 | ex-date: open to close (control) | 609,721 | 1.4 | 0.9 | 2.4 | 2.1 | 0.6 | 6/10 | 4.1 | -0.7 | 0.8 | 0.3 | 4.5 |
| CF15 | ex-date, nobody has the cash: close to close (control) | 604,001 | -1.0 | -0.8 | 2.6 | 0.3 | -2.1 | 7/10 | 7.3 | -9.3 | -3.5 | -3.9 | 2.7 |
| CF15 | funds and index houses only, open to close | 424,478 | 2.6 | 1.2 | 2.4 | 4.6 | 0.7 | 7/10 | 2.2 | 2.8 | 2.1 | 3.1 | 3.0 |
| CF15 | funds and index houses only, close to close | 420,499 | -0.8 | -0.5 | 2.6 | 0.2 | -1.7 | 5/10 | 7.0 | -8.8 | -4.3 | -2.6 | 2.3 |
| CF15 | over $1.5bn paid, close to close | 202,293 | -2.3 | -1.0 | 2.6 | -3.1 | -1.8 | 3/10 | 7.3 | -12.3 | -2.0 | -5.9 | -0.4 |
| CF2 | **main: every mechanical cut over 3%, short open to close** | 789 | 43.9 | 4.0 | 4.8 | 49.2 | 30.8 | 8/10 |  | 43.9 | 18.0 | 64.4 | 53.5 |
| CF2 | seen above the adjusted close | 408 | 61.7 | 4.3 | 4.8 | 46.4 | 81.0 | 8/10 |  | 61.7 | 33.6 | 93.3 | 72.6 |
| CF2 | weighted by the cut | 789 | 34.9 | 2.2 | 4.8 | 34.4 | 36.2 | 7/10 |  | 34.9 | 6.2 | 49.1 | 85.8 |
| CF2 | spin-offs and stock dividends alone | 179 | 38.6 | 1.6 | 4.8 | 47.8 | 16.8 | 8/10 |  | 38.6 | -24.1 | 37.0 | 146.0 |
| CF2 | from that close, 2 sessions | 692 | 4.9 | 0.4 | 5.4 | -18.7 | 47.0 | 5/10 |  | 4.9 | -2.1 | -21.2 | 25.7 |
| CF2 | the same names 5 sessions later (control) | 777 | 1.5 | 0.2 | 4.8 | 4.6 | -3.3 | 6/10 |  | 1.5 | -0.8 | 11.9 | -6.1 |
| CF2 | 5 sessions later, seen above (control) | 114 | -31.9 | -1.0 | 4.8 | 10.5 | -96.0 | 4/10 |  | -31.9 | -11.6 | -81.4 | -49.1 |
| CF3 | **main: ETFs, ex-day short, open to close** | 1,248 | 5.3 | 1.3 | 3.8 | 5.6 | 4.9 | 4/10 |  | 5.3 |  |  |  |
| CF3 | **main: ETFs, last close with the dividend to the open** | 1,254 | -1.5 | -0.7 | 3.9 | 2.2 | -5.8 | 6/10 | -1.5 |  |  |  |  |
| CF3 | a week earlier, day (control) | 1,264 | 0.9 | 0.2 | 3.7 | -0.7 | 2.7 | 5/10 |  | 0.9 |  |  |  |
| CF3 | equity funds, day | 938 | 8.4 | 1.6 | 4.2 | 7.6 | 9.1 | 5/10 |  | 8.4 |  |  |  |
| CF3 | equity funds, night | 950 | -0.4 | -0.1 | 4.4 | 4.9 | -6.4 | 6/10 | -0.4 |  |  |  |  |
| CF3 | a week earlier, night (control) | 1,263 | -0.3 | -0.1 | 3.9 | -0.1 | -0.5 | 6/10 | -0.3 |  |  |  |  |
| CF3 | TLT, LQD, HYG, day | 310 | -3.3 | -1.1 | 2.4 | -0.0 | -7.2 | 3/10 |  | -3.3 |  |  |  |
| CF3 | TLT, LQD, HYG, night | 304 | -4.8 | -1.9 | 2.4 | -5.6 | -3.8 | 2/10 | -4.8 |  |  |  |  |
| CF33 | night before, weighted by yield | 34,870 | 9.1 | 7.3 | 4.7 | 11.1 | 6.8 | 9/10 | 9.1 |  | 6.7 | 11.9 | 9.3 |
| CF33 | ex-day short, seen above fair at 09:25, over 1% | 1,446 | 20.2 | 4.1 | 4.8 | 14.4 | 25.4 | 9/10 |  | 20.2 | 14.6 | 39.6 | 9.5 |
| CF33 | ordinary day, seen above fair, over 1% (control) | 34,212 | -1.2 | -0.5 | 4.8 | -2.8 | -0.3 | 1/10 |  | -1.2 | -1.1 | -0.1 | -4.4 |
| CF33 | ex-day short, seen below fair at 09:25, over 1% | 689 | 23.1 | 3.2 | 4.8 | 44.8 | 9.9 | 9/10 |  | 23.1 | 32.4 | 27.7 | -17.2 |
| CF33 | ex-day short, weighted by yield | 34,641 | 7.5 | 4.2 | 4.8 | 5.6 | 9.5 | 10/10 |  | 7.5 | 7.7 | 12.0 | 1.4 |
| CF4 | **main: ex-date, most shorted third, over 0.5%** | 5,047 | 7.1 | 2.6 | 4.8 | 6.7 | 8.9 | 7/10 |  | 7.1 | 6.2 | 13.0 | 0.1 |
| CF4 | ex-date, least shorted third | 6,165 | 1.0 | 0.5 | 4.8 | -7.9 | 7.8 | 4/10 |  | 1.0 | 5.4 | -7.1 | -6.4 |
| CF4 | ex-date, short volume high for the name | 6,203 | 8.5 | 4.0 | 4.8 | 4.4 | 13.3 | 8/10 |  | 8.5 | 9.7 | 13.5 | -0.8 |
| CF4 | ex-date, short volume low for the name | 5,612 | 0.7 | 0.3 | 4.8 | -2.8 | 4.9 | 7/10 |  | 0.7 | 4.0 | -1.5 | -5.0 |
| CF4 | pay date, most shorted third (control) | 4,957 | 7.4 | 2.8 | 4.8 | 3.1 | 18.5 | 8/10 |  | 7.4 | 10.7 | -1.9 | 14.4 |
| CF4 | pay date, least shorted third (control) | 6,097 | 8.9 | 4.3 | 4.8 | 6.9 | 10.5 | 9/10 |  | 8.9 | 9.5 | 7.3 | 8.5 |
| PF41 | pay day short, special dividends over 1% | 359 | 27.7 | 2.3 | 4.8 | 13.6 | 44.6 | 6/10 |  | 27.7 | 8.1 | 52.0 | 27.1 |
| PF41 | pay night, over 1%, retail share above the median | 3,068 | 19.6 | 6.8 | 4.8 | 19.5 | 19.9 | 10/10 | 19.6 |  | 26.0 | 6.7 | 20.9 |
| PF41 | night after the pay date's open: its close to the next open | 4,364 | 4.4 | 2.3 | 4.8 | 4.8 | 4.1 | 9/10 | 4.4 |  | 4.0 | 3.5 | 5.1 |
| PF41 | session after the pay date | 4,293 | 5.4 | 1.5 | 4.8 | 8.3 | 2.3 | 7/10 |  | 5.4 | 13.6 | -11.4 | 10.1 |
| PF41 | to the close 3 sessions later | 4,314 | 37.0 | 3.7 | 5.6 | 31.7 | 41.9 | 10/10 |  | 37.0 | 47.4 | 20.5 | 38.7 |
| PF41 | high yielders not paid, on days when 8 others are (control) | 10,206 | 4.0 | 0.5 | 4.8 | -9.3 | 10.0 | 3/10 |  | 4.0 | 3.4 | 15.5 | -8.8 |
| PF41 | days with 8 or more payers | 894 | 23.1 | 2.2 | 4.8 | 1.8 | 34.4 | 7/10 |  | 23.1 | 25.3 | 23.4 | 19.8 |
| PF41 | nights 5 to 7 sessions after the pay date (control) | 12,539 | 1.9 | 1.2 | 4.8 | 0.4 | 3.0 | 7/10 | 1.9 |  | 1.0 | 3.9 | 1.4 |
| PF41 | days with fewer than 8 | 3,430 | 15.4 | 4.9 | 4.8 | 10.4 | 21.6 | 9/10 |  | 15.4 | 21.0 | 2.6 | 19.7 |
| PF41 | retail share above the median | 3,024 | 21.8 | 5.7 | 4.8 | 14.3 | 29.8 | 9/10 |  | 21.8 | 24.5 | 15.8 | 22.6 |
| PF41 | retail share below the median | 1,300 | 4.2 | 0.7 | 4.8 | -9.6 | 14.4 | 5/10 |  | 4.2 | 10.4 | -7.1 | 12.3 |
| PF41 | seen above the last close at 09:25 | 865 | 32.6 | 4.6 | 4.8 | 13.1 | 43.5 | 8/10 |  | 32.6 | 31.4 | 18.2 | 61.6 |
| PF41 | seen below the last close at 09:25 | 591 | 23.5 | 3.0 | 4.8 | 4.3 | 37.2 | 8/10 |  | 23.5 | 21.6 | 20.4 | 35.3 |
| PF41 | opening auction over 1.5 times normal, from 10:00 | 2,354 | 0.3 | 0.1 | 10.1 | -7.1 | 6.6 | 4/10 |  | 0.3 | 6.7 | -8.6 | -1.9 |
| PF41 | opening auction under 1.5 times normal, from 10:00 | 1,805 | 7.9 | 1.6 | 10.9 | -1.3 | 17.6 | 7/10 |  | 7.9 | -2.9 | 15.3 | 12.6 |
| PF41 | session before the pay date | 4,306 | -1.3 | -0.4 | 4.8 | -7.8 | 5.5 | 3/10 |  | -1.3 | -0.9 | -2.3 | -0.9 |
| PF41 | pay night, special dividends over 1% | 362 | 26.4 | 5.3 | 4.6 | 22.1 | 30.2 | 9/10 | 26.4 |  | 29.8 | 35.0 | 21.3 |
| PF41 | pay day short, over 1%, ranks 1-500 | 1,122 | 22.0 | 5.0 | 4.8 | 11.5 | 31.7 | 9/10 |  | 22.0 | 22.0 |  |  |
| PF41 | pay night, over 1%, ranks 1-500 | 1,123 | 21.1 | 7.2 | 4.9 | 23.0 | 19.3 | 10/10 | 21.1 |  | 21.1 |  |  |
| PF41 | pay night, over 1%, retail share below the median | 1,289 | 7.1 | 2.6 | 4.8 | 0.9 | 11.5 | 7/10 | 7.1 |  | -2.9 | 2.7 | 13.0 |
| PF41 | pay nights of others, high yielders not paid (control) | 10,878 | -6.2 | -1.2 | 5.0 | 3.2 | -9.1 | 6/10 | -6.2 |  | -8.2 | -8.6 | -3.6 |
| PF41 | pay night, yield under 0.5% | 17,096 | 1.3 | 1.8 | 4.8 | 0.9 | 1.7 | 6/10 | 1.3 |  | 0.8 | -1.5 | 3.8 |
| PF41 | pay night, yield 0.5-1% | 13,113 | 3.3 | 3.2 | 4.8 | 4.0 | 2.5 | 9/10 | 3.3 |  | 2.3 | -2.4 | 8.2 |
| PF41 | pay day short, weighted by yield, open to close | 34,466 | 8.1 | 4.3 | 4.8 | 4.9 | 11.1 | 10/10 |  | 8.1 | 8.9 | 3.7 | 11.2 |
| PF41 | pay night, weighted by yield | 34,566 | 7.2 | 6.3 | 4.8 | 6.5 | 7.8 | 10/10 | 7.2 |  | 7.0 | 0.8 | 11.5 |
| PF41 | night before the pay date, long | 4,357 | 15.7 | 6.5 | 4.8 | 14.5 | 17.0 | 10/10 | 15.7 |  | 21.1 | 5.2 | 18.1 |
| PF41 | pay date by part: 10:00 to close | 4,164 | 3.3 | 1.2 | 10.4 | -4.8 | 10.7 | 7/10 |  | 3.3 | 3.4 | 2.6 | 4.0 |
| PF41 | pay date by part: open to 10:00 | 4,324 | 12.5 | 5.4 | 11.0 | 12.9 | 12.2 | 10/10 |  | 12.5 | 16.8 | 8.1 | 11.2 |
| PF42 | the same names a month earlier (control) | 4,136 | -0.8 | -0.4 | 4.8 | 2.2 | -3.5 | 5/10 | -0.8 |  | -3.6 | -1.2 | 1.1 |
| PF42 | ranks 1-500 | 1,098 | 2.6 | 0.7 | 4.9 | 8.0 | -2.3 | 7/10 | 2.6 |  | 2.6 |  |  |
| PF42 | from the close before that | 4,240 | -7.7 | -1.4 | 4.9 | -9.1 | -5.6 | 3/10 | -7.7 |  | 2.2 | -26.2 | -3.8 |
| PF42 | **main: last close with the dividend to the ex-day open, yield over 1%** | 4,246 | 9.7 | 4.4 | 4.8 | 10.6 | 9.3 | 9/10 | 9.7 |  | 2.6 | 15.5 | 11.2 |

## F207 The conference call by its own clock

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FT4 | call contradicts the move since the last close | 3,583 | 0.5 | 0.1 | 10.6 | -1.8 | 3.7 | 6/10 | -1.4 | 2.6 | -2.4 | 1.0 | 2.3 |
| LK50 | **main: from 1 normal unit** | 10,020 | 8.4 | 3.5 | 10.2 | 9.7 | 5.9 | 7/10 | 13.6 | 2.6 | 3.7 | 7.9 | 13.3 |
| LK50 | after 75 min of the call | 5,789 | 2.0 | 0.7 | 9.9 | 3.9 | -1.7 | 4/10 | 4.9 | -1.6 | 0.5 | -3.1 | 8.8 |
| LK50 | calls 13:00-15:00 to the next open | 288 | 11.8 | 1.3 | 9.5 | 13.2 | 8.7 | 7/10 | 9.2 | 14.2 | -0.9 | 23.6 | 20.3 |
| NE1 | entered in the closing auction, to the next close | 5,835 | 7.8 | 2.0 | 4.3 | 9.1 | 5.7 | 9/10 | 15.9 | -2.0 | 1.1 | 10.3 | 9.8 |
| NE1 | same clock, call already over, to the next close (control) | 7,791 | -9.5 | -2.2 | 11.0 | -3.6 | -15.8 | 2/10 | -15.1 | -2.2 | -17.6 | -11.0 | -1.5 |
| NE1 | same clock, call already over (control) | 7,791 | -4.9 | -1.7 | 10.8 | 1.1 | -11.7 | 4/10 | -5.7 | -3.8 | -6.0 | -7.3 | -2.0 |
| NE1 | ranks 1001-2000 | 2,772 | 17.5 | 2.6 | 15.0 | 30.0 | -2.6 | 7/10 | 27.2 | 5.1 |  |  | 17.5 |
| NE1 | to the next close | 5,872 | 19.9 | 4.1 | 10.6 | 24.3 | 12.4 | 8/10 | 32.2 | 5.7 | 7.5 | 23.7 | 27.0 |
| NE1 | **main: first 45 min of the call followed to the close** | 5,872 | 12.2 | 3.6 | 10.4 | 16.4 | 4.8 | 8/10 | 18.0 | 5.5 | 6.0 | 12.3 | 17.5 |
| NE2 | **main: the call gives back a third of the gap** | 2,007 | 2.4 | 0.4 | 10.9 | 5.5 | -2.7 | 6/10 | -1.7 | 6.1 | -4.4 | 0.2 | 9.0 |
| NE2 | given back in the 45 min before the call (control) | 819 | -16.1 | -1.5 | 11.3 | -14.0 | -19.9 | 3/10 | -10.0 | -21.5 | 2.6 | -47.0 | -4.3 |
| NE3 | ranks 1001-2000 | 1,204 | 32.3 | 1.5 | 4.4 | 68.7 | 1.2 | 7/10 | 26.5 | 39.1 |  |  | 32.3 |
| NE3 | **main: the evening call's move, half still held at 09:25, open to close** | 3,076 | 24.6 | 2.2 | 4.1 | 40.8 | 7.9 | 7/10 | 20.0 | 30.0 | 36.9 | 0.9 | 32.3 |
| NE3 | to 10:30 | 3,076 | 24.0 | 2.8 | 11.8 | 31.3 | 16.3 | 7/10 | 20.7 | 27.8 | 43.7 | 23.0 | 3.9 |
| NE3 | held or not | 4,940 | 22.3 | 2.5 | 3.9 | 29.8 | 15.2 | 8/10 | 16.8 | 28.5 | 28.1 | 5.1 | 30.8 |
| NE3 | calls from 17:00 | 1,579 | 27.8 | 1.8 | 4.3 | 54.4 | 1.2 | 7/10 | 16.7 | 40.9 | 35.6 | -3.1 | 47.6 |
| NE3 | call only the next day, same clock (control) | 695 | -12.9 | -0.6 | 4.6 | -25.4 | -3.0 | 4/10 | -7.4 | -18.9 | 2.6 | -37.5 | -2.3 |
| NE3 | call only the next day, held or not (control) | 1,346 | 19.0 | 1.0 | 4.5 | 7.8 | 25.4 | 6/10 | 38.1 | -1.0 | 41.0 | -5.6 | 27.6 |
| NE4 | to the close | 864 | -36.6 | -1.6 | 4.7 | 15.9 | -96.6 | 5/10 | -29.7 | -43.0 | -76.2 | 8.1 | -40.1 |
| NE4 | the morning's move before the call (control) | 831 | 16.7 | 1.1 | 10.9 | 12.9 | 22.2 | 7/10 | 6.0 | 27.2 | 20.4 | -32.6 | 61.6 |
| NE4 | call against the evening's move | 411 | -22.6 | -0.6 | 10.8 | 64.3 | -101.2 | 5/10 | 1.4 | -46.9 | -103.9 | 16.0 | 41.2 |
| NE4 | **main: breakfast call after evening results, to 10:30** | 864 | -16.0 | -0.8 | 10.9 | 30.7 | -69.5 | 5/10 | -7.4 | -24.0 | -48.8 | 20.9 | -18.8 |
| NE5 | **main: slow peers of a call's move** | 7,000 | 6.7 | 4.2 | 9.1 | 7.4 | 5.1 | 10/10 | 9.0 | 4.3 | 6.5 | 7.2 | 6.1 |
| NE5 | peers without results in 15 sessions | 4,229 | 7.6 | 3.5 | 9.4 | 8.3 | 5.9 | 9/10 | 8.5 | 6.6 | 8.1 | 8.5 | 4.9 |
| NE5 | peers of reporters whose call is over (control) | 9,183 | 4.0 | 2.5 | 9.4 | 5.6 | 2.6 | 9/10 | 5.6 | 2.4 | 4.2 | 1.6 | 7.6 |
| NE6 | **main: against the move before the call** | 3,217 | 12.8 | 3.3 | 16.9 | 21.4 | -1.4 | 7/10 | 13.2 | 12.3 | 6.9 | 1.8 | 25.0 |
| NE6 | same clock, call already over (control) | 6,129 | 4.0 | 1.8 | 17.9 | 5.8 | 1.7 | 7/10 | 5.1 | 2.6 | -0.5 | 3.6 | 7.8 |
| NE7 | 5 sessions | 1,321 | 32.0 | 1.3 | 5.7 | 59.6 | -2.6 | 7/10 | 39.2 | 19.5 |  | -37.9 | 75.8 |
| NE7 | whatever the reaction | 1,828 | 7.1 | 0.3 | 5.1 | 35.8 | -32.5 | 7/10 | 41.1 | -57.4 |  | -65.5 | 64.5 |
| NE7 | **main: never a call, small reaction, side of the figures, 3 sessions** | 1,321 | 30.0 | 1.4 | 5.2 | 63.1 | -15.7 | 8/10 | 40.3 | 12.3 |  | -52.5 | 81.7 |
| NE7 | with a call (control) | 14,742 | 0.4 | 0.1 | 4.6 | 12.5 | -13.4 | 6/10 | 1.3 | -2.3 |  | -17.4 | 13.4 |
| NE7 | dropped the call, short, 3 sessions | 906 | -12.7 | -0.5 | 5.4 | 23.6 | -48.3 | 6/10 |  | -12.7 |  | -10.7 | -15.0 |
| NE8 | unplanned call before the open, auction to next close | 673 | 36.2 | 1.0 | 4.9 | 40.0 | 29.4 | 7/10 | 15.0 | 72.5 | -24.7 | 24.1 | 102.9 |
| NE8 | **main: unplanned call in the session, 30 min in, next close** | 419 | 21.1 | 0.9 | 13.4 | 18.6 | 22.1 | 6/10 | 24.2 | 14.7 | 6.9 | 23.2 | 31.2 |
| NE8 | before the open, no call (control) | 9,230 | 15.5 | 2.2 | 4.6 | 5.0 | 27.4 | 8/10 | 2.7 | 32.5 | 6.2 | 10.1 | 41.7 |
| NE8 | in the session, no call (control) | 3,314 | 2.5 | 0.5 | 9.3 | -1.7 | 13.8 | 5/10 | 1.4 | 3.8 | -3.6 | 9.4 | 7.1 |

## F208 Result figures and the estimate in the same headline

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EV55 | headline estimate: gap against EPS, held to 10:00, next close | 698 | -5.9 | -0.4 | 8.9 | -11.1 | 0.4 | 7/10 | 0.8 | -7.3 | -2.3 | -10.6 |  |
| EV55 | headline estimate: gap agrees with EPS, held to 10:00, next close | 2,381 | 22.8 | 3.2 | 8.7 | 24.0 | 20.8 | 8/10 | 23.2 | 21.1 | 30.9 | 14.3 |  |
| NE10 | outlook and quarter agree (control) | 4,178 | -10.1 | -1.3 | 4.5 | -1.3 | -17.7 | 3/10 | -14.1 | 4.8 | -33.5 | -35.3 | 35.3 |
| NE10 | price still on the side of the quarter | 1,582 | 2.5 | 0.2 | 4.7 | -7.4 | 13.0 | 6/10 | -7.7 | 3.9 | -5.8 | -19.2 | 44.1 |
| NE10 | next close | 4,130 | 6.4 | 0.7 | 4.9 | -12.5 | 25.9 | 6/10 | 2.5 | 7.0 | -8.8 | -17.1 | 46.6 |
| NE10 | **main: outlook against the quarter, its side, open to close** | 4,130 | -11.2 | -1.5 | 4.6 | -23.5 | 1.6 | 4/10 | -8.9 | -11.5 | -15.6 | -32.4 | 13.4 |
| NE11 | over 1% of a day traded (control) | 9,252 | -7.3 | -1.0 | 4.3 | -6.4 | -9.2 | 5/10 | -7.6 | -6.2 |  | -28.1 | 10.7 |
| NE11 | no trade at all | 1,432 | 38.7 | 2.5 | 4.5 | 37.6 | 7.2 | 7/10 | 70.7 | -12.8 |  | -30.6 | 69.3 |
| NE11 | 3 sessions | 2,189 | 3.6 | 0.3 | 4.9 | 7.6 | -102.1 | 4/10 | 28.0 | -39.7 |  | -57.0 | 48.0 |
| NE11 | **main: agreeing figures nobody traded, ranks 501-2000, open to close** | 2,189 | 17.0 | 1.4 | 4.4 | 20.9 | -69.3 | 6/10 | 37.1 | -18.8 |  | -44.8 | 62.3 |
| NE12 | reversed, to the next close | 496 | 53.5 | 2.6 | 5.0 | 66.6 | 32.2 | 9/10 | 53.5 |  | 32.9 | 35.5 | 123.4 |
| NE12 | reversed: beat of a lowered bar, gap up, bought, open to close | 496 | 50.0 | 2.7 | 4.8 | 45.6 | 55.5 | 9/10 | 50.0 |  | 17.7 | 37.7 | 141.9 |
| NE12 | beat of both bars, same gap (control) | 1,316 | 17.5 | 1.4 | 4.8 | -0.9 | 38.0 | 7/10 |  | 17.5 | 10.4 | 24.9 | 23.0 |
| NE12 | mirror: miss of a raised bar, gap down, bought | 58 | 5.5 | 0.1 | 4.8 | -98.9 | 118.1 | 5/10 | 5.5 |  | -51.4 | 20.0 | 69.6 |
| NE12 | below the company's own range | 214 | -42.8 | -1.6 | 4.8 | -30.5 | -56.4 | 3/10 |  | -42.8 | 5.3 | -65.2 | -124.6 |
| NE12 | **main: beat of a lowered bar, gap up, short, open to close** | 494 | -51.3 | -2.8 | 4.8 | -48.6 | -54.3 | 1/10 |  | -51.3 | -17.7 | -37.7 | -149.2 |
| NE13 | comparable, same gap (control) | 12,818 | 8.5 | 3.2 | 22.7 | 13.0 | 2.1 | 8/10 | 6.5 | 9.5 | 2.2 | 8.6 | 12.8 |
| NE13 | in the auction | 967 | -38.1 | -2.4 | 11.3 | -28.2 | -56.8 | 2/10 | -33.2 | -43.5 | -9.0 | -40.4 | -64.8 |
| NE13 | **main: not comparable, against the gap 09:45-11:30** | 731 | -12.6 | -1.1 | 26.5 | -9.2 | -17.2 | 3/10 | -24.5 | 1.7 | -14.3 | -26.6 | -3.3 |
| NE66 | burst against the figures (control) | 181 | -4.7 | -0.1 | 15.0 | -5.5 | -36.8 | 4/10 | 5.6 | -11.4 | -25.4 | 57.3 | -32.4 |
| NE66 | **main: burst in the session with the headline figures, next close** | 199 | 47.9 | 1.3 | 14.4 | 56.7 | 40.7 | 8/10 | 9.4 | 192.6 | -16.5 | 108.7 | 40.4 |
| NE66 | 3 sessions | 199 | 33.5 | 0.7 | 14.7 | 50.7 | 14.0 | 7/10 | -24.1 | 249.7 | 8.4 | 113.3 | 5.7 |
| NE66 | entered in the closing auction | 204 | 27.1 | 1.3 | 4.9 | 35.0 | 18.7 | 6/10 | 12.9 | 84.8 | 9.9 | 49.2 | 24.0 |
| NE9 | reversed: against the figures the gap ignores, next close | 2,179 | 31.4 | 2.8 | 4.9 | 16.1 | 41.5 | 8/10 | 17.4 | 35.0 | 31.3 | 59.2 | -11.0 |
| NE9 | reversed, to the close | 2,179 | 27.3 | 2.9 | 4.6 | 19.5 | 32.5 | 8/10 | 16.2 | 30.2 | 24.9 | 54.8 | -9.2 |
| NE9 | same gap, figures disagree (control) | 2,557 | -12.8 | -1.2 | 4.7 | -7.2 | -18.7 | 2/10 | -20.4 | -4.9 | -0.8 | -18.7 | -33.6 |
| NE9 | ranks 1001-2000 | 676 | -0.0 | -0.0 | 5.0 | 20.0 | -10.9 | 5/10 | -7.2 | 21.4 |  |  | -0.0 |
| NE9 | all three given and agree | 315 | -62.9 | -2.1 | 5.0 | -13.7 | -85.4 | 4/10 | -63.8 | -56.6 | -73.9 | -124.9 | 75.4 |
| NE9 | to the close | 2,188 | -32.3 | -3.4 | 4.6 | -22.8 | -38.5 | 2/10 | -34.0 | -25.5 | -28.3 | -60.6 | 2.3 |
| NE9 | **main: figures agree, small gap their way, next close** | 2,188 | -36.3 | -3.2 | 4.8 | -20.9 | -46.6 | 2/10 | -39.0 | -25.8 | -31.3 | -67.3 | -0.0 |
| PF59 | ranks 1-500 | 5,815 | 13.6 | 2.2 | 4.7 | 3.1 | 27.4 | 7/10 | 0.8 | 27.0 | 13.6 |  |  |
| PF59 | gap in the direction of the stretch (control) | 15,524 | 6.7 | 1.1 | 4.5 | 15.1 | -3.7 | 7/10 | 11.7 | 0.8 | 14.2 | 5.3 | -2.9 |
| PF59 | **main: gap after results against the last ten sessions, third close** | 14,956 | 18.5 | 3.2 | 4.5 | 14.8 | 22.7 | 8/10 | 2.5 | 36.0 | 13.6 | 9.7 | 36.6 |
| PF59 | same close | 14,956 | 13.6 | 3.4 | 3.9 | 15.4 | 11.8 | 8/10 | 2.4 | 26.0 | 2.4 | 7.3 | 39.9 |
| PF59 | stretch over 2 normal sizes | 385 | -22.4 | -0.6 | 5.4 | -39.4 | -8.7 | 6/10 | -82.7 | 62.6 | 12.4 | -59.9 | -34.2 |

## F209 One peer score a morning

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FT36 | leader larger | 58,534 | 6.3 | 4.7 | 4.6 | 6.5 | 5.9 | 10/10 | 4.0 | 9.2 | 4.3 | 7.0 | 8.9 |
| FT36 | **main: under half its normal pre-market volume, without results** | 107,390 | 5.5 | 5.4 | 4.4 | 6.0 | 4.9 | 10/10 | 3.8 | 7.8 | 3.9 | 6.6 | 9.3 |
| FT36 | at least its normal volume (control) | 18,588 | 11.6 | 3.1 | 4.7 | 10.3 | 12.9 | 9/10 | 10.0 | 13.8 | 1.5 | 25.9 | 27.3 |
| FT36 | ranks 1001-2000 | 41,229 | 9.3 | 3.9 | 4.6 | 7.7 | 10.2 | 8/10 | 6.3 | 13.4 |  |  | 9.3 |
| LK1 | coverage and text peers | 10,710 | 24.6 | 10.4 | 4.4 | 28.0 | 19.7 | 10/10 | 24.2 | 25.0 | 9.1 | 28.7 | 48.3 |
| LK1 | text peers without a common broker | 84,916 | 14.7 | 11.5 | 4.1 | 15.6 | 13.1 | 10/10 | 16.0 | 13.4 | 7.9 | 15.1 | 20.8 |
| LK1 | next close | 65,979 | 5.9 | 4.2 | 4.1 | 3.1 | 8.8 | 9/10 | 8.5 | 3.3 | 6.3 | 5.5 | 6.2 |
| LK1 | **main: coverage peers that are not text peers, open to close** | 65,979 | 4.8 | 5.2 | 3.8 | 3.5 | 6.1 | 10/10 | 5.9 | 3.8 | 4.9 | 3.7 | 6.9 |
| LK1 | coverage and text, next in size (control) | 7,758 | 0.5 | 0.2 | 4.5 | 3.2 | -2.2 | 4/10 | 0.6 | 0.5 | 1.9 | -2.1 | 3.8 |
| LK1 | same sector and size, no common broker (control) | 62,426 | 3.7 | 4.0 | 3.8 | 3.3 | 4.1 | 8/10 | 4.5 | 2.9 | 4.1 | 4.0 | 2.5 |
| LK1 | 3 sessions | 65,973 | 5.6 | 2.6 | 4.6 | 1.3 | 9.7 | 8/10 | 5.5 | 5.8 | 4.1 | 6.4 | 6.4 |
| LK12 | reversed: supplier industry reports, 3 sessions (control) | 2,151 | 16.3 | 1.0 | 5.7 | 37.4 | 1.9 | 8/10 | 35.3 | -9.2 | 18.3 | 10.8 | 19.1 |
| LK12 | **main: reporters of the customer industry, next close** | 4,168 | -1.9 | -0.1 | 5.6 | 11.7 | -13.3 | 5/10 | 20.3 | -26.6 | -11.6 | -8.2 | 25.4 |
| LK12 | 3 sessions | 4,168 | -7.2 | -0.5 | 6.1 | -7.5 | -7.0 | 6/10 | 31.6 | -50.7 | -9.6 | -33.8 | 30.4 |
| LK12 | upstream names of ranks 1001-2000, 3 sessions | 2,475 | 30.4 | 1.7 | 6.0 | 26.7 | 42.6 | 9/10 | 51.2 | 7.4 |  |  | 30.4 |
| LK12 | unrelated industries, 3 sessions (control) | 105,796 | 4.4 | 1.5 | 5.6 | -0.8 | 9.9 | 6/10 | 6.5 | 1.9 | 3.2 | 2.9 | 8.9 |
| LK15 | patent neighbours of the same industry | 28,826 | 10.2 | 6.9 | 4.4 | 9.3 | 11.3 | 10/10 | 7.7 | 13.2 | 5.6 | 17.0 | 18.4 |
| LK15 | **main: patent neighbours of another industry** | 26,108 | 4.6 | 3.9 | 4.3 | 3.9 | 5.5 | 10/10 | 4.5 | 4.7 | 3.8 | 5.7 | 6.7 |
| LK15 | 3 sessions | 26,097 | 4.7 | 1.7 | 4.9 | 3.8 | 6.0 | 7/10 | 4.4 | 4.9 | 3.9 | 4.7 | 8.5 |
| LK16 | links over three years old (control) | 61,702 | 13.3 | 12.6 | 4.3 | 13.4 | 13.0 | 10/10 | 12.0 | 14.9 | 5.9 | 18.8 | 30.0 |
| LK16 | **main: links under a year old** | 65,089 | 4.0 | 5.0 | 3.9 | 3.9 | 4.1 | 9/10 | 2.9 | 5.2 | 3.5 | 3.9 | 6.2 |
| LK16 | young coverage links | 57,442 | 4.4 | 5.3 | 3.9 | 4.5 | 4.4 | 9/10 | 3.5 | 5.4 | 3.9 | 4.5 | 6.3 |
| LK2 | 3 sessions | 113,641 | 4.6 | 3.0 | 4.4 | 3.0 | 6.5 | 10/10 | 3.1 | 6.3 | 4.5 | 5.9 | 2.9 |
| LK2 | source 3 times larger | 33,536 | 6.4 | 4.7 | 4.2 | 5.4 | 7.4 | 10/10 | 3.3 | 9.6 | 6.5 | 3.9 | 9.8 |
| LK2 | same industry, same graphs (control) | 55,465 | 11.6 | 10.4 | 4.3 | 11.2 | 11.9 | 10/10 | 9.0 | 14.5 | 5.4 | 19.5 | 22.7 |
| LK2 | **main: other industry, not text peers, any event** | 113,673 | 3.4 | 5.4 | 3.7 | 2.8 | 4.2 | 10/10 | 3.1 | 3.8 | 3.3 | 3.3 | 4.3 |
| LK3 | three or more, that moved more than a third (control) | 1,799 | -5.6 | -0.8 | 4.8 | -4.2 | -8.6 | 5/10 | -5.4 | -5.8 | -9.3 | -15.6 | 59.8 |
| LK3 | exactly one (control) | 296,962 | 4.6 | 6.8 | 3.9 | 3.9 | 5.5 | 10/10 | 3.1 | 6.4 | 2.8 | 5.8 | 7.5 |
| LK3 | three or more, next close | 11,177 | 23.5 | 7.6 | 4.8 | 24.0 | 22.2 | 10/10 | 21.3 | 26.3 | 12.1 | 33.7 | 68.6 |
| LK3 | three or more, names drawn at random in the sector (control) | 8,143 | 1.3 | 0.4 | 4.7 | -2.3 | 7.4 | 6/10 | 6.7 | -5.3 | -1.6 | 8.3 | -2.9 |
| LK3 | three or more, next in size, not linked (control) | 7,644 | 3.6 | 1.9 | 4.7 | 2.6 | 5.1 | 8/10 | 2.1 | 5.2 | 3.4 | 3.4 | 5.0 |
| LK3 | three or more, entered at 09:35 | 10,866 | 5.4 | 2.8 | 11.6 | 6.2 | 3.8 | 6/10 | 2.8 | 8.6 | -2.0 | 11.7 | 28.0 |
| LK3 | three or more, entered at 10:00 | 11,003 | 3.2 | 2.0 | 9.0 | 3.7 | 2.2 | 5/10 | 2.9 | 3.7 | -0.7 | 4.9 | 18.8 |
| LK3 | three or more, only names with a pre-market price | 4,076 | 19.3 | 5.7 | 4.9 | 17.7 | 21.9 | 10/10 | 18.0 | 21.0 | 7.0 | 50.7 | 86.8 |
| LK3 | two | 34,801 | 13.2 | 10.0 | 4.5 | 12.0 | 14.8 | 10/10 | 11.4 | 15.2 | 5.9 | 19.4 | 29.3 |
| LK3 | three or more, no results at all | 5,474 | 25.1 | 8.3 | 4.9 | 25.7 | 23.7 | 10/10 | 19.0 | 32.8 | 11.9 | 40.9 | 59.9 |
| LK3 | three or more, this morning's results | 5,757 | 19.2 | 7.0 | 4.6 | 19.5 | 17.9 | 10/10 | 20.0 | 18.1 | 7.4 | 36.6 | 53.4 |
| LK3 | three or more, last evening's results | 6,562 | 27.2 | 9.9 | 4.5 | 27.3 | 27.0 | 10/10 | 25.9 | 28.5 | 13.9 | 37.3 | 92.4 |
| LK3 | ranks 501-2000, three or more | 5,760 | 43.8 | 12.4 | 4.8 | 42.7 | 44.3 | 10/10 | 39.9 | 48.7 |  | 38.6 | 57.1 |
| LK3 | four or more | 2,784 | 24.1 | 6.5 | 4.7 | 27.0 | 18.5 | 10/10 | 19.9 | 29.5 | 10.3 | 49.1 | 71.7 |
| LK3 | **main: three graphs or more, without evening results** | 11,177 | 21.9 | 10.7 | 4.6 | 22.4 | 20.7 | 10/10 | 19.6 | 24.7 | 9.4 | 38.6 | 57.1 |
| LK3 | ranks 1001-2000, three or more | 2,644 | 57.1 | 9.0 | 4.8 | 52.0 | 63.0 | 10/10 | 48.1 | 68.2 |  |  | 57.1 |
| LK39 | reporters that disagree (control) | 32,812 | 3.4 | 3.0 | 3.6 | 3.0 | 3.8 | 8/10 | 2.5 | 4.3 | 2.6 | 5.2 | 3.1 |
| LK39 | **main: two reporters that agree, open to close** | 87,669 | 10.7 | 10.3 | 4.0 | 10.3 | 11.2 | 10/10 | 10.9 | 10.6 | 7.5 | 13.0 | 19.1 |
| LK39 | three or more | 24,669 | 15.2 | 8.8 | 4.3 | 15.3 | 15.1 | 10/10 | 12.5 | 18.3 | 10.8 | 18.6 | 30.8 |
| LK39 | one reporter | 443,946 | 6.9 | 12.5 | 3.7 | 6.5 | 7.4 | 10/10 | 6.9 | 7.0 | 4.7 | 8.2 | 10.9 |
| LK39 | two reporters, next close | 87,669 | 10.8 | 6.4 | 4.3 | 8.9 | 12.7 | 9/10 | 9.2 | 12.5 | 6.5 | 14.2 | 20.9 |
| LK40 | slowest third, all events | 172,789 | 10.1 | 12.5 | 4.0 | 10.0 | 10.0 | 10/10 | 9.1 | 11.2 | 6.9 | 11.9 | 13.2 |
| LK40 | **main: slowest third, without evening results** | 115,506 | 9.2 | 9.3 | 4.2 | 8.1 | 10.5 | 10/10 | 7.8 | 10.8 | 5.7 | 11.5 | 12.2 |
| LK40 | fastest third (control) | 107,696 | 5.6 | 7.3 | 4.1 | 4.3 | 7.2 | 10/10 | 4.0 | 7.4 | 3.7 | 7.2 | 9.4 |
| LK41 | **main: bellwethers, top third** | 31,324 | 14.7 | 8.4 | 4.4 | 14.3 | 15.1 | 9/10 | 12.0 | 17.5 | 8.2 | 17.0 | 36.2 |
| LK41 | bottom third (control) | 37,991 | 6.3 | 4.3 | 4.2 | 6.3 | 6.0 | 8/10 | 6.6 | 5.9 | 2.8 | 9.3 | 12.2 |
| LK41 | top third, not one of the 300 largest | 20,607 | 15.5 | 6.8 | 4.5 | 18.1 | 13.0 | 9/10 | 12.5 | 18.6 | 7.0 | 17.6 | 36.2 |
| LK42 | industry words, peers that moved, faded (control) | 586 | -21.4 | -1.7 | 4.9 | -13.1 | -29.2 | 4/10 | -21.0 | -21.7 | 7.8 | -70.5 | -72.1 |
| LK42 | **main: industry words, open to close** | 39,997 | 11.1 | 7.0 | 4.4 | 11.3 | 10.8 | 9/10 | 9.6 | 12.5 | 6.5 | 15.3 | 18.5 |
| LK42 | industry words, next close | 39,997 | 12.1 | 5.0 | 4.6 | 11.9 | 12.3 | 9/10 | 9.5 | 14.4 | 5.1 | 19.9 | 20.8 |
| LK42 | own words (control) | 50,103 | 7.8 | 6.1 | 4.2 | 6.3 | 9.3 | 9/10 | 8.6 | 6.9 | 3.1 | 10.5 | 18.6 |
| LK42 | own words, peers that moved, faded | 666 | -16.8 | -1.7 | 4.8 | -18.9 | -15.9 | 1/10 | -19.9 | -14.2 | -0.6 | -25.6 | -89.7 |
| LK43 | **main: first two of the season** | 14,105 | 11.3 | 4.5 | 4.5 | 11.4 | 11.3 | 8/10 | 11.9 | 10.7 | 6.8 | 14.0 | 19.0 |
| LK43 | third to eighth | 43,270 | 13.2 | 9.5 | 4.1 | 13.2 | 13.4 | 10/10 | 9.7 | 16.7 | 7.5 | 15.8 | 26.4 |
| LK43 | ninth and later (control) | 93,313 | 8.1 | 8.3 | 3.9 | 7.1 | 9.0 | 10/10 | 8.5 | 7.6 | 4.4 | 10.5 | 15.9 |
| LK44 | macro mornings | 45,632 | 9.7 | 7.3 | 3.8 | 8.5 | 10.9 | 10/10 | 8.3 | 11.0 | 5.9 | 12.3 | 17.1 |
| LK44 | **main: evening more crowded than the week before** | 81,588 | 10.6 | 10.4 | 3.7 | 11.7 | 9.3 | 10/10 | 10.3 | 10.9 | 5.9 | 13.5 | 21.1 |
| LK44 | less crowded (control) | 27,338 | 9.4 | 5.0 | 4.2 | 4.9 | 14.7 | 10/10 | 7.3 | 11.4 | 3.8 | 12.9 | 19.6 |
| LK45 | its brokers are free (control) | 50,896 | 13.6 | 10.6 | 4.2 | 11.7 | 15.7 | 10/10 | 15.6 | 11.7 | 9.0 | 14.4 | 20.7 |
| LK45 | **main: its brokers are busy tonight** | 45,872 | 6.5 | 7.3 | 4.0 | 5.7 | 7.2 | 9/10 | 5.0 | 7.9 | 4.4 | 7.2 | 12.5 |
| LK46 | **main: every quiet peer, not mentioned** | 216,967 | 9.4 | 13.7 | 3.9 | 8.7 | 10.2 | 10/10 | 8.4 | 10.4 | 5.1 | 12.0 | 17.5 |
| LK46 | mentioned tonight (control) | 11,483 | 6.8 | 3.0 | 4.5 | 6.2 | 7.8 | 9/10 | 4.0 | 9.8 | 4.5 | 10.5 | 16.2 |
| LK47 | **main: no pre-market trade, without results** | 45,869 | 7.0 | 5.4 | 4.5 | 6.6 | 7.4 | 10/10 | 6.0 | 8.3 | 2.5 | 10.4 | 11.8 |
| LK47 | to 10:30 | 45,869 | 5.7 | 6.4 | 10.0 | 5.1 | 6.8 | 10/10 | 4.4 | 7.4 | 3.6 | 7.2 | 8.2 |
| LK47 | traded but unmoved | 4,391 | 7.5 | 2.0 | 5.0 | 1.7 | 12.5 | 6/10 | 3.5 | 13.1 | 2.3 | 16.2 | 22.0 |
| LK47 | twice normal volume (control) | 6,419 | 13.3 | 2.6 | 4.8 | 10.0 | 17.5 | 8/10 | 14.7 | 11.4 | 5.4 | 17.8 | 31.2 |
| LK48 | **main: equal ranks, 20 a day, open to close** | 49,275 | 24.3 | 15.3 | 4.8 | 24.9 | 23.8 | 10/10 | 21.3 | 28.1 | 16.3 | 24.6 | 28.8 |
| LK48 | names drawn at random in the sector (control) | 48,817 | 4.1 | 2.7 | 4.6 | 2.0 | 7.3 | 8/10 | 4.5 | 3.7 | 4.4 | 4.3 | 3.9 |
| LK48 | without evening results | 49,261 | 18.2 | 11.3 | 4.8 | 18.2 | 18.3 | 10/10 | 15.0 | 22.4 | 11.1 | 20.9 | 20.8 |
| LK48 | next close | 49,275 | 25.5 | 10.3 | 5.0 | 24.8 | 26.5 | 10/10 | 20.5 | 31.8 | 14.3 | 26.5 | 31.2 |
| LK48 | implied move and agreement only (best single part) | 48,739 | 20.3 | 12.9 | 4.7 | 19.6 | 21.1 | 10/10 | 17.9 | 23.1 | 13.2 | 24.4 | 27.8 |
| LK52 | **main: after a weekend or holiday** | 25,746 | 7.9 | 3.3 | 4.3 | 6.7 | 9.1 | 8/10 | 3.2 | 15.5 | 0.3 | 10.2 | 23.2 |
| LK52 | other mornings (control) | 191,221 | 9.6 | 13.6 | 3.8 | 8.9 | 10.4 | 10/10 | 9.3 | 9.9 | 5.6 | 12.3 | 16.7 |
| NE46 | open to close | 30,589 | 12.7 | 7.9 | 4.5 | 12.1 | 13.6 | 10/10 | 10.0 | 16.2 | 7.2 | 16.0 | 20.2 |
| NE46 | names of the same sector, open to close (control) | 26,845 | 2.2 | 1.4 | 4.5 | 1.2 | 3.7 | 6/10 | 1.4 | 3.2 | 0.6 | 0.2 | 7.3 |
| NE46 | guidance only, open to close | 4,532 | 15.1 | 3.8 | 4.8 | 17.5 | 6.4 | 8/10 | 13.1 | 17.0 | 6.8 | 17.2 | 36.2 |
| NE46 | names of the same sector (control) | 26,845 | 0.5 | 0.4 | 10.4 | -0.4 | 1.9 | 4/10 | -0.5 | 1.7 | 1.2 | -1.0 | 1.1 |
| NE46 | **main: three closest peers, no results, to 10:30** | 30,589 | 8.8 | 7.5 | 10.1 | 9.6 | 7.8 | 10/10 | 7.5 | 10.5 | 5.4 | 11.0 | 13.3 |
| NE60 | **main: every link, open to close** | 144,629 | 9.1 | 11.8 | 3.8 | 8.3 | 10.2 | 10/10 | 7.9 | 10.3 | 6.2 | 12.9 | 15.0 |
| NE60 | to 10:30 | 144,629 | 7.9 | 14.6 | 8.1 | 7.0 | 9.3 | 10/10 | 6.8 | 9.2 | 5.6 | 10.8 | 13.8 |
| NE60 | next close | 144,629 | 9.4 | 8.3 | 4.0 | 8.9 | 10.2 | 10/10 | 6.6 | 12.2 | 5.7 | 14.0 | 17.8 |
| NE60 | three sources or more | 90,308 | 8.6 | 10.7 | 4.0 | 7.2 | 10.4 | 10/10 | 7.8 | 9.4 | 5.4 | 15.0 | 19.1 |
| NE60 | without evening results | 142,283 | 6.7 | 8.5 | 3.8 | 6.0 | 7.7 | 10/10 | 5.8 | 7.6 | 4.5 | 9.9 | 11.2 |
| NE60 | without any results | 133,728 | 5.9 | 7.1 | 3.9 | 4.6 | 7.9 | 10/10 | 4.7 | 7.1 | 4.7 | 8.2 | 7.3 |
| NE60 | own move not taken off | 139,486 | 11.3 | 14.9 | 4.0 | 11.2 | 11.4 | 10/10 | 9.5 | 13.3 | 6.3 | 16.1 | 26.2 |
| NE60 | text peers only (best single graph) | 120,225 | 12.0 | 14.5 | 4.0 | 11.7 | 12.5 | 10/10 | 10.6 | 13.6 | 5.8 | 16.8 | 25.5 |
| NE60 | coverage only | 128,613 | 5.4 | 8.5 | 3.6 | 5.1 | 5.9 | 10/10 | 4.4 | 6.6 | 3.2 | 8.8 | 11.2 |
| NE60 | ranks 1001-2000 | 130,076 | 11.6 | 9.2 | 3.8 | 12.8 | 10.7 | 10/10 | 12.1 | 11.1 |  |  | 11.6 |
| NE60 | links drawn at random in the sector (control) | 144,088 | 1.5 | 1.8 | 3.7 | 0.7 | 2.4 | 7/10 | 1.8 | 1.2 | 3.2 | 1.4 | -2.8 |
| NE60 | next in size, not linked (control) | 144,609 | -0.6 | -0.9 | 3.7 | -1.4 | 0.6 | 4/10 | -0.4 | -0.8 | -0.0 | -0.2 | -4.5 |

## F210 Peers of guidance and rating changes

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LK20 | next in size in the sector, not linked (control) | 12,799 | 6.7 | 3.3 | 4.7 | 7.2 | 4.9 | 9/10 | 7.6 | 6.1 | 6.3 | 2.4 | 15.3 |
| LK20 | overnight, 3 sessions | 16,549 | 14.0 | 2.9 | 5.4 | 11.9 | 17.6 | 9/10 | 6.3 | 20.0 | 6.8 | 27.6 | 11.5 |
| LK20 | source with an item 2.02 | 6,453 | 19.2 | 5.2 | 4.8 | 22.4 | 10.9 | 9/10 | 15.9 | 21.3 | 13.0 | 21.5 | 31.0 |
| LK20 | only peers with a pre-market price | 4,450 | 17.5 | 4.5 | 4.9 | 22.2 | 8.7 | 9/10 | 17.0 | 17.9 | 9.5 | 28.9 | 44.4 |
| LK20 | names of the sector drawn at random (control) | 13,193 | 3.7 | 1.6 | 4.7 | 1.9 | 6.7 | 7/10 | 6.8 | 1.3 | 5.2 | 1.4 | 4.2 |
| LK20 | to 10:30 | 16,549 | 13.7 | 7.7 | 9.6 | 14.6 | 10.5 | 10/10 | 13.3 | 13.9 | 7.6 | 17.9 | 23.8 |
| LK20 | source without an item 2.02 | 10,275 | 13.3 | 5.0 | 4.8 | 13.5 | 11.6 | 10/10 | 14.6 | 12.1 | 5.1 | 20.9 | 24.9 |
| LK20 | same, 3 sessions (control) | 3,883 | 8.4 | 1.1 | 5.5 | 8.3 | 8.6 | 7/10 | 7.7 | 9.0 | 6.2 | 8.7 | 18.3 |
| LK20 | peers that guided or reported in 10 sessions (control) | 3,883 | 5.0 | 1.5 | 4.8 | 7.3 | -3.6 | 5/10 | 3.4 | 6.5 | 1.4 | 5.0 | 22.5 |
| LK20 | in session, closing auction, next close | 755 | 7.0 | 0.7 | 5.2 | 18.8 | -22.3 | 3/10 | -4.9 | 20.8 | 15.2 | 17.2 | -10.7 |
| LK20 | overnight cuts, 3 sessions | 9,354 | 20.0 | 2.6 | 5.8 | 19.5 | 20.6 | 8/10 |  | 20.0 | 5.4 | 38.9 | 29.0 |
| LK20 | **main: overnight guidance, open to close** | 16,549 | 15.6 | 7.1 | 4.7 | 16.9 | 11.1 | 10/10 | 15.2 | 16.0 | 7.9 | 21.5 | 27.6 |
| LK21 | **main: covered and untouched, next close** | 10,785 | -18.9 | -2.2 | 5.0 | -4.2 | -21.2 | 2/10 | -19.4 | -17.2 | -22.5 | -12.5 | -10.2 |
| LK21 | 3 sessions | 10,785 | -23.8 | -1.6 | 5.5 | 23.7 | -31.2 | 5/10 | -25.5 | -17.1 | -28.7 | -16.2 | -7.8 |
| LK21 | cuts, next close | 2,338 | -17.0 | -0.8 | 5.1 | 17.1 | -21.6 | 5/10 |  | -17.0 | -30.0 | 16.5 | -7.6 |
| LK21 | two brokers, next close | 2,111 | -47.2 | -2.2 | 4.9 | 2.5 | -48.5 | 3/10 | -40.3 | -67.5 | -56.0 | -34.3 | -11.3 |
| LK21 | names it does not cover (control) | 25,440 | -13.2 | -1.5 | 5.1 | -10.5 | -13.0 | 1/10 | -9.8 | -22.4 | -20.3 | -8.3 | -11.2 |
| LK49 | peers agree, closing auction, 3 sessions | 5,106 | -2.5 | -0.4 | 5.2 | 1.6 | -8.2 | 5/10 | -2.6 | -2.4 | 10.9 | -14.4 | -6.3 |
| LK49 | **main: peers agree, followed, 3 sessions** | 4,545 | 7.7 | 0.9 | 10.8 | 6.0 | 10.1 | 5/10 | 10.1 | 3.1 | 14.1 | -24.1 | 27.9 |
| LK49 | peers agree, close | 4,545 | 4.3 | 1.1 | 10.0 | 0.5 | 9.9 | 6/10 | 5.8 | 1.5 | -6.2 | -2.7 | 24.7 |
| LK49 | peers against, faded, close | 2,760 | 2.5 | 0.4 | 12.0 | 0.3 | 5.3 | 6/10 | 9.5 | -4.2 | 10.2 | 15.9 | -10.4 |
| LK49 | peers against, faded, 3 sessions | 2,760 | -4.1 | -0.3 | 12.8 | -24.8 | 23.9 | 4/10 | 11.5 | -19.1 | -29.0 | 28.3 | -10.9 |
| LK49 | sector ETF agrees, 3 sessions (control) | 7,366 | 9.3 | 1.4 | 11.3 | 10.6 | 6.8 | 6/10 | 7.6 | 12.8 | 10.2 | 0.4 | 15.5 |
| LK49 | sector ETF against, faded, 3 sessions (control) | 7,430 | 0.5 | 0.1 | 12.8 | -10.7 | 17.2 | 4/10 | 4.2 | -3.2 | 2.3 | 4.1 | -3.1 |
| LK61 | downgrades, ranks 1001-2000, same close | 13,074 | 18.9 | 5.1 | 5.0 | 19.8 | 17.9 | 10/10 |  | 18.9 |  |  | 18.9 |
| LK61 | downgrades outside the 5 largest, 2nd close | 15,892 | 11.0 | 2.5 | 5.4 | 8.1 | 14.3 | 9/10 |  | 11.0 | 4.7 | 15.6 | 21.3 |
| LK61 | downgrades, only peers with a pre-market price | 8,450 | 16.1 | 5.8 | 5.1 | 13.5 | 18.9 | 9/10 |  | 16.1 | 10.5 | 32.7 | 33.5 |
| LK61 | downgrades, peers that already moved (control) | 3,035 | 12.5 | 1.8 | 5.3 | 7.8 | 18.5 | 8/10 |  | 12.5 | 6.0 | 16.3 | 67.8 |
| LK61 | random names, 2nd close (control) | 25,579 | 5.7 | 1.8 | 5.3 | 2.6 | 9.4 | 8/10 |  | 5.7 | 6.0 | 7.8 | 2.3 |
| LK61 | downgrades, text peers, same close | 19,346 | 18.8 | 8.1 | 5.0 | 17.7 | 20.4 | 10/10 |  | 18.8 | 11.6 | 27.0 | 26.0 |
| LK61 | next in size in the sector, not linked (control) | 25,013 | 2.8 | 1.7 | 5.0 | 1.0 | 4.9 | 6/10 |  | 2.8 | 2.5 | 3.3 | 3.2 |
| LK61 | names of the sector drawn at random (control) | 25,579 | 3.6 | 1.7 | 5.0 | 1.5 | 6.2 | 8/10 |  | 3.6 | 2.0 | 7.9 | 1.1 |
| LK61 | **main: downgrades, 2nd close** | 33,508 | 12.3 | 4.3 | 5.3 | 11.4 | 13.6 | 9/10 |  | 12.3 | 5.6 | 19.5 | 23.7 |
| LK61 | downgrades, same close | 33,508 | 12.0 | 6.9 | 5.0 | 10.5 | 14.3 | 10/10 |  | 12.0 | 7.2 | 18.0 | 18.9 |
| LK61 | both, 2nd close | 59,985 | 9.7 | 5.2 | 4.8 | 11.4 | 7.4 | 9/10 | 6.6 | 12.3 | 6.1 | 13.0 | 16.7 |
| LK61 | downgrades, coverage graph, 2nd close | 16,497 | 3.4 | 1.2 | 5.2 | 4.5 | 1.9 | 6/10 |  | 3.4 | -0.1 | 8.3 | 12.1 |
| LK62 | overnight, ranks 1001-2000, 2nd close | 8,511 | 32.0 | 5.0 | 5.3 | 29.5 | 36.1 | 10/10 | 22.3 | 45.7 |  |  | 32.0 |
| LK62 | overnight, ranks 1-500 (control) | 9,943 | 9.3 | 5.0 | 4.8 | 8.7 | 10.6 | 10/10 | 5.4 | 14.7 | 9.3 |  |  |
| LK62 | ranks 1001-2000, next in size, not linked (control) | 5,222 | 7.5 | 1.3 | 4.9 | -1.2 | 17.9 | 5/10 | 7.2 | 7.8 |  |  | 7.5 |
| LK62 | ranks 1001-2000, names of the sector drawn at random (control) | 8,342 | 0.8 | 0.2 | 4.8 | 7.7 | -7.7 | 5/10 | -4.7 | 9.0 |  |  | 0.8 |
| LK62 | ranks 1001-2000, only peers with a pre-market price | 1,164 | 39.8 | 2.9 | 5.3 | 13.3 | 58.6 | 8/10 | 38.1 | 42.2 |  |  | 39.8 |
| LK62 | ranks 1001-2000, to 10:30 | 8,511 | 21.0 | 6.0 | 16.7 | 23.2 | 18.6 | 10/10 | 15.9 | 28.2 |  |  | 21.0 |
| LK62 | **main: overnight, ranks 1001-2000, open to close** | 8,511 | 30.6 | 6.9 | 5.0 | 27.1 | 34.7 | 10/10 | 28.8 | 33.1 |  |  | 30.6 |
| LK62 | in session, closing auction, ranks 1-500 (control) | 1,245 | -6.7 | -1.2 | 5.3 | -8.6 | -2.7 | 3/10 | 2.0 | -22.4 | -6.7 |  |  |
| LK62 | in session, closing auction, ranks 1001-2000 | 739 | -14.5 | -1.2 | 5.5 | 6.9 | -56.8 | 5/10 | -13.0 | -17.3 |  |  | -14.5 |
| LK62 | overnight, ranks 501-1000 | 7,453 | 18.5 | 6.0 | 5.0 | 19.8 | 17.2 | 9/10 | 13.5 | 25.2 |  | 18.5 |  |
| LK62 | overnight, text peers, ranks 1001-2000 | 21,607 | 21.0 | 6.2 | 4.8 | 22.0 | 20.7 | 10/10 | 18.9 | 24.1 |  |  | 21.0 |
| LK62 | ranks 1001-2000, without guidance | 6,907 | 25.4 | 5.1 | 5.1 | 17.7 | 32.8 | 9/10 | 25.5 | 25.2 |  |  | 25.4 |
| LK63 | next in size in the sector, not linked (control) | 31,450 | 7.9 | 3.6 | 4.6 | 6.8 | 9.2 | 9/10 | 10.3 | 5.4 | 4.3 | 8.0 | 10.7 |
| LK63 | ranks 1001-2000 | 17,832 | 15.6 | 3.9 | 4.7 | 13.5 | 18.6 | 9/10 | 16.4 | 14.8 |  |  | 15.6 |
| LK63 | evening reports too | 89,182 | 7.9 | 5.1 | 4.3 | 6.1 | 10.2 | 10/10 | 6.5 | 9.4 | 7.2 | 6.5 | 9.5 |
| LK63 | **main: closing auction, 2 sessions** | 40,547 | 8.3 | 3.8 | 4.5 | 9.4 | 6.7 | 9/10 | 5.9 | 10.9 | 5.1 | 1.7 | 15.6 |
| LK63 | reporter larger | 21,490 | 12.0 | 3.9 | 4.8 | 11.8 | 12.2 | 8/10 | 10.9 | 13.2 | 13.5 | -1.7 | 18.1 |
| LK63 | peers that already moved (control) | 18,174 | -1.9 | -0.5 | 4.9 | -1.1 | -3.1 | 2/10 | -4.2 | 0.6 | -2.4 | -6.5 | 1.8 |
| LK63 | names of the sector drawn at random (control) | 32,720 | 4.3 | 1.9 | 4.6 | 4.2 | 4.1 | 9/10 | 3.6 | 5.0 | 6.7 | 5.5 | 2.0 |
| LK69 | **main: 3 closest smaller rivals, 5 sessions** | 152 | 34.4 | 0.4 | 6.7 | 32.8 | -19.8 | 6/10 | 34.4 |  | -161.7 | 97.9 | 174.3 |
| LK69 | rivals in one graph only (control) | 2,093 | 55.4 | 1.9 | 6.4 | 89.0 | 32.7 | 7/10 | 55.4 |  | 229.3 | 29.9 | -29.3 |
| LK69 | 15% jump | 90 | 176.5 | 1.7 | 6.7 | 162.5 | 64.8 | 7/10 | 176.5 |  | 224.4 | 209.4 | 124.2 |
| LK69 | open to close | 152 | 27.5 | 0.7 | 5.5 | 52.1 | 15.9 | 7/10 | 27.5 |  | 15.4 | -20.2 | 111.3 |
| PF57 | **main: noon, lag explained by ETF flow, close** | 1,642 | -0.6 | -0.2 | 8.9 | -3.5 | 4.2 | 5/10 | -2.4 | 1.1 | 0.0 | -0.9 | -1.9 |
| PF57 | lag not explained (control) | 80,663 | 3.5 | 7.1 | 8.1 | 4.8 | 1.7 | 10/10 | 4.6 | 2.3 | 2.4 | 2.7 | 8.1 |
| PF57 | every laggard at noon | 83,543 | 3.5 | 7.2 | 8.1 | 4.8 | 1.7 | 10/10 | 4.6 | 2.3 | 2.5 | 2.7 | 7.8 |
| PF57 | next close | 1,642 | -2.8 | -0.3 | 9.2 | -18.9 | 24.3 | 6/10 | -3.4 | -2.1 | 1.7 | -6.2 | -11.3 |
| PF57 | own flow not against, close | 58,985 | 3.4 | 5.9 | 8.2 | 4.7 | 1.6 | 9/10 | 4.4 | 2.2 | 2.6 | 2.6 | 7.1 |

## F211 Links that a filing or release names

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FT10 | same in the session, next close | 14 | 88.2 | 2.3 | 12.3 | 88.0 | 86.4 | 6/10 | 75.1 | 119.8 | 98.8 | 150.1 | -8.6 |
| FT10 | items 1.01, 2.01, 7.01, 8.01, overnight, next close | 198 | -1.5 | -0.1 | 5.3 | -10.0 | 17.5 | 5/10 | 8.3 | -23.4 | -34.7 | 30.9 | 71.1 |
| LK13 | the naming company moves, the named traded (control) | 11,196 | 3.2 | 2.4 | 4.5 | 1.9 | 4.8 | 7/10 | 1.2 | 5.6 | 2.1 | 9.2 | 5.5 |
| LK13 | **main: named in the 10-K, not text peers, open to close** | 21,953 | 7.1 | 3.5 | 4.6 | 5.5 | 9.2 | 10/10 | 4.1 | 10.6 | 3.6 | 3.2 | 16.5 |
| LK13 | 3 sessions | 21,953 | 11.4 | 2.2 | 5.4 | 3.6 | 20.9 | 6/10 | 2.0 | 22.7 | 0.6 | 17.1 | 17.7 |
| LK13 | text peers too | 36,826 | 15.0 | 8.4 | 4.6 | 12.9 | 18.1 | 10/10 | 12.7 | 17.8 | 9.8 | 12.9 | 24.3 |
| LK13 | named as rivals | 6,616 | 9.1 | 3.2 | 4.8 | 4.2 | 15.4 | 8/10 | 6.2 | 12.4 | 3.9 | 5.4 | 20.0 |
| LK13 | named as clients or partners | 8,403 | 5.9 | 2.2 | 4.8 | 5.0 | 7.7 | 8/10 | 2.2 | 10.3 | 3.7 | 4.3 | 11.0 |
| LK14 | **main: releases that read alike, open to close** | 69,070 | 5.9 | 6.9 | 3.9 | 6.6 | 4.8 | 10/10 | 5.4 | 6.3 | 4.0 | 6.9 | 9.7 |
| LK14 | next close | 69,070 | 8.4 | 5.8 | 4.1 | 7.5 | 9.0 | 10/10 | 6.0 | 10.7 | 6.2 | 8.5 | 14.4 |
| LK14 | text peers 26 to 50 (control) | 59,130 | 8.1 | 5.4 | 4.3 | 9.8 | 5.7 | 10/10 | 9.6 | 6.6 | 5.6 | 11.3 | 9.2 |
| LK14 | like its previous release | 69,864 | 7.2 | 8.5 | 3.9 | 7.1 | 7.1 | 10/10 | 6.9 | 7.5 | 5.7 | 6.9 | 11.4 |
| LK14 | three nearest | 24,376 | 8.0 | 6.2 | 4.1 | 10.4 | 4.7 | 9/10 | 7.5 | 8.4 | 4.0 | 12.0 | 13.3 |
| LK60 | new links only, 3 sessions | 30,905 | 5.9 | 2.4 | 4.7 | 7.2 | 4.0 | 8/10 | 1.7 | 10.3 | 8.1 | 4.3 | 5.9 |
| LK60 | next close | 40,564 | 3.3 | 2.7 | 4.2 | 4.5 | 1.2 | 9/10 | 2.5 | 4.1 | 5.4 | 2.1 | 3.1 |
| LK60 | **main: enlarged customer graph, closing auction, 3 sessions** | 40,561 | 5.4 | 2.4 | 4.6 | 6.2 | 4.5 | 7/10 | 1.2 | 10.1 | 5.0 | 5.0 | 5.9 |
| LK60 | reported shares only, 3 sessions | 9,099 | 5.5 | 1.2 | 5.2 | 4.4 | 7.8 | 7/10 | 0.1 | 11.5 | -1.5 | 0.8 | 13.4 |
| LK60 | links ended two years ago, 3 sessions (control) | 6,495 | 9.6 | 2.1 | 5.0 | 4.9 | 13.0 | 6/10 | 13.1 | 6.0 | 8.2 | 12.6 | 8.3 |
| LK60 | customer moved with news, 3 sessions | 20,537 | 4.6 | 1.6 | 4.9 | 6.0 | 2.6 | 9/10 | -3.1 | 13.7 | 4.2 | -1.0 | 8.0 |
| LK7 | in the session, 5 minutes later, close | 65 | 8.7 | 0.4 | 11.0 | 33.7 | -83.2 | 5/10 | 18.7 | -4.4 | -19.9 | 48.8 | 16.7 |
| LK7 | overnight, next close | 996 | 14.2 | 1.2 | 5.1 | 5.3 | 26.2 | 5/10 | 15.9 | 11.7 | 0.8 | 39.3 | 13.6 |
| LK7 | overnight, filer 5 times larger | 427 | 15.2 | 1.2 | 4.9 | -15.2 | 48.2 | 7/10 | 17.6 | 12.2 | -10.2 | 40.0 | 30.6 |
| LK7 | overnight, first time in 500 days | 422 | 7.2 | 0.6 | 4.9 | -5.3 | 28.4 | 7/10 | 28.6 | -22.3 | 0.0 | 43.0 | -46.0 |
| LK7 | banks and exchanges named, overnight (control) | 68 | 27.9 | 1.0 | 4.7 | -2.5 | 49.9 | 5/10 | 1.1 | 84.4 | 31.8 | 17.0 | 20.0 |
| LK7 | **main: smaller company named in an exhibit, overnight, open to close** | 996 | 13.0 | 1.7 | 4.8 | 3.1 | 27.5 | 8/10 | 20.7 | 1.7 | 4.8 | 29.2 | 10.5 |
| LK8 | pairs that move against each other, any time, close | 4 | 12.6 | 0.3 | 6.9 | -86.4 | 45.6 | 1/10 | 61.4 | -3.6 | -10.4 | 81.6 |  |
| LK8 | second tagged name, in the session (control) | 149 | 6.3 | 0.4 | 8.0 | -3.5 | 14.1 | 5/10 | 28.4 | -19.2 | 5.6 | 24.7 | -30.1 |
| LK8 | **main: named and not tagged, overnight, open to close** | 24 | 76.5 | 1.7 | 5.0 | 53.7 | 94.5 | 6/10 | 133.9 | -71.9 | 109.2 | 118.5 | -30.1 |
| LK8 | in the session, 15 minutes later, close | 23 | 6.2 | 0.3 | 9.6 | -38.4 | 144.6 | 3/10 | -8.2 | 14.0 | -3.3 | -38.8 | 104.4 |
| LK8 | overnight, any size | 114 | -0.7 | -0.0 | 5.0 | -10.1 | 16.8 | 4/10 | 3.7 | -7.1 | 8.1 | -68.8 | 50.3 |
| LK8 | overnight, next close | 24 | 110.4 | 2.4 | 5.2 | 197.2 | 13.9 | 7/10 | 126.1 | 69.9 | 82.0 | 277.7 | 100.6 |
| LK8 | second tagged name, overnight (control) | 257 | -23.5 | -0.9 | 4.9 | -51.6 | 18.4 | 4/10 | -43.1 | 4.9 | -20.7 | -59.9 | 9.4 |
| LK9 | **main: sales in China, open to close** | 1,215 | 14.3 | 1.1 | 5.2 | 6.0 | 14.6 | 6/10 | 9.1 | 19.7 | 1.6 | 27.2 | 28.1 |
| LK9 | all countries | 39,296 | 0.8 | 0.4 | 4.8 | -0.9 | 1.7 | 5/10 | 1.3 | 0.1 | 0.3 | 1.3 | 1.2 |
| LK9 | all countries, next close | 39,296 | 0.3 | 0.1 | 5.0 | -2.2 | 1.9 | 4/10 | 1.2 | -0.7 | 0.4 | 1.4 | -2.0 |
| LK9 | same industries, no sales there, all countries (control) | 52,018 | -1.9 | -1.0 | 4.8 | -5.3 | 1.7 | 3/10 | -2.6 | -1.1 | -0.3 | -3.2 | -3.2 |
| LK9 | two such reporters, all countries | 4,017 | 6.2 | 0.9 | 4.8 | 0.8 | 8.3 | 7/10 | 11.5 | -2.3 | 3.1 | 4.9 | 19.4 |
| NE22 | same close | 235 | 10.3 | 1.1 | 9.3 | 0.9 | 22.9 | 5/10 | 11.3 | 9.4 | 4.6 | 1.2 | 45.4 |
| NE22 | overnight, opening auction, next close | 3,111 | -6.4 | -0.8 | 5.3 | 2.3 | -16.5 | 6/10 | -21.5 | 10.6 | 3.7 | -16.0 | -17.2 |
| NE22 | ranks 1001-2000, next close | 88 | 11.7 | 0.3 | 15.8 | 6.5 | 20.9 | 5/10 | -4.7 | 31.0 |  |  | 11.7 |
| NE22 | **main: silent 8-K in the session, links behind, next close** | 235 | -0.5 | -0.0 | 9.5 | 2.1 | -7.4 | 5/10 | 5.1 | -6.2 | 12.5 | -29.4 | 11.7 |
| NE22 | 8-K with a story, next close (control) | 389 | 28.8 | 1.4 | 9.9 | 42.4 | -1.1 | 7/10 | 19.6 | 44.0 | 10.5 | 30.0 | 80.7 |
| NE22 | customers and suppliers, next close | 2 | 0.2 | 0.0 | 9.0 | 0.2 |  | 1/10 |  | 0.2 |  | 0.2 |  |
| NE22 | 8-K with a story, overnight (control) | 9,113 | 20.9 | 3.8 | 5.2 | 21.6 | 20.2 | 9/10 | 19.6 | 22.7 | 14.2 | 15.9 | 44.4 |
| NE48 | **main: bystander dragged along, faded, 60 minutes** | 1,373 | 0.1 | 0.0 | 9.3 | -2.4 | 3.6 | 5/10 | -1.2 | 1.3 | -1.5 | 6.0 | 6.7 |
| NE48 | bystander dragged along, ranks 1001-2000 | 224 | 6.7 | 0.6 | 23.7 | -6.0 | 66.0 | 5/10 | 6.2 | 7.1 |  |  | 6.7 |
| NE48 | roles exchanged, close (control) | 114 | 5.9 | 0.7 | 7.2 | 5.3 | 6.7 | 4/10 | -4.2 | 14.9 | 8.0 | 3.4 | -22.6 |
| NE48 | **main: linked bystander behind, followed, close** | 221 | -5.0 | -0.7 | 7.0 | 3.8 | -26.6 | 4/10 | -7.5 | -2.3 | -5.0 | -4.4 | -7.1 |
| NE48 | subject faded (control) | 921 | -8.6 | -2.5 | 10.1 | -3.0 | -15.0 | 1/10 | -5.9 | -11.3 | -11.8 | 18.8 | -26.7 |

## F212 One score for everything that happened

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FT40 | three sources | 887 | 48.7 | 2.4 | 5.6 | 69.5 | 16.1 | 6/10 | 51.9 | 34.2 | 45.5 | 3.4 | 114.9 |
| FT40 | two events of one source (control) | 9,151 | 16.4 | 1.9 | 5.4 | 24.6 | 6.9 | 8/10 | 10.3 | 23.9 | 21.4 | -16.0 | 41.7 |
| FT40 | **main: votes of sources reach 2, opening auction, 5 sessions** | 3,915 | 45.1 | 3.8 | 5.6 | 76.4 | -2.8 | 7/10 | 40.6 | 65.9 | 39.0 | 18.3 | 85.1 |
| FT40 | ranks 501-2000 | 2,429 | 50.7 | 2.9 | 5.6 | 99.6 | -17.2 | 7/10 | 46.9 | 86.3 |  | 18.3 | 85.1 |
| NE37 | part alone: option reports, opening auction | 9,771 | 6.8 | 0.4 | 5.7 | 13.4 | -3.7 | 7/10 |  | 6.8 | 4.2 | 14.5 | 9.2 |
| NE37 | part alone: legal news, opening auction | 7,713 | 17.0 | 2.7 | 5.5 | 23.5 | 8.1 | 9/10 |  | 17.0 | 7.9 | 75.8 | 37.5 |
| NE37 | part alone: stories on stakes, opening auction | 8,899 | 20.6 | 3.3 | 4.9 | 21.9 | 17.8 | 10/10 | 29.0 | 14.9 | 12.4 | 26.9 | 70.9 |
| NE37 | event dates moved 30-90 sessions later (control) | 46,010 | 2.3 | 0.9 | 4.6 | 2.0 | 2.8 | 6/10 | 0.5 | 4.2 | 1.3 | 1.4 | 4.4 |
| NE37 | without the kinds behind checked trades | 39,172 | 5.3 | 1.7 | 4.9 | 13.4 | -5.2 | 7/10 | 1.7 | 7.6 | 3.7 | 0.1 | 12.4 |
| NE37 | equal weights | 75,002 | 6.9 | 3.0 | 4.3 | 11.3 | 1.1 | 7/10 | 6.5 | 7.5 | 5.9 | 1.1 | 13.5 |
| NE37 | two live events or more | 30,898 | 8.2 | 2.1 | 4.8 | 16.0 | -1.7 | 8/10 | 9.9 | 6.5 | 9.2 | -10.4 | 23.1 |
| NE37 | opening auction, events to 09:20 | 53,767 | 16.2 | 5.4 | 4.4 | 17.5 | 14.6 | 9/10 | 18.2 | 14.0 | 12.7 | 3.3 | 43.2 |
| NE37 | **main: score's top and bottom 2%, closing auction, 4 sessions** | 53,148 | 8.6 | 3.0 | 4.5 | 14.0 | 1.7 | 8/10 | 10.0 | 7.0 | 6.8 | 1.2 | 17.3 |
| NE37 | part alone: buybacks, opening auction | 6,021 | 42.4 | 6.1 | 5.4 | 29.7 | 63.9 | 10/10 | 42.4 |  | 28.6 | 39.2 | 81.9 |
| NE37 | part alone: results beats, opening auction | 43,486 | 2.1 | 0.3 | 5.4 | 15.3 | -11.8 | 6/10 | 2.1 |  | 4.8 | -7.8 | 8.6 |
| NE37 | part alone: outlook against the estimate, opening auction | 7,532 | 9.9 | 1.1 | 5.4 | 14.4 | 5.1 | 8/10 | 9.9 |  | -1.9 | -6.1 | 41.5 |
| NE37 | part alone: upgrades, opening auction | 26,663 | 12.7 | 2.6 | 5.4 | 12.1 | 14.2 | 7/10 | 12.7 |  | 11.1 | 0.9 | 34.4 |
| NE37 | part alone: other 8-Ks (8.01), opening auction | 49,076 | 4.2 | 1.0 | 5.6 | 5.1 | 2.9 | 6/10 |  | 4.2 | 3.6 | 4.0 | 6.4 |
| NE37 | part alone: insider purchases, opening auction | 18,901 | 18.3 | 1.1 | 5.4 | 40.3 | -9.2 | 9/10 | 18.3 |  | 9.8 | 13.3 | 34.2 |
| NE37 | part alone: officers' sales, opening auction | 16,700 | 8.2 | 3.0 | 5.5 | 6.0 | 12.4 | 9/10 |  | 8.2 | 6.7 | 11.5 | 12.4 |
| NE37 | opening auction, own events, checked kinds left out | 38,392 | 8.6 | 2.5 | 4.7 | 9.2 | 8.1 | 7/10 | -0.5 | 13.3 | 7.9 | 0.8 | 23.4 |
| NE37 | opening auction, event dates moved 30-90 sessions later (control) | 46,047 | 1.8 | 0.7 | 4.4 | 0.6 | 3.3 | 6/10 | -3.3 | 6.4 | 2.4 | -4.7 | 10.0 |
| NE37 | opening auction, own events, next close | 53,782 | 14.2 | 7.1 | 3.9 | 14.6 | 13.8 | 10/10 | 17.1 | 10.7 | 9.6 | 5.7 | 38.7 |
| NE37 | opening auction, own events, same close | 53,794 | 9.6 | 6.7 | 3.7 | 10.7 | 8.4 | 10/10 | 12.1 | 6.6 | 5.1 | 5.9 | 27.6 |
| NE37 | opening auction, own events point that way | 53,757 | 16.3 | 5.4 | 4.4 | 17.5 | 14.6 | 9/10 | 18.3 | 14.0 | 12.7 | 3.5 | 43.2 |
| NE38 | chief executive or finance chief | 220 | 57.1 | 1.0 | 5.6 | 7.6 | 140.7 | 6/10 | 57.1 |  | 47.4 | 98.0 | 28.4 |
| NE38 | to the next close | 819 | 19.8 | 1.4 | 5.0 | 2.7 | 43.0 | 7/10 | 19.8 |  | 12.9 | -1.9 | 61.1 |
| NE38 | no bad event in 40 sessions (control) | 9,044 | 7.2 | 0.3 | 5.6 | 44.9 | -33.6 | 7/10 | 7.2 |  | -9.1 | -3.0 | 34.4 |
| NE38 | **main: insider buys within 10 sessions of a bad event, 5 sessions** | 819 | 20.0 | 0.8 | 5.6 | 14.6 | 32.8 | 7/10 | 20.0 |  | 18.0 | 16.7 | 28.3 |
| NE38 | offerings left out | 389 | 37.9 | 1.0 | 5.6 | 29.1 | 61.2 | 6/10 | 37.9 |  | 50.8 | -14.3 | 65.1 |
| NE39 | **main: second red flag in 180 days, short 10 sessions** | 962 | 62.3 | 1.2 | 7.6 | 24.6 | 138.9 | 8/10 |  | 62.3 | 63.4 | 87.0 | 44.8 |
| NE39 | 5 sessions | 964 | 48.1 | 1.3 | 6.0 | 48.4 | 47.6 | 8/10 |  | 48.1 | 54.9 | -7.0 | 78.2 |
| NE39 | two harmless items (control) | 115 | -40.2 | -0.6 | 7.2 | 7.8 | -102.5 | 4/10 |  | -40.2 | 11.6 | -149.8 | -25.1 |
| NE39 | first flag | 2,710 | 43.9 | 2.0 | 7.4 | 40.5 | 48.3 | 8/10 |  | 43.9 | -9.5 | 63.6 | 103.4 |
| NE39 | ranks 1001-2000 | 630 | 44.8 | 0.6 | 7.7 | 25.3 | 125.1 | 7/10 |  | 44.8 |  |  | 44.8 |
| NE40 | 5 sessions | 482 | 18.0 | 1.4 | 5.6 | 11.4 | 33.3 | 8/10 |  | 18.0 | 24.1 | -23.1 | 31.9 |
| NE40 | **main: officers sell within 10 sessions of a buyback, short 10 sessions** | 481 | 30.2 | 1.6 | 6.7 | 33.6 | 20.8 | 8/10 |  | 30.2 | 41.6 | -39.5 | 40.2 |
| NE40 | two sellers | 192 | 25.8 | 0.9 | 6.6 | 53.0 | -60.5 | 5/10 |  | 25.8 | 48.9 | -83.0 | -118.3 |
| NE40 | no buyback in 60 sessions (control) | 8,024 | 14.8 | 1.6 | 6.9 | 11.7 | 19.6 | 8/10 |  | 14.8 | 13.6 | 15.7 | 21.9 |
| NE65 | **main: score over 10 bp, open to next close** | 39,250 | 24.0 | 9.8 | 4.0 | 31.5 | 14.8 | 10/10 | 22.7 | 25.2 | 18.7 | 23.1 | 39.7 |
| NE65 | to the close | 39,251 | 16.4 | 9.9 | 3.8 | 23.1 | 8.1 | 10/10 | 15.2 | 17.7 | 11.8 | 13.6 | 33.4 |
| NE65 | records shuffled between brokers (control) | 45,875 | 9.5 | 4.2 | 4.0 | 12.0 | 6.2 | 9/10 | 8.4 | 10.4 | 9.1 | 2.7 | 20.2 |
| NE65 | target changes over 10% only | 8,546 | 29.7 | 5.0 | 4.5 | 49.3 | 21.2 | 10/10 | 25.3 | 33.2 | 20.5 | 48.9 | 33.2 |
| NE65 | rating changes only (the kind behind EV122) | 31,197 | 23.2 | 9.4 | 4.1 | 30.2 | 12.0 | 10/10 | 22.8 | 23.6 | 18.9 | 17.8 | 41.8 |
| NE65 | no results in the last two sessions | 30,830 | 21.8 | 8.4 | 4.1 | 28.2 | 13.5 | 10/10 | 17.7 | 25.8 | 18.0 | 18.7 | 38.4 |
| NE65 | target changes over 15% without a rating change | 5,241 | 35.5 | 4.8 | 4.7 | 59.6 | 25.1 | 9/10 | 26.1 | 42.2 | 17.2 | 65.2 | 53.7 |
| NE65 | ranks 1001-2000 | 9,894 | 39.7 | 7.0 | 4.7 | 54.7 | 21.2 | 10/10 | 42.0 | 37.4 |  |  | 39.7 |

## F213 Events that still stand at 09:25

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LK71 | in the session, over 12 quarters (control) | 1,763 | 5.1 | 0.6 | 5.4 | 4.4 | 7.2 | 6/10 | 5.1 |  | 11.8 | 6.8 | -2.4 |
| LK71 | **main: overnight financing, under 4 quarters of cash, long 3 sessions** | 461 | -50.3 | -1.1 | 5.2 | -19.4 | -67.8 | 3/10 | -50.3 |  | -53.0 | -106.1 | 20.0 |
| LK71 | over 12 quarters of cash (control) | 10,393 | -7.0 | -0.9 | 5.2 | 2.4 | -16.3 | 4/10 | -7.0 |  | -4.3 | -17.6 | 2.7 |
| LK71 | purchase paid in shares | 15 | -438.5 | -1.1 | 5.1 | -249.7 | -653.7 | 2/10 | -438.5 |  | -664.2 | -722.1 | -37.3 |
| LK71 | filed in the session, closing auction, 3 sessions | 41 | -101.2 | -1.2 | 5.4 | -287.2 | 63.0 | 4/10 | -101.2 |  | -175.5 | 23.9 | -146.7 |
| LK71 | debt only | 302 | -59.9 | -1.2 | 5.2 | 6.8 | -88.1 | 5/10 | -59.9 |  | -55.6 | -82.1 | -34.7 |
| NE42 | shrunk below half, same side, to the close (control) | 508 | -13.4 | -0.9 | 4.8 | -41.8 | 30.4 | 5/10 | -56.2 | 29.3 | -3.2 | -16.4 | -24.8 |
| NE42 | shrunk below half, same side (control) | 508 | 8.0 | 0.8 | 11.5 | -3.1 | 25.3 | 6/10 | -25.3 | 41.1 | -4.3 | 12.5 | 20.9 |
| NE42 | half held and over 1% of a day traded | 1,704 | 12.9 | 1.5 | 13.5 | 4.6 | 27.4 | 6/10 | -2.4 | 27.7 | 10.0 | 9.2 | 18.7 |
| NE42 | nine tenths held | 1,276 | 26.0 | 2.6 | 13.5 | 11.1 | 53.1 | 7/10 | 9.4 | 41.5 | 30.3 | 15.1 | 30.6 |
| NE42 | to the close | 1,830 | 34.0 | 2.9 | 4.6 | 29.4 | 41.5 | 7/10 | -2.9 | 70.7 | -1.0 | 32.8 | 70.9 |
| NE42 | **main: other evening news, half the move held at 09:25, to 10:00** | 1,830 | 12.9 | 1.6 | 13.3 | 6.6 | 24.2 | 7/10 | -3.8 | 29.6 | 8.8 | 7.2 | 21.6 |
| NE43 | same without news (control) | 1,995 | 12.7 | 1.9 | 4.7 | 7.1 | 16.3 | 7/10 | 11.8 | 14.3 | -4.5 | 34.0 | 16.9 |
| NE43 | on more dollars than the evening, with the morning | 359 | 10.4 | 0.5 | 4.8 | 44.9 | -73.4 | 4/10 | 7.2 | 15.8 | 72.7 | 30.6 | -60.5 |
| NE43 | to 10:30 | 2,216 | 2.9 | 0.3 | 10.9 | -7.6 | 13.7 | 6/10 | 3.4 | 2.5 | -4.7 | -1.1 | 16.7 |
| NE43 | **main: morning undoes part of the evening on few dollars, open to close** | 2,216 | -10.1 | -0.9 | 4.5 | -25.0 | 5.9 | 3/10 | -17.1 | -3.2 | -15.1 | -22.6 | 8.8 |
| NE44 | limit-on-open that far away, to 09:50 | 11,782 | -10.7 | -3.3 | 15.0 | -14.7 | -4.9 | 2/10 | -21.7 | 3.2 | -6.3 | -21.2 | -7.7 |
| NE44 | under 0.05% traded (control) | 13,541 | -0.5 | -0.4 | 19.0 | -0.9 | 0.2 | 4/10 | 0.9 | -2.1 | 0.1 | -1.1 | -1.7 |
| NE44 | ranks 1-500 | 5,978 | -3.7 | -1.7 | 13.6 | -4.4 | -2.7 | 3/10 | -13.4 | 8.5 | -3.7 |  |  |
| NE44 | to 10:15 | 14,954 | -6.9 | -2.6 | 23.7 | -9.0 | -3.9 | 2/10 | -17.9 | 8.1 | -10.7 | -11.4 | 1.1 |
| NE44 | **main: auction away from a busy last quarter hour, back by 09:50** | 14,954 | -5.3 | -2.5 | 27.4 | -7.8 | -1.8 | 3/10 | -15.0 | 7.8 | -3.7 | -13.0 | -1.6 |
| NE45 | **main: news under the closing bell, side of the kind, next open to close** | 80 | 29.3 | 0.9 | 4.8 | 14.6 | 63.6 | 6/10 | 12.7 | 56.1 | 2.1 | 94.8 | -18.3 |
| NE45 | news at 14:00-14:15, side of its first move (control) | 314 | 7.5 | 0.5 | 4.8 | 6.6 | 17.3 | 6/10 | 11.6 | 2.2 | -9.2 | 23.3 | 38.5 |
| NE45 | side of the move to the close | 447 | -21.5 | -1.4 | 4.8 | -5.6 | -53.6 | 3/10 | -26.8 | -15.2 | -23.7 | -20.3 | -16.9 |

## F214 Quiet and unusual filings

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FT8 | bad phrases only, overnight, open to close | 1,019 | 30.7 | 1.8 | 4.8 | 25.8 | 33.6 | 8/10 |  | 30.7 | 15.3 | 33.7 | 54.8 |
| FT8 | first use, move against the phrase in the pre-market, open to close | 276 | 31.2 | 1.3 | 4.8 | 26.5 | 39.8 | 7/10 | -1.6 | 62.8 | 18.7 | 88.0 | -17.8 |
| FT8 | **main: first use, overnight, by the phrase's sign, open to close** | 1,997 | 13.5 | 1.4 | 4.7 | 7.4 | 19.7 | 6/10 | -2.3 | 30.7 | 4.2 | 13.9 | 30.7 |
| FT8 | bad phrases, later uses (control), overnight, open to close | 943 | 3.5 | 0.3 | 4.8 | 22.0 | -16.1 | 5/10 |  | 3.5 | -26.2 | 1.1 | 63.2 |
| FT8 | first use in a results filing, open to close | 0 |  |  |  |  |  | 0/0 |  |  |  |  |  |
| FT8 | first use, overnight, 3 sessions | 1,996 | 13.7 | 0.6 | 5.4 | 19.8 | 5.1 | 7/10 | -5.6 | 34.7 | -17.0 | 26.1 | 56.4 |
| FT8 | good phrases only, overnight, open to close | 978 | -2.3 | -0.2 | 4.8 | -6.8 | 3.4 | 5/10 | -2.3 |  | -5.5 | -5.7 | 8.0 |
| FT8 | first use, no story, overnight, open to close | 915 | 21.2 | 1.8 | 4.8 | 9.5 | 34.4 | 6/10 | 6.7 | 32.7 | 4.9 | 25.8 | 45.4 |
| FT8 | later uses in the session (control), next close | 378 | 27.6 | 1.8 | 10.2 | 25.0 | 25.5 | 7/10 | 35.6 | 11.1 | 14.5 | 21.6 | 53.9 |
| FT8 | first use in the session, after 5 minutes, next close | 209 | 2.9 | 0.2 | 10.4 | 2.4 | -0.8 | 4/10 | -12.2 | 24.8 | 16.4 | -6.9 | -13.4 |
| FT8 | later uses (control), open to close | 2,485 | 1.6 | 0.2 | 4.7 | 7.4 | -6.5 | 4/10 | 0.5 | 3.5 | -16.7 | 1.2 | 37.1 |
| FT9 | in the session, after 5 minutes, next close | 211 | 29.4 | 1.3 | 9.9 | 42.7 | -18.2 | 8/10 | 29.4 |  | 12.2 | 18.8 | 65.6 |
| FT9 | year's range raised in a results release (control), overnight, next close | 6,014 | -17.9 | -2.1 | 5.0 | -7.9 | -29.7 | 3/10 | -17.9 |  | -15.0 | -38.4 | -0.6 |
| FT9 | **main: raised or kept, no guidance story, overnight, next close** | 1,396 | 0.7 | 0.1 | 5.0 | 11.0 | -15.7 | 4/10 | 0.7 |  | -5.0 | 12.4 | 1.1 |
| FT9 | cut, no guidance story, short, any hour, next close | 234 | -29.1 | -0.4 | 19.1 | 96.4 | -113.8 | 5/10 |  | -29.1 | 71.7 | -208.1 | 19.5 |
| FT9 | raised in results filings (control), overnight, next close | 1 | -100.7 |  | 4.9 | -100.7 |  | 0/10 | -100.7 |  |  | -100.7 |  |
| FT9 | raised or kept, overnight, 3 sessions | 1,396 | -2.6 | -0.2 | 5.4 | 9.5 | -23.0 | 4/10 | -2.6 |  | -4.2 | 0.5 | -2.4 |
| FT9 | kept only, any hour, next close | 892 | 13.8 | 1.3 | 13.0 | 12.5 | 17.4 | 7/10 | 13.8 |  | 14.6 | 23.3 | 1.9 |
| FT9 | raised only, any hour, next close | 706 | -18.4 | -1.2 | 15.0 | 6.3 | -56.6 | 2/10 | -18.4 |  | -24.9 | -14.5 | -13.0 |
| NE19 | rare and bad by type, short whatever the move, next close | 738 | 28.8 | 1.4 | 18.5 | -8.1 | 71.0 | 6/10 |  | 28.8 | 23.4 | 74.1 | 5.9 |
| NE19 | ordinary half, overnight (control), open to close | 4,883 | 6.7 | 1.4 | 4.6 | 7.9 | 5.2 | 8/10 | 4.7 | 9.1 | -3.9 | 18.2 | 13.9 |
| NE19 | **main: rarest 2% in the session, no story, next close** | 173 | 4.3 | 0.3 | 8.9 | -10.3 | 36.7 | 6/10 | 8.4 | -0.5 | 10.6 | -10.6 | 14.7 |
| NE19 | ordinary half (control), next close | 8,409 | 1.1 | 0.4 | 9.4 | -0.7 | 4.8 | 6/10 | 0.4 | 2.0 | 1.7 | -1.1 | 3.6 |
| NE19 | 80th to 98th percentile, next close | 1,561 | -0.4 | -0.0 | 9.7 | 11.8 | -25.3 | 4/10 | -2.7 | 2.3 | -11.3 | 21.2 | -7.8 |
| NE19 | rarest 2%, same close | 173 | -1.5 | -0.2 | 8.7 | -5.3 | -0.1 | 5/10 | 5.0 | -8.9 | -7.8 | -2.6 | 14.2 |
| NE19 | rarest 2%, with a story, next close | 27 | -19.3 | -0.3 | 10.7 | -102.2 | 204.7 | 2/10 | 27.9 | -63.0 | -120.2 | 53.5 | 159.1 |
| NE19 | rarest 2%, overnight, open to close | 173 | -12.4 | -0.5 | 4.8 | -2.3 | -16.0 | 5/10 | -6.0 | -21.5 | -68.2 | 22.0 | 32.7 |
| NE20 | 20:00-22:00 before a weekend or holiday, open to close | 65 | 49.7 | 0.7 | 4.8 | 30.9 | 75.7 | 6/10 | 66.4 | 27.7 | 133.0 | -110.4 | -32.9 |
| NE20 | 20:00-22:00, next close | 689 | 10.9 | 0.4 | 5.0 | 60.0 | -52.4 | 6/10 | 1.7 | 23.8 | -18.2 | 33.4 | 46.3 |
| NE20 | accepted 17:30-20:00, open to close | 1,423 | 4.4 | 0.4 | 4.7 | 13.4 | -9.7 | 6/10 | -1.6 | 11.6 | 2.1 | 6.8 | 7.6 |
| NE20 | accepted 16:00-17:00 (control), open to close | 8,569 | 1.8 | 0.4 | 4.4 | -6.3 | 10.3 | 6/10 | -8.0 | 12.9 | -2.2 | -9.0 | 30.3 |
| NE20 | **main: accepted 20:00-22:00, with the pre-market move, open to close** | 689 | 23.0 | 1.0 | 4.8 | 39.3 | 2.5 | 7/10 | 24.0 | 21.6 | 18.2 | 17.2 | 39.2 |
| NE20 | bad items and late notices after 17:30, short, open to close | 243 | 66.7 | 1.8 | 4.8 | 84.1 | 31.7 | 6/10 |  | 66.7 | 38.5 | 31.4 | 110.7 |
| NE21 | silent, quiet fifth (control), open to close | 1,454 | -3.0 | -0.4 | 4.7 | -8.8 | 3.4 | 3/10 | -7.1 | 1.4 | -13.6 | 11.3 | 13.5 |
| NE21 | **main: silent, crowded fifth, next close** | 940 | 2.4 | 0.2 | 4.9 | -2.2 | 6.1 | 7/10 | 8.8 | -4.6 | -14.2 | 58.5 | -32.1 |
| NE21 | silent, crowded, ranks 1001-2000, next close | 237 | -32.1 | -0.6 | 5.0 | 19.4 | -63.6 | 4/10 | -26.6 | -38.5 |  |  | -32.1 |
| NE21 | silent, quiet fifth (control), next close | 1,452 | -1.7 | -0.2 | 4.9 | -7.3 | 4.9 | 5/10 | -0.3 | -3.3 | -18.1 | 18.3 | 27.1 |
| NE21 | silent, crowded, open to close | 940 | 4.4 | 0.5 | 4.7 | 8.6 | -0.2 | 6/10 | 9.4 | -1.0 | -4.1 | 48.6 | -45.8 |
| NE23 | burns cash, 5 sessions | 122 | 3.2 | 0.0 | 5.9 | 131.6 | -120.5 | 6/10 |  | 3.2 | -6.5 | 36.3 | 7.3 |
| NE23 | **main: housekeeping, burns cash, short 10 sessions** | 122 | -36.3 | -0.5 | 7.0 | 42.9 | -123.2 | 6/10 |  | -36.3 | -29.5 | -113.5 | 39.9 |
| NE23 | positive cash flow (control), 10 sessions | 1,574 | -3.1 | -0.2 | 7.1 | -9.5 | 5.3 | 3/10 |  | -3.1 | 6.3 | 47.8 | -161.9 |
| NE23 | any cash flow, 10 sessions | 1,718 | -4.0 | -0.2 | 7.1 | -7.2 | -2.9 | 4/10 |  | -4.0 | 6.7 | 29.8 | -142.3 |
| NE23 | any cash flow, up 20% in 60 sessions, 10 sessions | 142 | -113.5 | -1.3 | 7.5 | -11.7 | -175.3 | 4/10 |  | -113.5 | -69.3 | -239.1 | 17.1 |
| NE24 | no headline, every rank, 5 sessions | 3,047 | 8.0 | 1.1 | 5.9 | 14.3 | 0.2 | 5/10 |  | 8.0 | 4.8 | 11.3 | 125.2 |
| NE24 | no headline, phase 3, 5 sessions | 184 | -94.6 | -1.4 | 6.8 | -222.2 | -43.7 | 3/10 |  | -94.6 |  | -67.1 | -140.3 |
| NE24 | no headline, 10 sessions | 436 | 76.3 | 1.2 | 9.5 | 36.4 | 87.8 | 5/10 |  | 76.3 |  | 30.6 | 163.6 |
| NE24 | posted after headlines (control), 5 sessions | 351 | 70.1 | 1.1 | 7.5 | 118.1 | 47.3 | 6/10 |  | 70.1 |  | 59.3 | 91.7 |
| NE24 | **main: posted, no headline on the drug, ranks 501-2000, short 5 sessions** | 439 | 50.4 | 0.9 | 7.1 | 29.9 | 56.8 | 6/10 |  | 50.4 |  | 11.3 | 125.2 |
| NE24 | no headline, open to close | 440 | -11.4 | -0.6 | 4.8 | -20.8 | -11.4 | 5/10 |  | -11.4 |  | -10.7 | -12.7 |
| NE61 | unread and rarer than most, close to close | 1,463 | -8.7 | -1.5 | 4.9 | -4.8 | -15.9 | 2/10 | -10.8 | -6.2 | -1.4 | -6.7 | -13.5 |
| NE61 | **main: unread 8-K, over 1.5 units, close to close** | 1,281 | -4.8 | -0.8 | 4.9 | -0.9 | -13.2 | 3/10 | -7.1 | -2.2 | 4.6 | 1.2 | -13.6 |
| NE61 | with a story (control), close to close | 1,196 | 11.0 | 1.1 | 4.9 | 12.4 | 7.7 | 7/10 | 0.1 | 25.4 | 5.0 | -1.6 | 25.7 |
| NE61 | unread, whole day's move, close to close | 688 | 8.6 | 1.0 | 5.0 | 15.8 | -6.4 | 7/10 | 7.1 | 10.4 | 6.0 | 10.4 | 8.5 |
| NE61 | unread, 3 sessions | 1,281 | -7.7 | -0.7 | 5.4 | 2.4 | -28.8 | 4/10 | -25.1 | 12.4 | -13.1 | 15.4 | -20.2 |
| NE62 | overnight, large reaction (control), 3 sessions | 7 | -83.9 | -0.4 | 5.4 | 71.2 | -206.9 | 2/10 | -27.1 | -272.9 |  | -341.2 | 2.6 |
| NE62 | in the session, small reaction, from the close, 3 sessions | 9 | 194.1 | 1.3 | 5.2 | 220.1 | -33.0 | 2/10 | 262.6 | 12.6 | 451.9 | -66.9 | 194.6 |
| NE62 | **main: overnight, small reaction, from the open, 3 sessions** | 62 | -147.2 | -1.5 | 5.5 | -297.1 | 28.4 | 2/10 | -32.8 | -234.3 | 5.5 | 1.1 | -370.9 |
| NE62 | overnight, small reaction, ranks 1001-2000, 3 sessions | 42 | -370.9 | -1.9 | 5.5 | -485.9 | -21.7 | 1/10 | -22.4 | -614.7 |  |  | -370.9 |
| NE62 | overnight, small reaction, 10 sessions | 62 | -226.0 | -1.7 | 7.0 | -409.3 | -159.5 | 2/10 | -103.4 | -319.4 | -24.7 | -45.7 | -508.1 |

## F215 Shares handed out by funds

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CF6 | **main: 10% owner, over 0.5% of the company, short 5 sessions** | 429 | 35.2 | 0.7 | 5.9 | 65.3 | -16.6 | 6/10 |  | 35.2 | -13.8 | 31.4 | 151.4 |
| CF6 | filed in the session, from 3 minutes after, 5 sessions | 29 | 3.1 | 0.0 | 14.0 | -67.3 | 197.5 | 5/10 |  | 3.1 | 85.4 | 56.2 | -72.0 |
| CF6 | bought 10 sessions later, 5 sessions | 426 | -9.5 | -0.2 | 5.6 | 43.9 | -49.9 | 5/10 | -9.5 |  | 9.0 | -11.6 | -52.5 |
| CF7 | first large sale only | 1,067 | -6.7 | -0.2 | 6.0 | 1.2 | -16.3 | 5/10 |  | -6.7 | 7.6 | -37.6 | 34.0 |
| CF7 | second sale, under 1% left (control) | 78 | -11.0 | -0.3 | 6.2 | -75.5 | -1.3 | 4/10 |  | -11.0 | -11.0 | 117.7 | -364.1 |
| CF7 | **main: second large sale in two weeks, short 5 sessions** | 263 | 56.5 | 1.9 | 5.6 | 69.7 | 49.7 | 6/10 |  | 56.5 | 52.3 | 96.5 | 154.8 |
| CF8 | over half the stake left (control) | 3,645 | -19.6 | -1.3 | 5.6 | -38.8 | -0.4 | 2/10 | -19.6 |  | -21.6 | -0.5 | -38.1 |
| CF8 | **main: the seller is gone, long 5 sessions** | 1,588 | 32.8 | 1.3 | 5.6 | 34.5 | 38.0 | 7/10 | 32.8 |  | 30.7 | 12.7 | 61.3 |
| CF8 | 10 sessions | 1,586 | 83.0 | 2.1 | 6.6 | 94.0 | 81.7 | 8/10 | 83.0 |  | 107.7 | 41.1 | 82.6 |
| CF8 | stock down over 5% in 60 sessions | 388 | 24.6 | 0.5 | 5.6 | 7.5 | 25.8 | 6/10 | 24.6 |  | 47.7 | -57.8 | 127.8 |
| CF9 | sellers have under 1% left (control) | 105 | -59.4 | -1.0 | 6.7 | -2.2 | -134.9 | 4/10 |  | -59.4 | 12.7 | -75.8 | -66.2 |
| CF9 | **main: 60 days after a secondary, short from 3 sessions before to 5 after** | 378 | -37.1 | -1.0 | 7.0 | -31.6 | -50.3 | 5/10 |  | -37.1 | -43.5 | -75.6 | -0.4 |
| CF9 | price above the deal's | 252 | -42.4 | -1.1 | 6.9 | -60.1 | -18.4 | 4/10 |  | -42.4 | -2.5 | -117.0 | 5.2 |
| NE28 | any transfer without a price | 972 | 54.5 | 2.2 | 6.0 | 62.1 | 38.2 | 7/10 |  | 54.5 | 33.9 | 74.0 | 63.3 |
| NE28 | transfer without such words (control) | 233 | 105.7 | 2.9 | 6.1 | 112.3 | 105.1 | 9/10 |  | 105.7 | 155.3 | 95.3 | 45.4 |
| NE28 | after a rise of 30% in 120 sessions | 173 | -0.4 | -0.0 | 6.1 | 85.7 | -57.2 | 6/10 |  | -0.4 | -54.1 | -6.1 | 154.8 |
| NE28 | over two days' volume | 357 | 57.7 | 1.6 | 6.0 | 68.0 | 37.1 | 8/10 |  | 57.7 | -29.9 | 131.7 | 67.9 |
| NE28 | to the next close | 742 | 13.8 | 0.8 | 5.1 | 32.4 | -9.6 | 5/10 |  | 13.8 | -2.2 | 21.3 | 29.4 |
| NE28 | **main: distribution over half a day's volume, short 5 sessions** | 742 | 40.0 | 1.3 | 5.9 | 47.7 | 21.1 | 7/10 |  | 40.0 | -0.0 | 68.0 | 68.6 |
| NE34 | from over 15% | 302 | -43.3 | -0.5 | 6.6 | 60.5 | -71.2 | 7/10 | -43.3 |  | -239.3 | 122.4 | -20.2 |
| NE34 | 5 sessions | 698 | -32.1 | -0.7 | 5.6 | 17.8 | -49.1 | 6/10 | -32.1 |  | -151.8 | 6.8 | 101.6 |
| NE34 | over 10% left, short 10 sessions (control) | 2,143 | 33.8 | 1.2 | 7.3 | 13.6 | 46.8 | 6/10 |  | 33.8 | 63.3 | -3.5 | 36.2 |
| NE34 | **main: from over 10% to under 2%, long 10 sessions** | 697 | 14.9 | 0.3 | 6.6 | 75.5 | -17.0 | 8/10 | 14.9 |  | -95.3 | 52.5 | 135.6 |

## F216 New shares: offerings, convertibles, resale

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CF10 | **main: under the offer price at 10:00, short to the close** | 251 | 3.7 | 0.2 | 14.0 | 6.1 | 3.4 | 6/10 |  | 3.7 | -0.5 | -6.6 | 19.1 |
| CF10 | under it at 10:00, 3 sessions | 251 | -28.9 | -1.0 | 14.7 | -35.2 | -20.3 | 2/10 |  | -28.9 | 13.3 | -68.0 | -32.6 |
| CF10 | not under at 10:00, under at 12:00 | 39 | 34.5 | 1.4 | 12.5 | 9.1 | 82.0 | 6/10 |  | 34.5 | -2.8 | 11.4 | 75.6 |
| CF10 | over it by 1% at 10:00, long to the next close | 507 | -20.5 | -1.2 | 14.0 | -9.2 | -40.4 | 3/10 | -20.5 |  | -30.3 | 16.7 | -49.7 |
| CF10 | over it by 1% at 10:00, short to the close (control) | 488 | 12.5 | 1.2 | 13.4 | 9.4 | 20.9 | 7/10 |  | 12.5 | 18.6 | -23.4 | 47.0 |
| CF10 | under it 10 sessions later (control) | 354 | 12.0 | 1.0 | 12.8 | 2.3 | 25.9 | 5/10 |  | 12.0 | -9.7 | 36.1 | 8.1 |
| CF11 | **main: launch public before the open, short open to close** | 865 | 47.4 | 3.3 | 4.8 | 22.6 | 97.0 | 9/10 |  | 47.4 | 3.1 | 72.3 | 102.4 |
| CF11 | launch in a title only | 159 | 107.0 | 3.2 | 4.8 | 45.7 | 219.7 | 8/10 |  | 107.0 | 12.4 | 103.7 | 297.9 |
| CF11 | launch, down over 3% before the open | 104 | 232.3 | 3.9 | 4.8 | 220.5 | 237.2 | 8/10 |  | 232.3 | 88.9 | 185.1 | 348.0 |
| CF11 | launch, down over 3%, without results | 100 | 240.2 | 4.0 | 4.8 | 217.9 | 252.4 | 8/10 |  | 240.2 | 118.9 | 228.4 | 313.6 |
| CF11 | from the launch day's close, long 3 sessions | 881 | 18.4 | 1.2 | 5.4 | 12.2 | 35.6 | 6/10 | 18.4 |  | -8.0 | 43.1 | 23.0 |
| CF11 | pricing public before the open, short open to close | 176 | -21.6 | -0.8 | 4.8 | 7.4 | -52.3 | 6/10 |  | -21.6 | -36.7 | -35.2 | 19.2 |
| CF11 | straight notes, long 3 sessions (control) | 383 | -12.5 | -0.7 | 5.4 | -12.2 | -10.4 | 5/10 | -12.5 |  | 3.8 | -35.3 | -18.1 |
| CF11 | straight notes, short open to close (control) | 383 | 0.5 | 0.0 | 4.8 | -9.1 | 76.5 | 6/10 |  | 0.5 | 1.6 | 2.3 | -10.5 |
| CF11 | from the pricing day's close, long 3 sessions | 219 | 91.4 | 2.6 | 5.4 | 42.4 | 133.6 | 6/10 | 91.4 |  | 54.9 | 166.1 | 60.8 |
| CF11 | other names down over 3% with a filing or story, no results (control) | 5,028 | 54.2 | 5.9 | 4.8 | 46.1 | 67.0 | 9/10 |  | 54.2 | 41.7 | 60.4 | 63.4 |
| CF11 | launch, without results | 854 | 51.0 | 3.5 | 4.8 | 22.7 | 110.7 | 9/10 |  | 51.0 | 5.7 | 81.3 | 101.7 |
| CF11 | launch, not down 3% before the open | 761 | 15.4 | 1.2 | 4.8 | 4.4 | 42.5 | 5/10 |  | 15.4 | -3.6 | 50.1 | 8.5 |
| CF11b | without a rating change | 4,529 | 50.3 | 5.2 | 4.8 | 36.4 | 71.9 | 9/10 |  | 50.3 | 37.7 | 52.2 | 63.7 |
| CF11b | up over 3% with a filing or story, long (control) | 8,794 | -12.1 | -1.6 | 4.8 | -15.2 | -7.5 | 1/10 | -12.1 |  | -28.0 | -2.6 | -4.0 |
| CF11b | no filing or story (control) | 16,515 | -1.1 | -0.1 | 4.8 | 15.8 | -12.8 | 8/10 |  | -1.1 | -14.9 | -4.1 | 21.4 |
| CF11b | **main: down over 3% with a filing or story, short open to close** | 5,105 | 57.5 | 6.3 | 4.8 | 48.4 | 71.9 | 9/10 |  | 57.5 | 43.4 | 64.1 | 68.2 |
| CF11b | open to 10:00 | 5,105 | 29.0 | 4.9 | 13.7 | 21.4 | 41.0 | 10/10 |  | 29.0 | 16.0 | 24.8 | 48.8 |
| CF11b | from 10:00 to the close | 3,129 | 4.6 | 0.8 | 12.6 | 4.8 | 4.5 | 7/10 |  | 4.6 | 14.7 | 7.5 | -14.8 |
| CF11b | with a rating change | 576 | 107.3 | 4.1 | 4.8 | 123.8 | 71.5 | 8/10 |  | 107.3 | 80.5 | 157.9 | 97.5 |
| CF11b | ranks 1-1000 | 2,997 | 52.6 | 5.3 | 4.8 | 47.5 | 61.0 | 9/10 |  | 52.6 | 43.4 | 64.1 |  |
| CF11b | down 3 to 6% | 2,741 | 30.2 | 3.2 | 4.8 | 22.9 | 40.8 | 9/10 |  | 30.2 | 27.0 | 29.7 | 37.1 |
| CF12 | programmes over 1% of the company | 692 | -2.5 | -0.4 | 8.4 | 16.1 | -22.9 | 5/10 | -2.5 |  | -3.7 | -6.6 | 13.6 |
| CF12 | sessions 45 to 2 before the filing (control) | 1,308 | 3.6 | 1.0 | 8.4 | -2.6 | 12.0 | 6/10 | 3.6 |  | 1.4 | 4.9 | 7.9 |
| CF12 | programme ended: short 5 sessions | 95 | 22.8 | 0.7 | 5.7 | 61.7 | -37.3 | 7/10 |  | 22.8 | 7.9 | 30.6 | 52.2 |
| CF12 | ranks 1-300 | 231 | 1.2 | 0.2 | 6.6 | 5.8 | -3.7 | 7/10 | 1.2 |  | 1.2 |  |  |
| CF12 | **main: down 1 sigma at 11:00 during a programme, to the close** | 900 | 0.2 | 0.1 | 8.3 | 14.3 | -16.9 | 5/10 | 0.2 |  | 1.8 | -6.0 | 11.9 |
| CF27 | the same without a placement (control) | 0 |  |  |  |  |  | 0/0 |  |  |  |  |  |
| CF27 | **main: first 424B3 within 10 sessions of the notice, after a placement, 5 sessions** | 0 |  |  |  |  |  | 0/0 |  |  |  |  |  |
| NE30 | **main: notice after a private placement, short 5 sessions** | 265 | 109.9 | 1.8 | 6.5 | 149.7 | 80.0 | 6/10 |  | 109.9 | 114.2 | 18.6 | 183.8 |
| NE30 | notice without a placement (control) | 1,957 | 8.2 | 0.6 | 5.8 | 14.7 | -5.3 | 6/10 |  | 8.2 | 5.5 | 16.5 | 3.4 |
| NE30 | open to close | 267 | 24.7 | 0.9 | 4.8 | 49.6 | 6.6 | 6/10 |  | 24.7 | 42.6 | -5.1 | 16.4 |
| NE30 | notice without a placement, 15 sessions (control) | 1,949 | 22.5 | 0.8 | 8.4 | 24.4 | 10.1 | 5/10 |  | 22.5 | -6.6 | 42.8 | 59.6 |
| NE30 | placement, 40 sessions after the notice, 15 sessions (control) | 301 | -59.0 | -0.6 | 10.7 | -26.5 | -63.5 | 5/10 |  | -59.0 | -137.6 | 160.5 | -126.3 |
| NE30 | 15 sessions | 264 | 337.8 | 3.2 | 10.9 | 310.9 | 294.8 | 8/10 |  | 337.8 | 438.3 | 422.6 | 69.6 |
| NE30 | ranks 1001-2000 excluded | 113 | 83.9 | 1.2 | 6.5 | 87.9 | 76.7 | 7/10 |  | 83.9 | 114.2 | 18.6 |  |
| NE41 | ranks 1001-2000 | 316 | -46.3 | -0.7 | 7.8 | -21.3 | -73.4 | 4/10 |  | -46.3 |  |  | -46.3 |
| NE41 | shelf, cash for 8 quarters (control) | 3,281 | 12.3 | 0.6 | 6.8 | -13.3 | 36.3 | 7/10 |  | 12.3 | 56.3 | 30.1 | -15.4 |
| NE41 | **main: up 10% with news, unused shelf, cash under 4 quarters, short 5 sessions** | 461 | -31.2 | -0.5 | 7.6 | -53.0 | -13.5 | 6/10 |  | -31.2 | 174.8 | -94.9 | -46.3 |
| NE41 | to the next open | 461 | -18.9 | -1.0 | 5.3 | -17.8 | -19.6 | 4/10 |  | -18.9 | -172.2 | -10.4 | 5.5 |
| NE41 | from the second day's close | 432 | -29.1 | -0.5 | 7.3 | -74.5 | 13.6 | 6/10 |  | -29.1 | 5.9 | 7.1 | -61.2 |
| NE41 | no shelf (control) | 85 | -138.9 | -1.0 | 8.1 | -288.8 | -33.5 | 5/10 |  | -138.9 | -26.4 | -79.1 | -167.9 |
| NE57 | holders sell (424B7), short (control) | 146 | 4.5 | 0.2 | 4.8 | 23.1 | -16.0 | 7/10 |  | 4.5 | -117.3 | 12.2 | 50.1 |
| NE57 | **main: gap under -3%, not a holder's sale, short open to close** | 1,078 | 38.5 | 2.6 | 4.8 | 9.0 | 67.2 | 6/10 |  | 38.5 | 23.7 | 36.4 | 47.9 |
| NE57 | 5 sessions | 1,078 | 60.3 | 2.0 | 6.4 | 22.6 | 97.2 | 6/10 |  | 60.3 | 63.0 | 71.9 | 51.6 |
| NE57 | gap under -6% | 374 | 80.9 | 3.0 | 4.8 | 43.1 | 107.1 | 9/10 |  | 80.9 | 33.3 | 117.3 | 84.2 |
| NE57 | from 10:00 to the close | 869 | 15.3 | 1.3 | 16.3 | 1.9 | 29.9 | 6/10 |  | 15.3 | 24.6 | 19.5 | 8.1 |

## F217 Sellers with a date

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CF13 | target held by the acquirer's own holders (control) | 15 | 44.1 | 0.6 | 6.2 | -46.0 | 118.4 | 4/10 |  | 44.1 | 15.5 | 216.0 |  |
| CF13 | every stock deal, short 10 sessions | 205 | 47.7 | 1.6 | 7.2 | 38.7 | 69.4 | 7/10 |  | 47.7 | 46.2 | 94.1 | -111.4 |
| CF13 | every stock deal, short 1 session | 205 | 27.6 | 2.1 | 5.0 | 20.7 | 44.2 | 9/10 |  | 27.6 | 27.7 | 17.9 | 64.1 |
| CF13 | **main: stock deals, target held by managers without the acquirer, short 3 sessions** | 2 | 3.2 | 0.0 | 5.2 | 3.2 |  | 1/10 |  | 3.2 | 3.2 |  |  |
| CF14 | **main: the target's text peers, cash deals over $1bn** | 2,071 | -8.3 | -0.7 | 5.2 | -14.5 | 4.0 | 4/10 | -8.3 |  | -9.1 | -17.9 | 8.3 |
| CF14 | text peers, stock deals (control) | 1,380 | -18.6 | -0.9 | 5.2 | -28.3 | -9.0 | 5/10 | -18.6 |  | -28.5 | -2.9 | -11.5 |
| CF16 | **main: after SPY -1.5%, fund-held names short, open to 11:00** | 74,651 | -3.1 | -0.9 | 8.9 | -3.9 | -2.9 | 3/10 | -11.2 | 6.3 | -0.3 | -5.9 | -4.1 |
| CF16 | to the close | 74,651 | 2.8 | 0.7 | 2.4 | -4.0 | 6.3 | 3/10 | -6.7 | 13.7 | 5.4 | 1.7 | 0.1 |
| CF16 | the way back: 11:00 to the next close | 69,585 | -3.3 | -0.5 | 9.1 | 2.3 | -6.0 | 5/10 | 7.3 | -14.2 | -3.8 | -2.8 | -3.1 |
| CF16 | after two falling days | 25,975 | -5.8 | -0.8 | 9.2 | -7.3 | -5.7 | 3/10 | -9.5 | -1.5 | -2.8 | -5.8 | -10.2 |
| CF16 | retail-held names short, open to 10:30 | 80,432 | -3.6 | -1.3 | 9.1 | -1.7 | -4.7 | 3/10 | -6.1 | -1.2 | -1.9 | -7.0 | -3.0 |
| CF16 | hedge-fund names short, open to 11:00 | 74,303 | -6.4 | -1.9 | 10.2 | 0.4 | -9.9 | 2/10 | -18.3 | 4.2 | -5.5 | -7.7 | -5.8 |
| CF16 | after SPY +1.5%: funds (control) | 64,018 | 0.4 | 0.3 | 9.7 | 0.5 | 0.3 | 4/10 | -9.5 | 11.1 | 0.7 | -4.2 | 6.3 |
| CF16 | after SPY +1.5%: retail, to 10:30 (control) | 72,850 | 0.1 | 0.1 | 9.8 | 1.6 | -0.9 | 6/10 | -5.7 | 5.4 | 1.8 | -1.2 | -2.2 |
| CF17 | ranks 1-500 | 1,921 | 25.1 | 1.0 | 5.5 | 16.2 | 31.9 | 9/10 |  | 25.1 | 25.1 |  |  |
| CF17 | 9 months (control) | 8,041 | -0.8 | -0.0 | 5.5 | 4.1 | -7.4 | 5/10 |  | -0.8 | 21.8 | -26.5 | 2.5 |
| CF17 | up over 60% | 5,142 | 24.1 | 0.9 | 5.6 | 23.5 | 24.5 | 7/10 |  | 24.1 | 33.3 | 4.7 | 35.8 |
| CF17 | retail sold net a year ago | 3,160 | 27.9 | 1.3 | 5.4 | -10.7 | 59.5 | 4/10 |  | 27.9 | 48.7 | 18.6 | 9.3 |
| CF17 | retail bought net a year ago | 2,771 | 28.1 | 1.8 | 5.4 | 8.5 | 50.2 | 7/10 |  | 28.1 | 39.2 | 30.5 | 5.8 |
| CF17 | **main: up 30% since, the day after the year, 3 sessions** | 9,409 | 17.9 | 1.1 | 5.5 | 11.6 | 23.6 | 7/10 |  | 17.9 | 25.1 | 9.2 | 19.2 |
| CF17 | 15 months (control) | 10,269 | 14.3 | 1.1 | 5.5 | 7.6 | 18.0 | 6/10 |  | 14.3 | 11.6 | 35.8 | -10.7 |
| CF17 | down 20%: 5 sessions before the year, 6 sessions | 5,575 | 13.4 | 0.4 | 6.8 | 25.4 | -13.1 | 7/10 |  | 13.4 | -51.7 | 47.8 | 28.6 |
| CF17 | down 20%, 5 sessions before 9 months (control) | 5,261 | 9.0 | 0.3 | 6.9 | 29.2 | -18.5 | 7/10 |  | 9.0 | -25.5 | 96.0 | -39.2 |
| CF17 | down 20%, 5 sessions before 15 months (control) | 5,480 | 2.7 | 0.1 | 6.9 | 22.9 | -21.8 | 7/10 |  | 2.7 | -22.9 | 44.1 | -19.1 |
| CF5 | 10 sessions later, over 1% (control) | 6,743 | 1.3 | 0.1 | 5.1 | -19.6 | 20.7 | 5/10 |  | 1.3 | -9.2 | 16.0 | -0.6 |
| CF5 | reversal: from the second close, 3 sessions, over 1% | 6,505 | -8.6 | -0.8 | 5.4 | -4.4 | -12.5 | 2/10 | -8.6 |  | -1.8 | -3.7 | -13.8 |
| CF5 | same day in both previous years, over 1% | 4,233 | 4.5 | 0.4 | 5.1 | -15.8 | 24.7 | 3/10 |  | 4.5 | 8.0 | 20.5 | -17.0 |
| CF5 | every predicted day | 26,004 | -0.3 | -0.1 | 5.0 | -5.6 | 5.8 | 2/10 |  | -0.3 | -1.2 | 4.4 | -4.7 |
| CF5 | stock pay under 1% | 16,090 | -1.1 | -0.4 | 5.0 | -4.9 | 3.0 | 2/10 |  | -1.1 | -2.4 | -0.7 | 3.2 |
| CF5 | **main: predicted vest day, stock pay over 3% of value, open to next close** | 916 | -45.2 | -1.5 | 5.2 | -13.5 | -73.3 | 3/10 |  | -45.2 | -2.1 | -46.9 | -63.1 |
| CF5 | the day alone | 917 | -23.8 | -1.3 | 4.8 | 28.7 | -62.2 | 5/10 |  | -23.8 | 0.2 | -18.7 | -38.2 |
| CF5 | stock pay 1 to 3% | 5,468 | 10.2 | 1.3 | 5.1 | -9.0 | 27.8 | 6/10 |  | 10.2 | 5.7 | 27.0 | -1.9 |
| NE29 | **main: sell-to-cover days, over 1%, open to next close** | 4,454 | -14.4 | -2.1 | 5.1 | -18.2 | -10.8 | 2/10 |  | -14.4 | -9.7 | -3.5 | -38.2 |
| NE29 | withholding firms, over 1% (control) | 6,384 | 4.2 | 0.5 | 5.1 | -9.0 | 15.8 | 5/10 |  | 4.2 | 5.3 | 18.6 | -12.0 |
| NE29 | sell-to-cover, every predicted day | 13,816 | -3.1 | -0.8 | 5.1 | -6.2 | 0.8 | 4/10 |  | -3.1 | -1.3 | -1.4 | -12.4 |
| PF20 | **main: cash deals over $1bn, holders' 20 other names, 3 sessions** | 5,713 | 11.6 | 1.1 | 5.2 | 5.8 | 15.4 | 5/10 | 11.6 |  | 20.4 | 0.5 | 14.8 |
| PF20 | stock deals (control) | 3,525 | -2.0 | -0.1 | 5.2 | -1.3 | 1.3 | 4/10 | -2.0 |  | 28.6 | 2.0 | -17.5 |
| PF20 | from the third session after (cash has arrived) | 5,725 | 4.3 | 0.4 | 5.2 | 6.7 | 0.1 | 5/10 | 4.3 |  | 13.2 | -10.3 | 9.5 |
| PF20 | the first session, open to close | 5,713 | -0.4 | -0.1 | 4.8 | 13.3 | -13.5 | 5/10 | -0.4 |  | 5.8 | -0.7 | -2.2 |
| PF20 | deals over $5bn | 1,749 | 39.7 | 2.7 | 5.2 | 38.1 | 37.9 | 6/10 | 39.7 |  | 52.1 | 28.3 | 41.1 |

## F218 Forced volume in the auctions

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CF21 | normal auctions, off by 1 deviation, to the close (control) | 12,271 | 0.8 | 0.7 | 3.7 | 1.4 | -0.1 | 5/10 | -0.5 | 1.9 |  |  |  |
| CF21 | off by 2 deviations, to the close | 536 | 2.3 | 0.4 | 4.4 | 5.9 | -2.9 | 6/10 | 4.3 | 0.4 |  |  |  |
| CF21 | over 10 times normal, to the close | 831 | -7.8 | -2.2 | 4.5 | -4.6 | -13.2 | 2/10 | -4.9 | -10.4 |  |  |  |
| CF21 | to the close | 1,998 | -1.3 | -0.5 | 4.2 | -0.3 | -2.8 | 3/10 | 0.7 | -3.2 |  |  |  |
| CF21 | **main: auction over 5 times normal, off by 1 deviation, open to 10:00** | 1,998 | 0.9 | 0.6 | 4.2 | 2.6 | -1.8 | 5/10 | -1.3 | 3.0 |  |  |  |
| CF21 | large auctions at the fair price, to the close (control) | 2,019 | 1.2 | 0.6 | 4.1 | 0.6 | 2.2 | 6/10 | -0.4 | 2.7 |  |  |  |
| CF23 | auction 0.7 to 1.5 of normal, followed | 501,181 | 1.9 | 3.5 | 8.6 | 1.1 | 2.8 | 8/10 | 0.8 | 2.9 | 1.1 | 2.5 | 2.6 |
| CF23 | under 0.7, to the close | 171,014 | 3.3 | 3.8 | 3.6 | 3.7 | 2.7 | 10/10 | 2.9 | 3.6 | 3.3 | 1.8 | 5.3 |
| CF23 | that day's opening auction under 0.7, followed (control) | 229,360 | 1.5 | 2.5 | 9.5 | 1.5 | 1.7 | 8/10 | 2.0 | 1.0 | 1.6 | 1.4 | 1.6 |
| CF23 | under 0.7, ranks 1-500 | 37,832 | 3.2 | 4.2 | 6.4 | 3.5 | 2.9 | 9/10 | 2.8 | 3.5 | 3.2 | -2.8 |  |
| CF23 | **main: late move, auction under 0.7 of normal, followed to 10:30** | 171,014 | 2.3 | 3.6 | 9.1 | 2.1 | 2.8 | 9/10 | 1.2 | 3.4 | 3.2 | 0.4 | 3.2 |
| CF23 | late share of volume under 0.7 of normal, followed | 96,447 | 2.4 | 2.6 | 10.3 | 2.2 | 2.8 | 9/10 | -0.8 | 5.8 | 0.6 | 4.5 | 2.3 |
| CF23 | one score, open to 10:30 | 2,351,329 | 1.8 | 2.8 | 8.6 | 2.2 | 1.3 | 9/10 | -0.7 | 4.2 | 2.2 | 1.1 | 2.3 |
| CF23 | one score, open to close | 2,351,329 | 3.1 | 3.3 | 3.1 | 2.8 | 3.4 | 10/10 | 0.3 | 5.7 | 3.8 | 1.7 | 3.8 |
| CF23 | auction 1.5 to 4 times normal, followed | 251,371 | 0.4 | 0.5 | 8.9 | -0.4 | 1.3 | 6/10 | -1.8 | 2.7 | -0.6 | 0.9 | 1.5 |
| CF23 | that day's opening auction over 4, faded (control) | 69,041 | 1.0 | 0.5 | 9.9 | 2.4 | -1.5 | 8/10 | -3.7 | 5.2 | 2.4 | -2.4 | 2.4 |
| CF23 | auction over 4 times normal, faded to 10:30 | 65,513 | 8.1 | 5.2 | 9.2 | 6.7 | 9.9 | 10/10 | 5.5 | 10.3 | 7.4 | 6.3 | 12.2 |
| CF38 | expected under 1.1 (control), 2.5 gaps | 65,331 | 23.3 | 1.8 | 2.5 | 8.9 | 40.0 | 8/10 | 19.6 | 29.1 | 22.2 | 26.4 | 22.0 |
| CF38 | announced S&P 500 changes | 108 | -79.4 | -1.2 | 2.6 | -150.9 | 0.4 | 5/10 | -144.2 | 4.6 | -109.4 | -33.8 | 26.6 |
| CF38 | 2.5 gaps | 16,332 | 8.1 | 0.9 | 2.6 | -1.3 | 22.9 | 7/10 | -1.2 | 21.3 | -3.3 | 3.5 | 16.0 |
| CF38 | next close | 52,430 | 5.4 | 0.7 | 4.2 | 0.6 | 13.7 | 6/10 | -5.3 | 20.9 | 5.0 | 0.1 | 8.3 |
| CF38 | expected 1.3 to 2 times | 46,545 | 8.0 | 1.4 | 2.5 | 4.8 | 10.9 | 7/10 | 22.8 | -13.1 | -1.5 | 7.0 | 14.0 |
| CF38 | expected under 1.1 (control), 1.5 gaps | 327,198 | 10.6 | 2.4 | 2.5 | 5.6 | 17.2 | 8/10 | 11.6 | 9.4 | 10.9 | 10.9 | 10.2 |
| CF38 | **main: expected over 2 times normal, 1.5 gaps, next open** | 52,430 | 7.0 | 1.2 | 2.6 | 0.7 | 18.2 | 7/10 | 3.5 | 12.2 | 2.6 | 3.6 | 11.2 |
| CF38 | Russell and quarterly expiry | 24,849 | 16.0 | 2.6 | 2.7 | 14.9 | 17.4 | 9/10 | -0.7 | 35.1 | 13.6 | 11.1 | 19.5 |
| CF38 | month ends | 26,153 | -0.7 | -0.1 | 2.5 | -9.2 | 20.2 | 7/10 | 8.1 | -17.7 | -5.6 | -1.8 | 2.9 |
| CF38 | plain days, large expected auction | 1,105 | -15.3 | -1.4 | 2.5 | -16.7 | -27.0 | 2/10 | -33.2 | 4.2 | -32.4 | -12.4 | -6.2 |
| CF38 | ranks 1-1000 | 26,430 | 3.1 | 0.5 | 2.6 | -1.1 | 11.4 | 6/10 | 1.9 | 4.8 | 2.6 | 3.6 |  |
| CF39 | **main: auction over 4x, limit at the print to 10:00, out at the close** | 6,947 | 10.3 | 2.0 | 9.2 | 10.3 | 10.2 | 10/10 | 14.2 | 6.4 | 29.5 | -1.8 |  |
| CF39 | normal auction, same gap, market at 10:00 (control) | 133,694 | 0.3 | 0.3 | 8.2 | -0.1 | 0.9 | 6/10 | 0.8 | -0.2 | 2.0 | -1.5 |  |
| CF39 | news of its own, auction over 4x, market at 10:00 (control) | 15,577 | -6.4 | -2.4 | 9.2 | -6.9 | -5.4 | 2/10 | -12.5 | -0.8 | -6.1 | -6.5 |  |
| CF39 | auction over 4x, ranks 1-500, market at 10:00 | 3,843 | 12.8 | 3.0 | 7.9 | 11.7 | 15.4 | 9/10 | 13.9 | 11.3 | 12.8 |  |  |
| CF39 | large and late, market at 10:00 | 2,206 | 8.7 | 1.4 | 9.5 | 6.9 | 13.5 | 9/10 | 18.2 | -2.4 | 10.6 | 7.3 |  |
| CF39 | over 5 minutes late, market at 10:00 | 2,755 | 16.2 | 1.8 | 9.6 | 8.3 | 28.9 | 6/10 | 26.5 | 1.7 | 20.2 | 12.9 |  |
| CF39 | auction over 4x, market at 10:00 | 11,622 | 4.8 | 1.7 | 9.7 | 5.9 | 2.4 | 8/10 | 10.8 | -2.4 | 12.8 | 0.3 |  |
| PF13 | **main: past auctions' side and size, 15:30 to close** | 179,076 | 2.4 | 11.8 | 5.4 | 1.9 | 3.1 | 10/10 | 1.9 | 2.9 | 2.3 | 2.5 |  |
| PF13 | FL7's signal, small usual auctions | 85,609 | 3.0 | 9.4 | 7.6 | 2.5 | 3.6 | 10/10 | 3.0 | 2.9 | 3.0 | 3.0 |  |
| PF13 | ranks 1-500 | 92,029 | 2.3 | 11.7 | 4.3 | 1.9 | 2.8 | 10/10 | 2.1 | 2.5 | 2.3 |  |  |
| PF13 | from 15:00 | 178,326 | 2.1 | 8.4 | 5.6 | 2.0 | 2.3 | 10/10 | 2.0 | 2.3 | 2.1 | 2.2 |  |
| PF13 | both agree | 74,272 | 3.6 | 13.1 | 5.7 | 3.0 | 4.3 | 10/10 | 3.0 | 4.2 | 3.7 | 3.5 |  |
| PF13 | FL7's signal, large usual auctions | 95,550 | 2.7 | 12.9 | 5.2 | 2.3 | 3.3 | 10/10 | 1.4 | 4.0 | 2.8 | 2.7 |  |
| PF13 | FL7's own signal, same names and days | 182,357 | 3.0 | 11.8 | 6.8 | 2.5 | 3.6 | 10/10 | 2.7 | 3.3 | 2.8 | 3.1 |  |
| PF13 | the same average for 12:00-12:30 (control) | 178,523 | 0.2 | 1.4 | 5.5 | 0.1 | 0.4 | 6/10 | -0.5 | 1.0 | -0.0 | 0.4 |  |
| PF13 | every day, no index filter | 219,489 | 2.4 | 13.7 | 5.4 | 2.0 | 3.1 | 10/10 | 1.9 | 2.9 | 2.2 | 2.6 |  |
| PF21 | over 50% near the print, with it | 3,545 | -4.6 | -2.6 | 12.5 | -2.6 | -8.7 | 3/10 | 0.8 | -11.1 | -0.9 | -10.1 |  |
| PF21 | **main: under 20% near the print, against it to 11:00** | 5,056 | 1.6 | 0.6 | 15.8 | 1.0 | 2.9 | 6/10 | -3.4 | 7.5 | 3.1 | 0.7 |  |
| PF21 | to the close | 5,056 | 2.9 | 0.7 | 11.9 | 4.7 | -0.7 | 4/10 | -0.2 | 6.5 | 7.8 | 0.0 |  |
| PF21 | no news of its own | 1,913 | 2.9 | 0.7 | 16.5 | 4.2 | -0.0 | 5/10 | 1.3 | 4.8 | 3.6 | 2.4 |  |
| PF21 | all 2000 | 15,261 | 2.1 | 0.9 | 26.8 | 2.3 | 1.9 | 7/10 | 0.9 | 3.5 | 3.1 | 0.7 | 2.5 |
| PF21 | 20 to 50% near the print, against it (control) | 3,067 | 0.1 | 0.0 | 14.9 | -3.6 | 8.2 | 3/10 | -1.9 | 2.2 | -3.6 | 3.3 |  |
| PF3 | **main: prints at the close after hours, afternoon move faded, open to close** | 7,835 | 2.3 | 0.8 | 3.9 | 1.1 | 3.1 | 7/10 | -0.4 | 4.9 | 4.0 | -0.5 | -57.0 |
| PF3 | all 2000 | 13,730 | 3.3 | 1.3 | 3.8 | 1.2 | 5.0 | 6/10 | 0.9 | 5.7 | 4.0 | 0.4 | 6.6 |
| PF3 | to 10:30 | 7,835 | 0.6 | 0.3 | 7.0 | -1.6 | 2.4 | 5/10 | -2.3 | 3.5 | 0.5 | 0.9 | -50.5 |
| PF3 | auction moved the same way | 3,652 | -1.5 | -0.3 | 4.2 | -5.2 | 1.8 | 4/10 | -8.4 | 6.5 | 2.3 | -8.1 | -40.4 |
| PF3 | normal prints after the close (control) | 19,989 | 0.4 | 0.2 | 3.9 | -2.3 | 3.4 | 4/10 | -3.0 | 3.8 | 0.1 | 1.9 | -108.2 |
| PF4 | market on close | 30,642 | 2.2 | 1.1 | 4.9 | 1.6 | 3.2 | 6/10 | 2.0 | 2.4 | -1.4 | 1.0 | 4.1 |
| PF4 | next close | 11,228 | 41.3 | 2.0 | 5.0 | 49.4 | 14.1 | 8/10 | 56.8 | 19.0 | 35.4 | 43.9 | 42.2 |
| PF4 | limit at the last price | 16,674 | 26.0 | 2.1 | 2.5 | 29.1 | 16.2 | 7/10 | 30.3 | 20.1 | 24.9 | 24.5 | 27.1 |
| PF4 | move of the minutes before NYSE's publication (control) | 9,568 | 2.6 | 0.1 | 2.5 | 24.6 | -45.9 | 4/10 | 11.5 | -12.5 | -3.6 | -4.0 | 7.9 |
| PF4 | **main: against the industry's NYSE jump, limit half a unit away, next open** | 11,228 | 31.6 | 1.8 | 2.5 | 37.8 | 10.9 | 7/10 | 38.7 | 21.5 | 32.1 | 31.0 | 31.7 |
| PF4 | 1.5 deviations | 55,489 | 7.3 | 1.8 | 2.5 | 8.0 | 4.5 | 7/10 | 9.5 | 4.7 | 7.6 | 6.3 | 7.6 |
| PF4 | whole market's NYSE jump | 19,231 | -0.4 | -0.0 | 2.5 | 2.7 | -10.9 | 5/10 | 4.1 | -8.9 | 2.9 | 0.1 | -2.1 |
| PF4 | the same, market on close (control) | 30,810 | 0.8 | 0.3 | 4.9 | 2.2 | -1.9 | 4/10 | 4.4 | -3.5 | -0.5 | -0.5 | 1.8 |

## F219 Index changes read from the announcements

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CF24 | left, next open, 3 sessions (no date needed) | 56 | 94.8 | 2.2 | 5.2 | 60.7 | 198.2 | 7/10 |  | 94.8 | 137.1 | 114.3 | 72.4 |
| CF24 | joined, next open to close | 337 | 23.9 | 1.5 | 4.8 | 36.3 | 8.0 | 7/10 | 23.9 |  | -8.8 | -1.6 | 44.8 |
| CF24 | joined, 3 sessions | 328 | -58.5 | -1.9 | 12.7 | -75.7 | -47.4 | 2/10 | -58.5 |  | 35.0 | -50.7 | -91.0 |
| CF24 | S&P 500, left, 13:00 to that close (parent) | 45 | 45.7 | 2.0 | 7.2 | 26.4 | 97.7 | 7/10 |  | 45.7 | 44.4 | 48.7 |  |
| CF24 | joined, 13:00 to that close | 329 | -21.8 | -2.4 | 12.1 | 1.1 | -41.2 | 3/10 | -21.8 |  | -11.4 | -27.4 | -19.3 |
| CF24 | left, 13:00 to that close | 45 | 59.1 | 3.5 | 10.6 | 48.0 | 43.8 | 6/10 |  | 59.1 | 179.2 | 77.4 | 20.9 |
| CF24 | left, bought the open after the change, 5 sessions | 33 | 120.4 | 1.2 | 5.5 | 76.3 | 467.0 | 4/10 | 120.4 |  | 260.0 | 136.5 | -165.0 |
| CF24 | joined, next open, 3 sessions (no date needed) | 337 | 27.6 | 1.1 | 5.2 | 26.2 | 24.4 | 7/10 | 27.6 |  | 115.8 | -76.4 | 70.9 |
| CF24 | joined, sold the open after the change, 5 sessions | 325 | 30.2 | 0.8 | 5.8 | 59.2 | 16.4 | 4/10 |  | 30.2 | 111.1 | 31.6 | -107.9 |
| CF24 | **main: left the 400 or 600, 13:00 of the last session, 3 sessions** | 45 | 53.9 | 1.2 | 10.7 | -29.2 | 109.1 | 4/10 |  | 53.9 | 74.7 | 46.6 | 57.6 |
| CF24 | joined, moves inside the family (control) | 16 | -49.4 | -0.4 | 5.2 | 120.4 | -428.2 | 4/10 | -49.4 |  | 765.1 | -222.3 | -119.0 |
| CF40 | **main: 5 sessions to the Russell close** | 1,899 | 29.7 | 1.4 | 3.1 | 19.1 | 45.3 | 6/10 | 42.1 | 17.4 | 70.2 | 21.9 | 11.0 |
| CF40 | ranks 1001-2000 | 868 | 5.3 | 0.2 | 3.3 | 11.4 | -4.4 | 3/10 | 43.0 | -31.1 |  |  | 5.3 |
| CF40 | ranks 1-1000 | 1,027 | 51.7 | 1.8 | 3.0 | 30.1 | 86.2 | 6/10 | 47.5 | 55.9 | 82.9 | 24.9 |  |
| CF40 | last week of May, same names (control) | 1,911 | 20.5 | 0.8 | 3.2 | 39.3 | -9.9 | 6/10 | 121.2 | -72.5 | -17.8 | 15.6 | 51.1 |
| CF40 | reversal, 5 sessions after | 1,886 | 32.2 | 1.4 | 3.4 | 24.8 | 43.5 | 8/10 | 110.5 | -48.8 | 41.6 | 0.5 | 46.6 |
| CF40 | the close before to the Russell close | 1,896 | -11.1 | -1.0 | 2.5 | -7.8 | -15.7 | 5/10 | -69.2 | 44.6 | 18.7 | -4.0 | -37.5 |

## F220 Analysts: who is next, who is silent

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LK22 | **main: top 2 of the queue after a downgrade, 5 sessions** | 22,648 | -0.5 | -0.1 | 6.1 | -0.5 | -0.8 | 3/10 |  | -0.5 | -2.5 | 5.0 | 4.8 |
| LK22 | after upgrades, 5 sessions | 9,326 | 17.0 | 0.8 | 6.5 | -21.8 | 60.3 | 4/10 | 17.0 |  | 8.2 | 34.4 | 9.6 |
| LK22 | open to close | 22,650 | 1.3 | 1.0 | 5.0 | 0.6 | 2.0 | 5/10 |  | 1.3 | -0.5 | 7.9 | -0.8 |
| LK22 | bottom 2 of the queue, 5 sessions (control) | 20,362 | -1.1 | -0.1 | 6.4 | 3.5 | -7.6 | 6/10 |  | -1.1 | -13.7 | 12.5 | 22.9 |
| LK22 | 10 sessions | 22,617 | -0.8 | -0.1 | 7.3 | 7.9 | -13.2 | 6/10 |  | -0.8 | -1.9 | 4.2 | -4.4 |
| LK22 | downgraded name not a leader, 5 sessions | 14,935 | 0.7 | 0.1 | 6.2 | -2.5 | 4.1 | 5/10 |  | 0.7 | 0.0 | 3.7 | -2.4 |
| LK23 | open to close | 3,836 | 12.3 | 4.2 | 2.9 | 13.1 | 12.7 | 9/10 | 8.0 | 17.1 | 7.1 | 19.5 | 26.5 |
| LK23 | long leg only, open to close | 1,363 | 8.0 | 1.5 | 5.1 | 10.4 | 5.1 | 8/10 | 8.0 |  | 1.8 | 17.7 | 20.1 |
| LK23 | shorts with 3 brokers or fewer, 3 sessions | 274 | 22.2 | 0.9 | 4.4 | 15.5 | 19.5 | 7/10 | -11.0 | 95.4 | -13.6 | 15.2 | 69.9 |
| LK23 | 10 sessions | 3,819 | 15.9 | 1.4 | 5.3 | 18.3 | 15.5 | 8/10 | -23.9 | 60.1 | 10.1 | 13.5 | 57.8 |
| LK23 | **main: best against worst of a batch, 3 sessions** | 3,836 | 10.4 | 1.5 | 3.6 | 13.9 | 8.3 | 7/10 | -0.6 | 22.7 | 3.0 | 21.1 | 30.0 |
| LK23 | sorted by last month's return, 3 sessions (control) | 3,832 | 7.5 | 1.0 | 3.6 | 2.3 | 10.9 | 5/10 | -4.2 | 19.6 | 10.0 | 1.9 | 6.0 |
| LK23 | short leg only, open to close | 2,473 | 17.1 | 3.4 | 5.0 | 16.0 | 21.1 | 6/10 |  | 17.1 | 12.8 | 21.7 | 33.8 |
| LK23 | short leg only, 3 sessions | 2,473 | 22.7 | 1.9 | 5.8 | 23.4 | 22.5 | 7/10 |  | 22.7 | 11.7 | 50.3 | 27.3 |
| LK23 | sorted by last month's return, open to close (control) | 3,832 | -0.4 | -0.1 | 2.9 | -7.0 | 7.5 | 5/10 | -5.1 | 4.4 | -3.8 | 4.7 | 7.3 |
| LK24 | first buy where all were at hold or sell, 5 sessions | 793 | 50.6 | 2.3 | 5.9 | 92.9 | -21.9 | 8/10 | 50.6 |  | 74.7 | 32.1 | 51.2 |
| LK24 | opinion already split, 5 sessions (control) | 18,927 | 0.3 | 0.0 | 6.3 | 9.9 | -15.3 | 5/10 |  | 0.3 | 1.9 | 0.3 | -5.3 |
| LK24 | open to close | 897 | 32.9 | 2.5 | 5.0 | 36.2 | 27.7 | 9/10 |  | 32.9 | 23.2 | 1.4 | 75.2 |
| LK24 | opinion already split, open to close (control) | 18,929 | 5.4 | 2.3 | 5.0 | 10.3 | -2.5 | 7/10 |  | 5.4 | 10.0 | -3.2 | 5.1 |
| LK24 | ranks 1001-2000, 5 sessions | 355 | 47.3 | 1.1 | 6.5 | 99.3 | -20.3 | 7/10 |  | 47.3 |  |  | 47.3 |
| LK24 | **main: first downgrade of an all-buy name, 5 sessions** | 897 | 35.9 | 1.6 | 6.3 | 61.8 | -5.7 | 8/10 |  | 35.9 | 16.5 | 42.2 | 47.3 |
| LK25 | before the open, disagree (control) | 253 | 5.1 | 0.2 | 5.0 | 17.5 | -61.5 | 2/10 | -3.7 | 8.3 | 0.2 | 10.3 | 70.4 |
| LK25 | 60 minutes | 908 | 6.4 | 1.3 | 13.3 | 6.7 | 5.3 | 7/10 | 2.4 | 17.6 | 3.4 | 12.1 | 12.0 |
| LK25 | ranks 501-2000, close | 356 | 10.9 | 0.5 | 13.7 | 18.0 | -10.6 | 6/10 | -9.3 | 67.1 |  | 20.0 | -8.5 |
| LK25 | next close | 908 | 4.3 | 0.3 | 9.8 | 13.0 | -21.1 | 6/10 | 8.0 | -6.1 | -7.6 | -12.6 | 110.3 |
| LK25 | **main: comment in the session, close** | 908 | 6.7 | 0.7 | 9.6 | 13.2 | -12.3 | 6/10 | 2.1 | 19.5 | 4.4 | 20.0 | -8.5 |
| LK25 | words and price disagree, close (control) | 788 | -17.2 | -2.3 | 9.2 | -16.4 | -19.6 | 2/10 | -14.6 | -18.5 | -10.9 | -18.2 | -54.7 |
| LK25 | before the open, open to close | 437 | 52.2 | 2.9 | 5.0 | 53.9 | 43.5 | 10/10 | 39.9 | 84.2 | 39.2 | 78.5 | 129.5 |
| LK26 | **main: buy repeated after a fall, 3 sessions** | 2,100 | -34.4 | -2.1 | 5.6 | -47.7 | -25.2 | 3/10 | -34.4 |  | -57.3 | -27.6 | 14.4 |
| LK26 | without results, 3 sessions | 641 | -64.8 | -1.8 | 5.6 | -96.0 | -25.3 | 2/10 | -64.8 |  | -80.2 | -13.9 | -101.6 |
| LK26 | two brokers, 3 sessions | 459 | 1.5 | 0.1 | 5.6 | 4.8 | -2.2 | 7/10 | 1.5 |  | -54.5 | 74.1 | 195.4 |
| LK26 | no target cut, 3 sessions | 818 | -7.2 | -0.3 | 5.5 | -24.3 | 11.5 | 5/10 | -7.2 |  | -29.3 | -1.4 | 36.0 |
| LK26 | open to close | 2,100 | -4.0 | -0.4 | 4.9 | -2.0 | -8.0 | 6/10 | -4.0 |  | -27.4 | 23.6 | 14.6 |
| LK26 | nobody spoke, no results, 3 sessions (control) | 13,279 | -12.8 | -0.4 | 5.5 | -37.6 | 19.6 | 2/10 | -12.8 |  | -12.3 | -5.6 | -25.4 |
| LK26 | covered, nobody spoke, 3 sessions (control) | 21,075 | -19.3 | -0.9 | 5.5 | -35.4 | 4.7 | 1/10 | -19.3 |  | -17.9 | -16.3 | -26.8 |
| LK27 | two answered its way, followed, 3 sessions | 890 | 10.2 | 0.6 | 5.7 | -0.1 | 27.3 | 5/10 | 1.3 | 35.8 | 3.5 | 20.3 | 16.6 |
| LK27 | one broker or none, faded, 3 sessions (control) | 11,131 | 7.8 | 0.6 | 5.1 | -10.3 | 28.7 | 6/10 | 4.4 | 11.2 | 40.8 | -1.3 | 8.2 |
| LK27 | silent and no story, 3 sessions | 14,603 | 5.3 | 0.5 | 5.3 | 3.0 | 8.2 | 7/10 | -6.6 | 18.9 | 12.7 | 4.0 | -0.6 |
| LK27 | next close | 26,763 | 1.5 | 0.2 | 4.7 | -4.7 | 8.2 | 3/10 | -0.0 | 3.1 | 4.4 | 4.9 | -6.3 |
| LK27 | **main: 4 brokers, all silent, faded, 3 sessions** | 26,759 | 11.2 | 0.6 | 5.2 | -4.3 | 28.0 | 5/10 | 8.5 | 14.0 | 11.5 | 17.2 | 3.8 |

## F221 ETFs and macro

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CF41 | the same without SPY and TLT, 2 sessions | 464 | 12.2 | 2.0 | 2.6 | 11.3 | 13.7 | 9/10 | 30.4 | -6.0 |  |  |  |
| CF41 | tenth session, winners bought, 2 sessions (control) | 479 | -4.9 | -0.8 | 2.6 | 0.7 | -13.3 | 6/10 | 0.1 | -9.9 |  |  |  |
| CF41 | before month end, without SPY and TLT, 4 sessions | 448 | 20.2 | 3.1 | 2.8 | 18.7 | 22.3 | 9/10 | 24.4 | 15.8 |  |  |  |
| CF41 | **main: winners bought back at the last close, 2 sessions** | 464 | 16.3 | 2.4 | 2.6 | 18.3 | 13.1 | 9/10 | 28.4 | 4.1 |  |  |  |
| CF41 | **main: winners of the month sold, losers bought, 4 sessions to its last close** | 448 | 25.9 | 3.3 | 2.8 | 24.8 | 27.4 | 9/10 | 41.0 | 10.6 |  |  |  |
| CF41 | tenth session, winners sold, 4 sessions (control) | 480 | 8.7 | 1.0 | 2.8 | 7.6 | 10.3 | 5/10 | 20.2 | -2.9 |  |  |  |
| CF43 | weighted by the VIX | 958 | 6.3 | 2.1 | 2.4 | 0.3 | 10.3 | 6/10 | 13.2 | -0.7 |  |  |  |
| CF43 | the week after (control) | 960 | 0.2 | 0.2 | 2.4 | 0.5 | -0.2 | 5/10 | 1.0 | -0.6 |  |  |  |
| CF43 | quarterly expiries | 318 | 5.2 | 1.8 | 2.4 | 1.6 | 10.6 | 8/10 | 11.4 | -1.1 |  |  |  |
| CF43 | SPY alone | 480 | 8.6 | 2.7 | 2.4 | 10.2 | 6.1 | 9/10 | 8.6 |  |  |  |  |
| CF43 | **main: expiry week, SPY over IWM, open to close** | 958 | 3.0 | 2.1 | 2.4 | 1.0 | 5.9 | 7/10 | 8.6 | -2.7 |  |  |  |
| CF43 | SPY alone, the week after (control) | 480 | 1.0 | 0.3 | 2.4 | 1.3 | 0.5 | 5/10 | 1.0 |  |  |  |  |
| LK58 | users without a measured beta (control) | 2,964 | 0.1 | 0.0 | 5.4 | -14.5 | 16.9 | 4/10 | 0.3 | -0.2 | -0.2 | -6.3 | 3.9 |
| LK58 | **main: oil moves 2.5 deviations, late users, close to close** | 1,103 | -9.7 | -0.8 | 5.0 | 0.8 | -24.5 | 4/10 | -11.4 | -6.2 | -32.1 | 28.0 | -16.9 |
| LK58 | 3 sessions | 1,103 | -10.9 | -0.5 | 5.5 | -0.0 | -25.6 | 3/10 | -28.7 | 25.9 | -51.1 | 38.3 | -10.7 |
| LK58 | airlines alone, 3 sessions | 270 | -43.5 | -0.6 | 5.4 | -8.2 | -92.5 | 5/10 | -74.1 | 18.8 | -68.4 | 68.0 | -73.2 |
| LK58 | 1.5 deviations, close to close | 5,217 | -8.8 | -1.8 | 5.0 | -17.4 | 3.3 | 5/10 | -13.7 | -2.0 | -16.4 | -8.7 | -1.7 |
| PF43 | every day | 2,052 | 6.2 | 3.3 | 1.9 | 5.9 | 6.7 | 9/10 | 8.1 | 4.4 |  |  |  |
| PF43 | nine sector funds, SMH, XBI (new instruments) | 2,814 | 5.1 | 1.9 | 2.7 | 6.5 | 3.9 | 8/10 | 8.2 | 1.5 |  |  |  |
| PF43 | the 07:30-08:25 move (control) | 984 | 1.9 | 0.7 | 1.9 | 1.0 | 3.6 | 7/10 | 3.2 | 0.7 |  |  |  |
| PF43 | to the close | 1,057 | 6.2 | 1.5 | 2.4 | 4.9 | 8.6 | 8/10 | 6.2 | 6.3 |  |  |  |
| PF43 | against the earlier night as well | 602 | 6.8 | 2.2 | 1.9 | 6.6 | 7.3 | 8/10 | 6.1 | 7.6 |  |  |  |
| PF43 | **main: SPY, QQQ, IWM against 08:30-09:25, open to 10:30** | 1,057 | 8.6 | 3.1 | 1.9 | 8.0 | 9.5 | 9/10 | 9.2 | 7.9 |  |  |  |
| PF43 | beyond 1 normal night | 57 | 43.1 | 2.2 | 1.9 | 51.9 | 33.2 | 9/10 | 57.4 | 16.7 |  |  |  |

## F222 Slow stocks, slow readers

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FT12 | next close | 2,137 | 0.1 | 0.0 | 10.5 | 7.5 | -7.2 | 4/10 | -3.5 | 5.2 | -21.0 | 18.1 | 23.5 |
| FT12 | same industries without the word (control), next close | 113,461 | -0.1 | -0.0 | 10.7 | -2.0 | 1.5 | 4/10 | -1.1 | 1.3 | 2.8 | -1.3 | -4.2 |
| FT12 | first burst in 60 sessions, close | 1,012 | -1.8 | -0.3 | 10.2 | 7.3 | -20.2 | 5/10 | 3.9 | -11.3 | -7.6 | 3.1 | 4.9 |
| FT12 | ranks 1001-2000, close | 1,003 | 6.8 | 0.6 | 16.9 | 19.3 | 3.6 | 5/10 | 5.3 | 8.5 |  |  | 6.8 |
| FT12 | tagged names moved over 2 sizes, close | 1,069 | 2.8 | 0.5 | 10.1 | 5.5 | -1.6 | 6/10 | 8.9 | -4.0 | -5.8 | 18.2 | 5.4 |
| FT12 | next open | 2,137 | -2.1 | -0.4 | 10.5 | 3.5 | -8.5 | 5/10 | 0.9 | -6.4 | -16.8 | 10.4 | 14.1 |
| FT12 | **main: exposed names that lag, close** | 2,137 | -0.1 | -0.0 | 10.3 | 2.5 | -3.1 | 7/10 | 1.2 | -2.0 | -5.7 | 4.0 | 6.8 |
| FT12 | same industries without the word (control), close | 113,461 | 1.1 | 0.7 | 10.5 | 1.8 | 0.6 | 5/10 | 1.8 | 0.2 | 1.1 | 2.1 | -0.0 |
| FT14 | quiet fifth (control), next close | 4,892 | 7.1 | 0.9 | 4.8 | -1.0 | 16.3 | 5/10 | -8.0 | 26.4 | 2.4 | -7.5 | 39.6 |
| FT14 | crowded fifth, ranks 1001-2000 | 987 | 29.4 | 1.2 | 4.7 | 42.4 | 15.2 | 6/10 | -0.1 | 66.5 |  |  | 29.4 |
| FT14 | **main: crowded fifth, with the gap, open to close** | 3,431 | 17.1 | 2.1 | 4.4 | 9.2 | 25.4 | 8/10 | 16.5 | 18.0 | 6.7 | 30.4 | 29.4 |
| FT14 | quiet fifth (control), open to close | 4,894 | 6.1 | 1.0 | 4.5 | 3.8 | 9.0 | 4/10 | -3.5 | 18.3 | -3.7 | 10.7 | 25.8 |
| FT14 | crowded fifth, next close | 3,431 | 13.7 | 1.2 | 4.7 | -2.5 | 30.7 | 6/10 | 15.2 | 11.8 | -1.2 | 41.8 | 18.6 |
| FT15 | fastest third (control), close | 34,243 | 0.0 | 0.0 | 9.1 | 1.4 | -1.7 | 7/10 | -0.5 | 0.7 | -2.1 | 1.2 | 2.3 |
| FT15 | overnight events only, close | 30,523 | 6.3 | 4.0 | 9.8 | 5.7 | 7.0 | 10/10 | 9.0 | 2.3 | 1.8 | 8.1 | 11.3 |
| FT15 | **main: slowest third, after an hour, close** | 35,739 | 4.9 | 3.6 | 9.6 | 5.0 | 4.9 | 10/10 | 7.4 | 1.6 | 0.4 | 7.7 | 10.2 |
| FT15 | fastest third (control), next close | 34,241 | 3.3 | 1.6 | 9.3 | 3.3 | 3.3 | 8/10 | 3.6 | 2.9 | 0.5 | 3.9 | 7.9 |
| FT15 | slowest third, next close | 35,737 | 1.7 | 0.7 | 9.8 | 1.4 | 2.1 | 5/10 | 2.2 | 1.0 | 2.3 | -0.6 | 3.4 |
| FT15 | every name, close | 105,503 | 2.8 | 3.3 | 8.9 | 3.5 | 1.9 | 9/10 | 4.4 | 0.6 | -0.6 | 4.2 | 7.4 |
| FT15 | ranks 1334-2000 whatever the speed (control), close | 28,827 | 10.9 | 3.9 | 18.4 | 14.5 | 6.1 | 8/10 | 17.5 | -1.4 |  |  | 10.9 |
| FT15 | slowest tenth, close | 10,783 | 7.0 | 2.8 | 10.2 | 4.7 | 10.1 | 9/10 | 9.4 | 3.6 | 3.3 | 8.6 | 12.0 |
| FT15 | slowest third, move over 2 sizes, close | 16,040 | 8.5 | 3.6 | 10.2 | 8.6 | 8.2 | 9/10 | 13.2 | 0.5 | 2.6 | 12.8 | 11.5 |
| FT15 | slowest third, ranks 1-1000, close | 22,951 | 3.2 | 2.4 | 7.7 | 3.4 | 2.9 | 6/10 | 4.4 | 1.7 | 0.4 | 7.7 |  |
| FT16 | hedge fund adviser, in the session, close | 304 | 14.4 | 1.1 | 12.5 | 15.0 | 9.9 | 7/10 | 14.4 |  | 38.5 | 9.4 | -2.6 |
| FT16 | frequent filer (control), evening, open to close | 692 | 13.4 | 1.0 | 4.8 | 12.7 | 10.6 | 6/10 | 13.4 |  | 65.2 | -12.3 | -17.2 |
| FT16 | rare filer, in the session, 3 sessions | 999 | 24.6 | 0.9 | 13.5 | 23.6 | 22.0 | 7/10 | 24.6 |  | 33.3 | 14.7 | 30.9 |
| FT16 | rare filer, evening, open to close | 1,688 | 28.6 | 2.5 | 4.8 | 28.2 | 25.9 | 7/10 | 28.6 |  | 48.3 | 12.6 | 28.2 |
| FT16 | rare filer, evening, 3 sessions | 1,688 | 31.0 | 1.4 | 5.4 | 30.9 | 39.5 | 7/10 | 31.0 |  | 37.3 | 16.2 | 44.3 |
| FT16 | **main: rare filer, in the session, close** | 1,000 | 9.4 | 1.1 | 12.9 | 15.4 | -2.3 | 8/10 | 9.4 |  | 26.1 | -3.7 | 13.1 |
| FT16 | rare filer, ranks 1001-2000, in the session, close | 545 | 13.1 | 0.9 | 18.4 | 3.4 | 39.3 | 5/10 | 13.1 |  |  |  | 13.1 |
| FT16 | rare filer, 1-16 February, evening, open to close | 1,612 | 9.0 | 0.6 | 4.8 | 22.3 | 4.2 | 6/10 | 9.0 |  | 29.1 | -4.1 | 6.4 |
| FT16 | frequent filer (control), in the session, close | 1,341 | 7.9 | 1.9 | 10.3 | 7.3 | 9.3 | 7/10 | 7.9 |  | 3.5 | 11.7 | 10.5 |
| FT35 | ranks 1001-2000, next close | 3,348 | 20.7 | 1.9 | 18.3 | 9.3 | 31.7 | 7/10 | 36.2 | -1.8 |  |  | 20.7 |
| FT35 | much volume (control), next close | 3,865 | 11.3 | 2.1 | 10.5 | -2.4 | 27.5 | 6/10 | 14.8 | 8.6 | 11.1 | 5.9 | 21.3 |
| FT35 | overnight, at 10:00, next close | 12,224 | 7.2 | 2.5 | 9.9 | 1.4 | 14.2 | 7/10 | 12.3 | 1.7 | 4.2 | 8.6 | 19.6 |
| FT35 | **main: little volume, next close** | 13,870 | 9.1 | 3.4 | 9.8 | 2.8 | 17.0 | 8/10 | 14.0 | 4.0 | 6.7 | 9.7 | 20.7 |
| FT35 | little volume, close | 13,871 | 6.1 | 4.0 | 9.6 | 4.9 | 7.7 | 9/10 | 7.4 | 4.7 | 3.4 | 8.8 | 14.8 |
| FT35 | hard events only, next close | 6,189 | 11.3 | 2.7 | 10.3 | 9.8 | 13.2 | 8/10 | 11.3 | 11.4 | 7.5 | 8.1 | 32.3 |
| LK17 | **main: second ring, next close** | 1,303 | 3.1 | 0.4 | 4.9 | 8.8 | -3.5 | 7/10 | 2.8 | 3.3 | 0.3 | 13.4 | -2.1 |
| LK17 | same industry, no ring (control), next close | 41,830 | -1.4 | -0.3 | 5.0 | 0.2 | -2.7 | 4/10 | -1.6 | -1.1 | -0.4 | 3.0 | -4.4 |
| LK17 | second ring, next open | 1,303 | -1.6 | -0.4 | 4.9 | -4.3 | 1.1 | 3/10 | -6.1 | 2.3 | -3.0 | 3.9 | -4.5 |
| LK17 | second ring, 3 sessions | 1,303 | 3.7 | 0.2 | 5.5 | 21.4 | -17.2 | 3/10 | -6.0 | 12.3 | -3.8 | 17.6 | -0.7 |
| LK17 | sources of ranks 1-300, next close | 350 | 15.1 | 1.1 | 5.0 | 23.6 | 6.4 | 5/10 | 25.0 | 7.5 | -24.7 | 7.4 | 46.3 |
| LK17 | first ring (for comparison), next close | 20,854 | 2.2 | 0.8 | 4.5 | -1.5 | 6.8 | 6/10 | -1.7 | 6.2 | 1.2 | 1.4 | 3.3 |
| PF48 | flow of the first hour, at 10:30 | 902 | 3.7 | 1.0 | 7.1 | 9.6 | -5.0 | 5/10 | 0.7 | 6.9 | 5.2 | -5.7 |  |
| PF48 | ranks 1-2000 | 2,481 | 0.1 | 0.0 | 10.3 | 2.7 | -3.6 | 6/10 | 1.9 | -2.1 | 3.5 | -0.1 | -6.8 |
| PF48 | ranks 1-300 | 528 | 11.5 | 2.5 | 6.8 | 9.1 | 15.4 | 10/10 | 13.7 | 8.4 | 11.5 |  |  |
| PF48 | flow, no move, without news | 4,623 | 2.6 | 1.8 | 7.3 | 3.6 | 0.9 | 8/10 | 4.5 | 0.5 | 2.4 | 3.2 |  |
| PF48 | flow and a matching move, news (control) | 1,110 | 7.3 | 1.5 | 7.3 | 6.7 | 8.4 | 8/10 | 6.1 | 9.5 | 7.1 | 8.5 |  |
| PF48 | **main: flow, no move, news, close** | 927 | 3.3 | 0.9 | 7.4 | 2.6 | 4.5 | 7/10 | 3.2 | 3.4 | 5.3 | -7.8 |  |

## F223 Fewer, stronger continuation trades

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LK64 | **main: tested pairs, 11:00-14:30, both legs, close** | 14,904 | 9.9 | 2.6 | 6.0 | 10.5 | 9.0 | 10/10 | 10.5 | 9.1 | 11.5 | 7.2 |  |
| LK64 | news on one leg (control), both legs, close | 19,648 | 7.8 | 2.6 | 5.7 | 7.5 | 7.9 | 8/10 | 12.8 | 2.7 | 7.0 | 9.1 |  |
| LK64 | only the leg with abnormal volume, close | 7,378 | 11.3 | 4.5 | 8.4 | 13.4 | 8.5 | 10/10 | 12.6 | 9.9 | 10.0 | 13.0 |  |
| LK64 | both legs in ranks 1-700, close | 8,615 | 11.7 | 3.4 | 5.4 | 9.5 | 14.5 | 9/10 | 15.2 | 7.9 | 11.7 | 11.7 |  |
| LK64 | text peers and tested pairs, close | 34,792 | 10.4 | 2.3 | 6.0 | 13.3 | 6.8 | 10/10 | 11.0 | 9.7 | 10.8 | 9.8 |  |
| LK64 | split by 3 deviations, close | 3,473 | 13.3 | 1.1 | 6.4 | 17.5 | 9.7 | 8/10 | 15.8 | 10.1 | 21.4 | 0.8 |  |
| NE58 | next close | 694 | 7.0 | 0.4 | 8.0 | -3.8 | 32.2 | 8/10 | -0.3 | 19.2 | 8.6 | 3.5 |  |
| NE58 | any first minute, close | 2,749 | 8.8 | 1.6 | 8.1 | 4.4 | 19.7 | 7/10 | 4.8 | 13.9 | 5.4 | 14.9 |  |
| NE58 | ranks 501-1000, close | 254 | -2.8 | -0.1 | 10.2 | -1.8 | -0.6 | 3/10 | -11.3 | 14.4 |  | -2.8 |  |
| NE58 | out after 30 minutes | 694 | 7.1 | 0.9 | 10.6 | 14.1 | -6.7 | 6/10 | 7.7 | 6.2 | 5.5 | 10.5 |  |
| NE58 | same break without news (control) | 179 | -25.1 | -1.8 | 6.7 | -33.6 | -16.3 | 2/10 | -25.1 | -25.0 | -25.8 | -22.1 |  |
| NE58 | **main: swept 3 units after news, thin minute, close** | 694 | 11.0 | 1.1 | 7.8 | 11.1 | 12.0 | 6/10 | 15.5 | 3.5 | 17.6 | -2.8 |  |
| PF27 | **main: three lists, cheap names, 3 units, opposite sides, close** | 13,028 | 9.8 | 2.8 | 5.1 | 6.8 | 12.7 | 10/10 | 22.2 | -3.2 | 10.6 | 3.5 |  |
| PF27 | random pairs of the industry (control), close | 28,230 | 6.0 | 1.7 | 5.4 | 3.2 | 8.7 | 7/10 | 10.3 | 1.4 | 6.4 | 3.6 |  |
| PF27 | at 13:00 only, close | 5,140 | 11.7 | 3.3 | 4.9 | 4.6 | 19.1 | 8/10 | 20.5 | 2.4 | 11.5 | 13.3 |  |
| PF27 | 4 units, close | 3,962 | 19.8 | 2.1 | 5.5 | 8.7 | 28.3 | 7/10 | 39.4 | -2.6 | 22.3 | -3.1 |  |
| PF27 | both on the same side of the sector, close | 6,281 | 12.4 | 2.1 | 5.1 | 7.3 | 16.9 | 8/10 | 23.4 | 0.1 | 15.6 | -15.6 |  |
| PF27 | next open | 13,028 | 5.0 | 1.4 | 5.2 | 7.8 | 2.0 | 9/10 | 14.6 | -5.1 | 5.5 | 0.7 |  |
| PF44 | over 10 times, ranks 501-1000 | 3,137 | 2.9 | 0.4 | 14.8 | -5.6 | 18.2 | 5/10 | -1.7 | 9.2 |  | 2.9 |  |
| PF44 | **main: first 5 minutes over 10 times normal, news, first break, close** | 2,359 | 19.5 | 3.0 | 10.1 | 17.7 | 22.9 | 10/10 | 12.2 | 28.3 | 19.5 |  |  |
| PF44 | 3 to 5 times normal (control) | 7,875 | 2.7 | 0.8 | 9.5 | 6.5 | -2.9 | 7/10 | 1.2 | 4.3 | 2.7 |  |  |
| PF44 | over 5 times | 7,526 | 7.0 | 2.1 | 9.6 | 8.5 | 4.5 | 9/10 | -1.5 | 16.4 | 7.0 |  |  |
| PF44 | over 10 times, without news | 1,890 | -4.5 | -1.6 | 8.1 | -3.3 | -6.4 | 2/10 | -0.4 | -8.2 | -4.5 |  |  |
| PF44 | over 10 times, at 09:45 whatever the break | 3,326 | 14.5 | 2.7 | 9.9 | 8.8 | 25.6 | 8/10 | 11.5 | 18.5 | 14.5 |  |  |
| PF44 | over 10 times, out at 12:00 | 2,359 | 10.2 | 1.9 | 12.3 | 7.6 | 15.0 | 8/10 | 1.1 | 21.1 | 10.2 |  |  |

## F224 Borrow tightness

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CF26 | **main: crowded, 5 sessions before the record date** | 1,760 | 9.2 | 0.3 | 6.1 | 9.3 | 10.6 | 5/10 | 9.2 |  | 10.5 | 0.6 | 14.4 |
| CF26 | not crowded (control), before | 12,501 | 0.5 | 0.0 | 5.9 | 9.0 | -10.2 | 5/10 | 0.5 |  | 14.2 | 5.4 | -14.1 |
| CF26 | not crowded (control), after | 12,167 | 15.3 | 1.5 | 5.9 | 1.5 | 33.7 | 7/10 |  | 15.3 | 8.7 | 18.5 | 19.0 |
| CF26 | contested, crowded or not, before | 154 | -41.6 | -0.9 | 5.7 | -21.5 | -74.7 | 4/10 | -41.6 |  | -21.4 | -131.0 | 11.5 |
| CF26 | crowded, short the 5 sessions after | 1,718 | 7.6 | 0.3 | 8.3 | -0.7 | 18.4 | 5/10 |  | 7.6 | 6.2 | 24.6 | -3.4 |
| CF28 | the old clock throughout (control) | 1,515 | 1.5 | 0.2 | 5.5 | 12.4 | -12.0 | 7/10 | 1.5 |  | -25.5 | 20.5 | 0.9 |
| CF28 | short from 10:30 of the buy-in to the close | 1,353 | -34.1 | -1.9 | 14.7 | 3.4 | -74.2 | 5/10 |  | -34.1 | -64.9 | -28.0 | -9.8 |
| CF28 | **main: fails and a short burst, eve of the buy-in, to the open** | 1,523 | 8.6 | 0.6 | 5.5 | 13.6 | 1.5 | 7/10 | 8.6 |  | 51.2 | -5.1 | -4.0 |
| CF28 | burst without fails (control) | 33,022 | -0.7 | -0.7 | 5.1 | -2.2 | 1.0 | 2/10 | -0.7 |  | 0.2 | -0.9 | -0.9 |
| CF28 | one session later (control) | 1,504 | -2.3 | -0.3 | 5.5 | 7.0 | -12.0 | 7/10 | -2.3 |  | -21.4 | 4.7 | 3.3 |
| CF28 | one session earlier (control) | 1,545 | 4.4 | 0.5 | 5.5 | 6.7 | 1.9 | 5/10 | 4.4 |  | 11.3 | -3.0 | 6.7 |
| CF28 | to 10:30 | 1,523 | 2.7 | 0.2 | 15.9 | -9.7 | 17.1 | 3/10 | 2.7 |  | 18.7 | 16.4 | -18.4 |
| CF28 | to 09:45 | 1,523 | 14.1 | 0.9 | 22.3 | 1.6 | 28.4 | 5/10 | 14.1 |  | 57.3 | 12.3 | -9.2 |
| FT22 | tight 5%, ranks 1-1000 | 45,701 | -3.3 | -1.3 | 5.1 | -1.4 | -6.1 | 1/10 |  | -3.3 | -4.2 | -2.2 |  |
| FT22 | **main: tight 5%, up on the week, short open to close** | 119,350 | -0.8 | -0.4 | 5.1 | -1.1 | -0.4 | 4/10 |  | -0.8 | -4.2 | -2.2 | 4.4 |
| FT22 | loose half (control), long close to open | 725,994 | 1.2 | 1.4 | 5.4 | 0.7 | 1.8 | 7/10 | 1.2 |  | 2.8 | 0.3 | 1.0 |
| FT22 | loose half, same volatility and size (control) | 725,066 | 1.7 | 1.2 | 5.2 | -0.3 | 3.4 | 4/10 |  | 1.7 | 1.4 | 3.3 | 0.6 |
| FT22 | tight 5%, down on the week, short open to close | 105,602 | 0.6 | 0.2 | 5.1 | 1.5 | -1.0 | 5/10 |  | 0.6 | 2.1 | 3.2 | -3.5 |
| FT22 | tight 5%, without fails | 103,240 | -2.0 | -1.1 | 4.9 | -1.7 | -2.2 | 3/10 |  | -2.0 | -4.0 | -3.5 | 3.0 |
| FT22 | short interest alone, from 2018 | 44,963 | -1.2 | -0.2 | 5.3 |  | -0.7 | 3/10 |  | -1.2 | -7.3 | -2.2 | 4.6 |
| FT22 | tight 5%, up on the week, long close to open | 120,080 | 0.0 | 0.0 | 5.4 | -1.1 | 1.4 | 4/10 | 0.0 |  | -1.1 | -0.1 | 0.5 |
| FT24 | same industry (control) | 38,667 | -0.6 | -0.2 | 4.9 | -4.4 | 3.2 | 5/10 |  | -0.6 | -0.5 | -2.9 | 1.5 |
| FT24 | preferred up, common flat, long | 1,162 | -17.8 | -1.8 | 5.0 | -14.7 | -18.5 | 3/10 | -17.8 |  | -18.6 | -25.7 | -4.1 |
| FT24 | 3 sessions | 1,126 | 3.5 | 0.2 | 5.7 | 9.5 | 0.9 | 5/10 |  | 3.5 | 0.4 | -1.2 | 21.9 |
| FT24 | **main: preferred down, common flat, short to the close** | 1,128 | -7.3 | -1.0 | 5.0 | -3.5 | -9.8 | 3/10 |  | -7.3 | -11.8 | -7.4 | 9.6 |

## F226 The release against the last one

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FT3 | EPS outside, gap against it, open to close | 288 | -7.8 | -0.3 | 4.8 | 5.8 | -29.7 | 5/10 | 1.9 | -63.4 | -1.9 | 1.0 | -32.1 |
| FT3 | EPS outside, ranks 501-2000, open to close | 256 | 16.2 | 0.5 | 4.8 | 36.4 | -3.1 | 5/10 | 14.2 | 29.6 |  | 43.7 | -5.2 |
| FT3 | **main: EPS outside the company's own range, gap agrees, open to close** | 438 | 16.5 | 0.8 | 4.7 | 31.3 | -5.6 | 6/10 | 13.7 | 33.9 | 16.8 | 43.7 | -5.2 |
| FT3 | EPS outside, next close | 438 | 43.2 | 1.7 | 4.9 | 65.2 | 3.8 | 9/10 | 38.0 | 76.4 | 42.3 | 50.4 | 39.0 |
| FT3 | EPS and sales outside, same side, open to close | 81 | 13.9 | 0.2 | 4.8 | 10.6 | 21.1 | 6/10 | 28.6 | -285.6 | -33.8 | 154.5 | -46.2 |
| FT3 | sales outside the range, gap agrees, open to close | 237 | 45.7 | 1.3 | 4.8 | 30.9 | 50.0 | 6/10 | 52.1 | 5.9 | 44.0 | 73.0 | 24.6 |
| FT3 | EPS inside the range (control), gap agrees, open to close | 108 | -21.8 | -0.5 | 4.8 | -38.4 | 25.4 | 5/10 | -20.9 | -22.8 | -14.7 | -139.1 | 138.1 |
| FT5 | against the quarter, sales outlook, open to close | 700 | -32.1 | -1.3 | 4.5 | 10.2 | -68.1 | 6/10 | -40.7 | -24.1 | 32.6 | -57.2 | -40.0 |
| FT5 | range repeated (control), against the quarter's surprise, open to close | 2,568 | 9.2 | 1.0 | 4.4 | 7.6 | 11.8 | 7/10 | 4.1 | 11.3 | 10.0 | 22.5 | -3.0 |
| FT5 | range moved with the quarter's surprise, open to close | 5,222 | -10.5 | -1.5 | 4.4 | -0.6 | -22.4 | 5/10 | -17.1 | 26.4 | -12.3 | -31.9 | 12.0 |
| FT5 | against the quarter, next close | 2,323 | -18.6 | -1.4 | 4.7 | -16.4 | -23.1 | 3/10 | -37.9 | -10.8 | -14.6 | -31.3 | -9.9 |
| FT5 | **main: year's range moved against the quarter's surprise, open to close** | 2,323 | -15.9 | -1.5 | 4.4 | -7.6 | -27.9 | 2/10 | -17.0 | -15.4 | -16.9 | -25.0 | -5.5 |
| FT6 | statement missing, gap up, 3 sessions | 346 | -118.0 | -2.5 | 5.8 | -57.8 | -179.2 | 2/10 |  | -118.0 | -37.3 | -146.5 | -230.0 |
| FT6 | statement missing, open to close | 1,121 | -7.6 | -0.5 | 4.8 | 10.7 | -33.8 | 6/10 |  | -7.6 | -9.1 | -4.3 | -8.9 |
| FT6 | cash flow missing, 3 sessions | 745 | -47.8 | -1.6 | 5.7 | 0.1 | -113.1 | 4/10 |  | -47.8 | -38.0 | -95.5 | -10.2 |
| FT6 | statement newly added (control), short 3 sessions | 1,289 | -18.4 | -1.0 | 5.7 | -39.5 | 17.7 | 2/10 |  | -18.4 | -30.1 | 8.2 | -28.8 |
| FT6 | **main: usual statement missing, short 3 sessions** | 1,121 | -37.3 | -1.5 | 5.7 | 1.1 | -91.3 | 3/10 |  | -37.3 | -30.0 | -54.1 | -29.8 |
| FT7 | outer tenths, gap against the tone, open to close | 6,611 | -2.2 | -0.3 | 4.2 | -1.5 | -2.5 | 4/10 | 0.9 | -5.5 | -6.6 | 1.8 | -0.3 |
| FT7 | outer tenths, 3 sessions | 3,598 | 21.7 | 1.7 | 5.2 | 10.2 | 35.1 | 6/10 | 32.5 | 9.2 | 18.7 | 6.1 | 41.1 |
| FT7 | outlook sentences, open to close | 3,939 | 14.4 | 1.8 | 4.4 | 16.4 | 12.8 | 7/10 | 9.7 | 19.7 | 3.8 | 17.6 | 30.9 |
| FT7 | gap alone, middling tone (control), open to close | 6,567 | 8.2 | 1.3 | 4.2 | 3.2 | 13.7 | 7/10 | 0.5 | 16.6 | 4.0 | 4.0 | 22.0 |
| FT7 | **main: tone of new less dropped sentences, outer tenths, gap agrees, open to close** | 3,598 | 8.9 | 1.0 | 4.4 | 3.1 | 16.1 | 5/10 | 17.6 | -1.3 | 2.9 | -2.5 | 28.0 |
| NE14 | no guidance story, open to close | 1,946 | -14.7 | -1.2 | 4.3 | -13.8 | -14.6 | 2/10 | -16.2 | -12.1 | -14.3 | -32.0 | 0.2 |
| NE14 | no guidance story, ranks 1001-2000, 3 sessions | 1,138 | -3.2 | -0.1 | 5.2 | 0.2 | 3.4 | 5/10 | 22.0 | -44.0 |  |  | -3.2 |
| NE14 | with a guidance story (control), open to close | 5,154 | -10.4 | -1.4 | 4.1 | 5.8 | -29.1 | 5/10 | -21.0 | 9.7 | -9.8 | -35.7 | 13.2 |
| NE14 | no guidance story, quarter points the other way, 3 sessions | 464 | -10.9 | -0.4 | 5.4 | -35.7 | 38.3 | 3/10 | -22.2 | -5.8 | 3.9 | -31.3 | -0.4 |
| NE14 | the same with a guidance story (control), 3 sessions | 5,154 | -16.2 | -1.6 | 4.9 | -5.0 | -28.9 | 4/10 | -25.5 | 1.4 | 1.5 | -52.9 | 0.3 |
| NE14 | **main: middle moved over 2%, no guidance story, 3 sessions** | 1,946 | -31.2 | -1.8 | 5.1 | -32.2 | -26.5 | 1/10 | -32.8 | -28.4 | -48.0 | -53.9 | -3.2 |
| NE16 | usual rows gone, ranks 1001-2000, 3 sessions | 4,997 | 3.3 | 0.2 | 6.1 | 1.7 | 9.3 | 4/10 |  | 3.3 |  |  | 3.3 |
| NE16 | **main: usual rows gone, gap not bad, short 3 sessions** | 15,306 | 0.5 | 0.1 | 5.7 | -4.7 | 6.7 | 3/10 |  | 0.5 | -10.3 | 14.8 | 3.3 |
| NE16 | only new rows (control), gap not bad, short 3 sessions | 760 | 8.2 | 0.3 | 5.8 | -8.2 | 25.1 | 6/10 |  | 8.2 | 17.6 | 4.5 | -3.8 |
| NE16 | usual rows gone, open to close | 15,306 | 2.5 | 0.6 | 4.8 | 0.6 | 4.7 | 6/10 |  | 2.5 | -1.7 | 14.5 | -4.6 |
| NE16 | outlook no longer mentioned, gap not bad, short 3 sessions | 547 | -12.6 | -0.5 | 5.6 | -30.5 | 8.3 | 5/10 |  | -12.6 | -16.9 | -45.4 | 38.8 |
| NE17 | top tenth, gap within 1 night, short to the close | 1,470 | 60.8 | 3.8 | 4.8 | 57.4 | 63.7 | 9/10 |  | 60.8 | 25.7 | 21.3 | 95.5 |
| NE17 | top tenth, new this quarter, short to the close | 1,332 | 67.8 | 3.7 | 4.8 | 89.1 | 44.5 | 10/10 |  | 67.8 | 56.7 | 16.6 | 110.6 |
| NE17 | top tenth, gap up, 5 sessions | 675 | 62.9 | 1.8 | 6.4 | 49.7 | 77.0 | 7/10 |  | 62.9 | 77.0 | 5.1 | 104.4 |
| NE17 | last quarter's top tenth, not this one's (control), short to the close | 355 | -52.0 | -1.7 | 4.8 | -66.5 | -34.6 | 3/10 |  | -52.0 | -27.4 | -31.6 | -93.0 |
| NE17 | **main: receivables and stock outgrow sales, top tenth, gap up, short to the close** | 675 | 10.8 | 0.5 | 4.8 | 23.1 | -4.3 | 6/10 |  | 10.8 | 19.2 | 4.3 | 9.3 |
| NE17 | top tenth, any gap, out at 12:00 | 2,904 | 36.0 | 3.4 | 11.8 | 39.2 | 32.3 | 8/10 |  | 36.0 | 21.4 | 9.6 | 64.0 |
| NE17 | top tenth, any gap, from 09:45 to the close | 2,387 | 8.2 | 1.0 | 18.5 | 8.8 | 8.2 | 6/10 |  | 8.2 | 9.2 | 12.0 | 5.5 |
| NE17 | top tenth, any gap, 5 sessions | 2,903 | 100.2 | 5.2 | 6.4 | 85.2 | 118.7 | 9/10 |  | 100.2 | 59.8 | 68.9 | 149.6 |
| NE17 | top tenth, any gap, next close | 2,904 | 60.1 | 4.4 | 5.2 | 63.9 | 55.2 | 9/10 |  | 60.1 | 38.6 | 26.3 | 97.8 |
| NE17 | bottom tenth, gap down, long to the close | 617 | -26.2 | -1.1 | 4.8 | -1.1 | -55.2 | 3/10 | -26.2 |  | -10.6 | -99.1 | 35.2 |
| NE17 | top tenth, gap under -1 night, short to the close | 759 | 46.8 | 2.1 | 4.8 | 44.8 | 48.2 | 8/10 |  | 46.8 | 32.9 | 42.2 | 64.2 |
| NE17 | parts: receivables and stock alone, top tenth, short to the close | 3,226 | 41.4 | 3.8 | 4.8 | 31.5 | 53.2 | 8/10 |  | 41.4 | 30.9 | 43.7 | 48.7 |
| NE17 | parts: score's top tenth, new this quarter, 5 sessions | 1,331 | 163.5 | 5.8 | 6.5 | 159.4 | 166.8 | 10/10 |  | 163.5 | 111.4 | 105.5 | 239.4 |
| NE17 | parts: receivables and stock alone, top tenth, 5 sessions | 3,226 | 107.9 | 5.1 | 6.4 | 89.6 | 130.7 | 10/10 |  | 107.9 | 80.7 | 126.1 | 116.8 |
| NE17 | parts: fall of sales alone, worst tenth (control), 5 sessions | 2,720 | 8.5 | 0.3 | 6.5 | 11.8 | 15.8 | 6/10 |  | 8.5 | 11.0 | -41.3 | 44.2 |
| NE17 | parts: score's top tenth, earnings miss, short to the close | 800 | 31.0 | 1.3 | 4.8 | 39.8 | 19.6 | 8/10 |  | 31.0 | -11.5 | -6.8 | 80.9 |
| NE17 | parts: score's top tenth, no earnings miss, short to the close | 1,859 | 44.2 | 3.2 | 4.8 | 45.9 | 41.8 | 7/10 |  | 44.2 | 41.1 | 29.3 | 56.6 |
| NE17 | parts: the same, new this quarter, short to the close | 773 | 81.7 | 3.8 | 4.8 | 83.2 | 80.9 | 10/10 |  | 81.7 | 44.2 | 58.7 | 122.4 |
| NE17 | parts: score's top tenth, sales not in the worst third, short to the close | 1,659 | 50.1 | 3.4 | 4.8 | 53.4 | 45.8 | 9/10 |  | 50.1 | 15.1 | 34.4 | 86.5 |
| NE17 | parts: fall of sales alone, worst tenth (control), short to the close | 2,721 | 4.8 | 0.4 | 4.8 | 10.8 | 0.8 | 5/10 |  | 4.8 | 21.0 | -9.3 | 3.6 |
| NE17 | last quarter's top tenth, not this one's (control), any gap, short to the close | 1,290 | -41.0 | -2.5 | 4.8 | -64.1 | -16.3 | 2/10 |  | -41.0 | -12.4 | -10.7 | -83.7 |
| NE17 | middle fifth (control), any gap, short to the close | 6,621 | -6.0 | -1.1 | 4.8 | -12.1 | 3.2 | 5/10 |  | -6.0 | -6.9 | 14.0 | -25.3 |
| NE17 | 80th to 90th percentile, any gap, short to the close | 3,135 | 17.4 | 1.8 | 4.8 | -7.4 | 49.4 | 6/10 |  | 17.4 | 12.7 | 22.7 | 17.1 |
| NE17 | bottom tenth, any gap, long to the close | 3,022 | 15.2 | 1.3 | 4.8 | 33.3 | -3.1 | 9/10 | 15.2 |  | 20.1 | -3.5 | 28.6 |
| NE17 | top tenth, both quarters, short to the close | 1,065 | -9.4 | -0.5 | 4.8 | -18.5 | 7.9 | 4/10 |  | -9.4 | -10.5 | 1.3 | -15.5 |
| NE17 | top tenth, any gap, short to the close | 2,904 | 42.0 | 3.5 | 4.8 | 43.8 | 39.6 | 9/10 |  | 42.0 | 26.6 | 22.1 | 66.2 |
| NE18 | good and bad, 3 sessions | 6,104 | 15.4 | 1.6 | 5.2 | 26.2 | 0.2 | 8/10 | 12.5 | 25.2 | 11.5 | 19.7 | 15.3 |
| NE18 | results alone, short (control), next close | 47,093 | 0.7 | 0.2 | 5.1 | -3.9 | 6.5 | 6/10 |  | 0.7 | 4.3 | 2.4 | -4.5 |
| NE18 | bad extras only, short, next close | 1,444 | 25.3 | 1.3 | 5.2 | 3.0 | 50.6 | 7/10 |  | 25.3 | -3.0 | 41.9 | 30.8 |
| NE18 | buyback or dividend raise only, next close | 1,445 | 23.9 | 1.8 | 5.0 | 43.2 | -5.4 | 7/10 | 23.9 |  | 24.0 | 28.0 | 19.8 |
| NE18 | good extras only, next close | 4,660 | 7.4 | 0.9 | 5.0 | 28.9 | -21.2 | 7/10 | 7.4 |  | 8.3 | 10.6 | 3.4 |
| NE18 | results alone, long (control), next close | 48,600 | 8.4 | 2.1 | 5.0 | 13.0 | 3.0 | 6/10 | 8.4 |  | 7.9 | 1.1 | 15.8 |
| NE18 | **main: good extras long, bad extras short, next close** | 6,104 | 11.4 | 1.5 | 4.7 | 23.0 | -4.5 | 8/10 | 7.4 | 25.3 | 6.2 | 18.0 | 10.6 |
| NE49 | overnight, over 5%, traded before the open, open to close | 619 | 36.7 | 3.4 | 4.8 | 20.4 | 56.9 | 6/10 | 36.9 | 22.7 | 7.3 | 94.1 | 108.8 |
| NE49 | under 0.5% of sales, pop over 1.5 units, faded, next close | 54 | 66.3 | 1.9 | 8.0 | 68.5 | 11.7 | 7/10 | 183.0 | 10.3 | 26.3 | 463.4 | 199.3 |
| NE49 | overnight, buybacks over 5%, open to close | 1,264 | 37.2 | 4.6 | 4.8 | 37.1 | 38.2 | 10/10 | 37.2 |  | 29.1 | 43.2 | 41.8 |
| NE49 | overnight, contracts over 5%, open to close | 923 | 27.7 | 3.3 | 4.8 | 29.8 | 20.1 | 8/10 | 27.7 |  | 28.3 | 17.7 | 40.1 |
| NE49 | overnight, over 5%, no results lately, open to close | 2,419 | 33.9 | 7.1 | 4.8 | 33.6 | 33.1 | 9/10 | 34.5 | -15.2 | 16.9 | 37.1 | 58.9 |
| NE49 | overnight, over 5%, story after 04:00, open to close | 1,642 | 21.2 | 3.0 | 4.8 | 20.5 | 20.5 | 9/10 | 21.5 | -3.9 | 21.6 | 14.5 | 29.3 |
| NE49 | overnight, over 5%, not traded before the open, open to close | 2,173 | 25.1 | 3.9 | 4.8 | 31.6 | 15.5 | 10/10 | 25.7 | -38.9 | 25.4 | 23.1 | 27.1 |
| NE49 | overnight, over 5%, gap over 1.5 nights (control), open to close | 1,076 | 21.9 | 1.3 | 4.8 | 2.4 | 46.0 | 4/10 | 22.7 | -87.2 | 29.5 | -26.1 | 64.1 |
| NE49 | overnight story without an amount (control), long, small gap, open to close | 104,827 | 4.3 | 3.4 | 4.8 | 7.5 | 0.2 | 8/10 | 4.3 |  | 3.3 | 2.7 | 8.7 |
| NE49 | overnight, under 0.5% of sales (control), small gap, open to close | 945 | 10.8 | 2.4 | 4.8 | 8.2 | 17.6 | 8/10 | 9.7 | 17.6 | 10.6 | 3.1 | 25.9 |
| NE49 | overnight, 0.5% to 5% of sales (dose), small gap, open to close | 2,952 | 11.7 | 2.9 | 4.8 | 15.9 | 6.4 | 7/10 | 12.8 | -9.5 | 4.6 | 11.4 | 24.7 |
| NE49 | overnight, over 5% of sales, small gap, repeated, open to close | 2,792 | 28.4 | 5.2 | 4.8 | 28.2 | 28.1 | 9/10 | 28.9 | -11.3 | 16.6 | 35.8 | 37.3 |
| NE49 | overnight, over 5%, next close | 2,792 | 31.3 | 4.7 | 5.0 | 28.6 | 34.2 | 9/10 | 32.2 | -38.6 | 7.0 | 45.1 | 51.2 |
| NE49 | overnight, over 5%, 3 sessions | 2,791 | 35.5 | 4.0 | 5.4 | 27.5 | 47.1 | 9/10 | 36.1 | -15.6 | 21.3 | 43.9 | 46.7 |
| NE49 | overnight, over 5%, from 09:45 to the close | 1,456 | 12.7 | 2.0 | 13.8 | 11.3 | 16.0 | 8/10 | 13.5 | -24.4 | 4.3 | 16.5 | 29.5 |
| NE49 | overnight, over 5%, out at 11:00 | 2,792 | 25.7 | 5.7 | 9.9 | 23.2 | 28.6 | 10/10 | 26.3 | -15.4 | 14.7 | 31.0 | 36.0 |
| NE49 | **main: over 5% of sales, no reaction, with the story, next close** | 201 | 20.0 | 1.2 | 7.6 | 11.9 | 32.2 | 5/10 | 28.7 | -62.5 | 1.9 | 62.9 | 92.4 |
| NE49 | over 5% of sales, reaction over 1.5 units (control), next close | 181 | 28.0 | 1.4 | 9.0 | 32.8 | 19.1 | 6/10 | 26.1 | 57.4 | -1.1 | 49.4 | 119.7 |
| NE49 | under 0.5% of sales, no reaction (control), next close | 350 | 1.1 | 0.2 | 6.4 | 5.0 | -10.4 | 5/10 | 1.7 | 0.3 | 0.8 | -3.3 | 44.3 |
| NE49 | over 5% of sales, no reaction, close | 201 | 12.1 | 1.8 | 7.4 | 9.8 | 15.1 | 6/10 | 17.4 | -38.2 | 8.6 | 12.5 | 39.5 |
| NE49 | over 5% of sales, no reaction, ranks 1001-2000, next close | 44 | 92.4 | 2.4 | 13.9 | 110.9 | 100.1 | 9/10 | 93.4 | 33.1 |  |  | 92.4 |
| NE49 | overnight, asset sales over 5%, open to close | 558 | 7.5 | 0.6 | 4.8 | -5.0 | 15.0 | 5/10 | 7.5 |  | -18.3 | 48.3 | 22.9 |
| NE49 | over 5% of sales, overnight, small gap, open to close | 2,792 | 28.4 | 5.2 | 4.8 | 28.2 | 28.1 | 9/10 | 28.9 | -11.3 | 16.6 | 35.8 | 37.3 |

## F227 What the open should have been

| Thesis | Variant | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FT1 | auction: over twice, ranks 1001-2000, open to close | 6,995 | 41.7 | 5.3 | 4.3 | 42.6 | 40.2 | 9/10 | 27.2 | 66.3 |  |  | 41.7 |
| FT1 | expectation of another event of the day (control), close | 23,962 | 4.2 | 2.4 | 13.4 | 2.6 | 6.2 | 7/10 | 5.3 | 2.4 | -0.8 | 5.3 | 16.8 |
| FT1 | under half, expected over 1 night, close | 17,924 | 8.8 | 4.1 | 15.1 | 9.4 | 7.9 | 9/10 | 9.4 | 8.1 | 7.6 | -0.8 | 21.8 |
| FT1 | under half, next close | 23,106 | 10.4 | 3.3 | 15.6 | 12.0 | 8.6 | 9/10 | 14.3 | 5.3 | 8.8 | 0.1 | 24.6 |
| FT1 | gap of the wrong sign, towards the expected, close | 27,933 | -3.1 | -1.2 | 16.0 | -2.1 | -4.2 | 2/10 | -0.8 | -8.9 | 3.0 | -7.8 | -4.6 |
| FT1 | over twice the expected gap, faded, close | 26,839 | -13.7 | -5.1 | 16.4 | -14.0 | -13.5 | 1/10 | -27.1 | -7.2 | -7.9 | -6.5 | -22.6 |
| FT1 | at 10:00, close | 23,563 | 3.5 | 2.2 | 11.4 | 2.3 | 4.7 | 7/10 | 3.7 | 3.2 | 1.8 | -1.2 | 11.7 |
| FT1 | auction: over twice the expected gap, with it, open to close | 18,651 | 21.1 | 5.7 | 4.0 | 20.8 | 21.3 | 9/10 | 11.9 | 40.1 | 9.0 | 15.2 | 41.7 |
| FT1 | auction: over twice, next close | 18,651 | 23.8 | 5.6 | 4.3 | 22.9 | 24.9 | 9/10 | 16.1 | 39.9 | 18.1 | 16.6 | 37.8 |
| FT1 | **main: gap under half of the expected one, at 09:35, close** | 23,109 | 9.1 | 4.7 | 15.4 | 10.3 | 7.7 | 9/10 | 9.4 | 8.7 | 6.1 | 0.7 | 23.1 |
| FT1 | under half, ranks 1001-2000, close | 9,263 | 23.1 | 5.2 | 25.2 | 24.8 | 21.1 | 9/10 | 28.0 | 15.7 |  |  | 23.1 |
| FT1 | auction: under half, ranks 1001-2000, open to close | 3,091 | 3.8 | 0.5 | 4.6 | 11.6 | -1.3 | 4/10 | 2.4 | 5.4 |  |  | 3.8 |
| FT1 | gap about as expected (control), close | 42,460 | 5.6 | 3.6 | 14.6 | 8.4 | 1.9 | 8/10 | 4.9 | 6.9 | 1.5 | 0.5 | 16.2 |
| FT1 | auction: about as expected, open to close | 24,035 | -0.8 | -0.4 | 4.0 | 5.8 | -8.0 | 5/10 | -0.6 | -1.1 | -2.7 | -8.7 | 15.3 |
| FT1 | auction: no gap to speak of, open to close | 61,263 | 8.4 | 5.1 | 3.8 | 12.2 | 3.5 | 7/10 | 11.9 | 1.4 | 0.7 | -1.0 | 21.8 |
| FT1 | auction: another event's expectation (control), under half, open to close | 7,380 | 0.6 | 0.2 | 4.4 | -0.9 | 1.8 | 4/10 | 0.3 | 1.0 | 2.0 | -11.5 | 15.2 |
| FT1 | auction: under half of the expected gap at 09:25, open to close | 9,961 | 1.0 | 0.3 | 4.3 | 0.1 | 2.1 | 3/10 | 0.7 | 1.3 | 6.8 | -10.2 | 3.8 |
| FT1 | control: over twice another event's expectation, with it, open to close | 11,892 | 7.7 | 1.6 | 4.3 | 14.5 | 0.2 | 6/10 | 5.2 | 15.1 | -6.9 | 12.6 | 21.3 |
| FT1 | control: gap over 1 night, no event, with it, open to close | 200,598 | -1.6 | -0.9 | 3.7 | -0.7 | -2.7 | 4/10 | -4.7 | 2.3 | -4.8 | 0.1 | 4.7 |
| FT1 | control: gap over 1 night, event of unclear direction, with it, open to close | 13,977 | 9.2 | 2.3 | 4.0 | 10.3 | 6.2 | 7/10 | -5.0 | 26.4 | 3.4 | 11.6 | 26.2 |
| FT1 | control: gap over 1 night, under twice the expected, open to close | 20,256 | -1.4 | -0.6 | 4.0 | 5.8 | -9.5 | 4/10 | -1.7 | -1.0 | -3.0 | -12.6 | 15.2 |
| FT1 | gap over 1 night and over twice the expected, open to close | 18,651 | 21.1 | 5.7 | 4.0 | 20.8 | 21.3 | 9/10 | 11.9 | 40.1 | 9.0 | 15.2 | 41.7 |
| FT1 | gap over 1 night and over twice the expected, out at 11:00 | 18,651 | 15.6 | 4.7 | 9.9 | 12.6 | 19.2 | 9/10 | 11.4 | 24.5 | 12.4 | 14.6 | 20.6 |
