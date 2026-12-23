# Runs repeated after the data repair (2026-12-22)

*2012-2021 only. Two repairs matter here: limit-on-close fills are now hedged at the fund's close instead of the next open, and the auction records of
28 March to 22 April 2016 are right. The rules are unchanged. These figures replace the ones in `intraday3/results_2012_2021.md` and `intraday4/results.md`.*

## Limit-on-close trades (idea S-08)

The old hedge left every trade open to the market's own night. That added bp in a rising decade and a lot of noise, so the old means were too high and
the old t values too low.

**What changed**
- **The plain versions are small.** Selling or buying any large deviation at the close earns 3 to 8 bp before costs of about 4: FL12, TS88, PF25 and PF4
  in their main form pay little or nothing after costs.
- **The effect is in closes with forced volume.** Fading the close pays when index changes or expiries bring much more volume than usual, and hardly otherwise:
  CF38's main variant earns 7.6 (t 5.1) and 11.4 for larger gaps, against 3.6 and 3.4 in ordinary closes; FL12's event days earn 11.1 (t 6.3)
  against 5.3 for all days. All of these were positive in 10 of 10 years and not weaker in 2018-2021.
- **CF38 and FL12's event days are one trade, not two**: the same closes, chosen by expected volume or by the calendar. FL43 (Russell day) is part of it.
- **Read the two periods as a description, not as proof.** All ten years were seen in the first run, and the best row of several variants is quoted.
  2022-2023 has not been looked at for any of them.

| Thesis | Variant | Trades | Old gross (t) | Gross bp | t | Cost | 2012-17 | 2018-21 | Years > 0 |
|---|---|---|---|---|---|---|---|---|---|
| FL12 | event days, no news | 22,132 | 7.9 (0.9) | **11.1** | 6.3 | 3.9 | 9.7 | 12.7 | 10/10 |
| FL12 | 2 sigma, next open **(main)** | 119,045 | 18.4 (1.9) | **5.3** | 3.5 | 3.8 | 5.8 | 4.9 | 10/10 |
| FL12 | no news since noon | 110,164 | 17.1 (1.8) | **4.9** | 3.0 | 3.9 | 5.4 | 4.5 | 9/10 |
| FL12 | next 10:00 | 119,045 | 19.9 (2.2) | **6.9** | 2.5 | 11.7 | 8.5 | 5.3 | 9/10 |
| FL12 | 3 sigma | 24,109 | 24.2 (1.0) | **7.6** | 2.1 | 3.9 | 6.3 | 8.7 | 8/10 |
| FL12 | next close | 119,045 | 18.5 (1.8) | **5.7** | 1.8 | 3.8 | 8.7 | 2.5 | 8/10 |
| TS88 | event days | 32,461 | 1.1 (0.1) | **7.6** | 5.2 | 3.9 | 6.1 | 9.6 | 9/10 |
| TS88 | 2.5 units, no news, next open **(main)** | 206,411 | 10.6 (2.1) | **2.8** | 3.2 | 3.8 | 3.6 | 1.9 | 8/10 |
| TS88 | 3.5 units | 69,970 | 16.5 (1.7) | **3.3** | 2.2 | 3.9 | 4.7 | 1.7 | 9/10 |
| TS88 | next 10:00 | 206,411 | 9.5 (1.9) | **1.7** | 1.4 | 7.7 | 3.0 | 0.2 | 8/10 |
| FL43 | limit on close, near the 1000/2000 line | 197 | 29.0 (3.9) | **16.8** | 4.5 | 3.4 | 11.4 | 23.3 | 9/10 |
| FL43 | limit on close, 3 sigma, Monday's open **(main)** | 716 | 22.6 (2.2) | **13.3** | 2.1 | 3.6 | 17.3 | 8.7 | 9/10 |
| FL43 | limit on close, ranks 1-1000 | 245 | 18.3 (1.4) | **16.2** | 2.0 | 3.6 | 17.8 | 13.7 | 8/10 |
| FL43 | limit on close, 3 sessions | 716 | 46.6 (1.5) | **37.3** | 1.4 | 4.0 | 38.8 | 35.6 | 6/10 |
| FL43 | limit on close, Monday's close | 716 | 32.4 (1.3) | **23.1** | 1.1 | 3.6 | 41.4 | 1.7 | 7/10 |
| PF25 | 1.5 units, against the stretch, next open **(main)** | 19,765 | 7.7 (2.4) | **4.1** | 4.5 | 3.9 | 5.6 | 1.8 | 8/10 |
| PF25 | 2.5 units, against the stretch | 7,007 | 11.0 (1.7) | **5.5** | 3.1 | 4.1 | 7.9 | 2.0 | 7/10 |
| PF25 | 1.5 units, not stretched (control) | 119,806 | 4.8 (2.1) | **1.4** | 2.8 | 4.0 | 2.0 | 0.6 | 8/10 |
| PF25 | 2.5 units, not stretched (control) | 37,510 | 8.5 (1.7) | **1.2** | 1.2 | 4.1 | 2.1 | 0.0 | 6/10 |
| PF25 | 1.5 units, against, next close | 19,765 | 5.0 (1.5) | **1.6** | 1.0 | 3.9 | 1.8 | 1.4 | 5/10 |
| PF25 | 1.5 units, with the stretch, next open | 21,933 | 3.4 (1.7) | **-0.1** | -0.1 | 3.9 | -1.0 | 1.3 | 6/10 |
| CF38 | Russell and quarterly expiry | 24,849 | 16.0 (2.6) | **10.6** | 5.4 | 3.5 | 9.2 | 12.5 | 10/10 |
| CF38 | 2.5 gaps | 16,139 | 8.1 (0.9) | **11.4** | 5.3 | 3.8 | 8.5 | 16.0 | 10/10 |
| CF38 | expected over 2 times normal, 1.5 gaps, next open **(main)** | 51,233 | 7.0 (1.2) | **7.6** | 5.1 | 3.7 | 5.4 | 11.6 | 10/10 |
| CF38 | expected 1.3 to 2 times | 46,924 | 8.0 (1.4) | **6.7** | 4.5 | 3.9 | 6.1 | 7.4 | 10/10 |
| CF38 | expected under 1.1 (control), 1.5 gaps | 327,709 | 10.6 (2.4) | **3.6** | 4.1 | 3.8 | 3.3 | 3.9 | 10/10 |
| CF38 | ranks 1-1000 | 25,820 | 3.1 (0.5) | **6.4** | 3.9 | 3.8 | 4.7 | 9.6 | 10/10 |
| CF38 | month ends | 25,761 | -0.7 (-0.1) | **5.1** | 2.4 | 3.9 | 2.9 | 10.7 | 8/10 |
| CF38 | expected under 1.1 (control), 2.5 gaps | 65,396 | 23.3 (1.8) | **3.4** | 1.4 | 3.8 | 2.4 | 4.7 | 8/10 |
| CF38 | next close | 51,233 | 5.4 (0.7) | **6.1** | 1.4 | 3.7 | 5.4 | 7.2 | 7/10 |
| CF38 | announced S&P 500 changes | 108 | -79.4 (-1.2) | **-80.1** | -1.2 | 3.8 | -150.1 | -1.8 | 3/10 |
| CF38 | plain days, large expected auction | 287 | -15.3 (-1.4) | **-37.9** | -1.3 | 4.0 | -88.6 | -13.8 | 3/10 |
| PF4 | against the industry's NYSE jump, limit half a unit away, next open **(main)** | 11,251 | 31.6 (1.8) | **7.0** | 2.3 | 4.3 | 7.3 | 5.7 | 6/10 |
| PF4 | next close | 11,251 | 41.3 (2.0) | **16.8** | 2.2 | 4.3 | 19.2 | 8.9 | 6/10 |
| PF4 | limit at the last price | 16,718 | 26.0 (2.1) | **4.8** | 1.8 | 4.2 | 4.2 | 5.9 | 6/10 |
| PF4 | 1.5 deviations | 55,971 | 7.3 (1.8) | **1.8** | 1.8 | 4.2 | 1.9 | 1.6 | 7/10 |
| PF4 | move of the minutes before NYSE's publication (control) | 9,547 | 2.6 (0.1) | **3.5** | 1.1 | 4.2 | 6.0 | -2.0 | 6/10 |
| PF4 | whole market's NYSE jump | 19,231 | -0.4 (-0.0) | **2.6** | 0.9 | 4.3 | 1.9 | 4.1 | 5/10 |

2012-17 and 2018-21 are the yearly means weighted by trades. PF4's market-on-close rows use no limit and did not change by more than 1.5 bp.

## The trades of the paper book

LL25, LL21, EV111, EV110 (both holding periods), EV122 and EV39 have exactly the same trades as before, and their means moved by 0.1 bp at most. EV12 has
7,154 trades (7,151), LL58 1,197 (1,196). The reference files in `data/research/intraday/r3/book/` are new; the old ones are in `book_before_repair/`.

## Still to run again

PF12, PF16 and the control of CF25 used "all flow less retail" (fault 3c). Besides mixing two ways of signing, that measure took off odd lots that were never in
the total. The clean fields (`rules/_flow_clean.py`) and the runs (`rules/f311_flow_without_retail.py`) are ready and wait for the third pass over
the trade files.
