# Veyra raw data quality report

Generated 2026-12-09 16:47 from `C:\Users\diego\Documents\Dev\Veyra\data\raw`.

## Grouped daily bars (unadjusted)

- Range on disk: **2004-01-01 → 2026-12-08**; 5,984 weekday files; **5,770 trading days**; 214 empty weekdays.
- Empty weekdays that are NYSE holidays or special closures: 214.
- **Empty weekdays NOT explained by the NYSE calendar (possible missing data): 0** 
- NYSE holidays that nevertheless have bars: 0 
- Weekdays in range with no file at all: 0


### Tickers per day, by year

| year | trading_days | min_tickers | median_tickers | max_tickers |
|---|---|---|---|---|
| 2,004 | 252 | 7,193 | 7,677 | 7,846 |
| 2,005 | 252 | 7,178 | 7,676 | 7,799 |
| 2,006 | 251 | 7,283 | 7,695 | 7,862 |
| 2,007 | 251 | 7,466 | 7,854 | 8,057 |
| 2,008 | 253 | 7,365 | 7,874 | 8,194 |
| 2,009 | 252 | 7,198 | 7,489 | 7,737 |
| 2,010 | 252 | 7,033 | 7,438 | 7,607 |
| 2,011 | 252 | 7,034 | 7,451 | 7,679 |
| 2,012 | 250 | 6,987 | 7,400 | 7,540 |
| 2,013 | 252 | 7,208 | 7,428 | 7,628 |
| 2,014 | 252 | 7,515 | 7,699 | 7,886 |
| 2,015 | 252 | 7,590 | 7,848 | 8,086 |
| 2,016 | 252 | 7,601 | 7,847 | 8,000 |
| 2,017 | 251 | 7,714 | 7,926 | 8,121 |
| 2,018 | 251 | 7,907 | 8,095 | 8,409 |
| 2,019 | 252 | 8,211 | 8,354 | 8,545 |
| 2,020 | 253 | 8,396 | 8,626 | 9,341 |
| 2,021 | 252 | 9,345 | 10,427 | 11,078 |
| 2,022 | 251 | 10,396 | 11,035 | 11,454 |
| 2,023 | 250 | 10,056 | 10,500 | 10,964 |
| 2,024 | 252 | 10,307 | 10,460 | 10,781 |
| 2,025 | 250 | 10,718 | 11,123 | 11,747 |
| 2,026 | 235 | 11,678 | 12,247 | 12,854 |


### Bar sanity checks (all rows)

| rows | null_close | close_le_0 | high_lt_low | close_outside_hl | open_outside_hl | volume_le_0 | null_vwap | null_transactions | distinct_tickers |
|---|---|---|---|---|---|---|---|---|---|
| 49,673,900 | 0 | 2 | 0 | 0 | 0 | 4 | 6 | 4 | 36,393 |


### Large unadjusted moves (|close/prev_close| > 1.5x or < 0.5x, prev-day $vol ≥ $5M)

A move on a known split date is expected in unadjusted data. Unexplained moves are either real (bankruptcies, buyouts, biotech readouts) or a split missing from the splits data.

| year | big_moves | explained_by_split | unexplained |
|---|---|---|---|
| 2,004 | 96 | 53 | 43 |
| 2,005 | 96 | 60 | 36 |
| 2,006 | 129 | 76 | 53 |
| 2,007 | 197 | 52 | 145 |
| 2,008 | 250 | 43 | 207 |
| 2,009 | 127 | 12 | 115 |
| 2,010 | 124 | 44 | 80 |
| 2,011 | 120 | 56 | 64 |
| 2,012 | 99 | 44 | 55 |
| 2,013 | 108 | 42 | 66 |
| 2,014 | 144 | 58 | 86 |
| 2,015 | 149 | 60 | 89 |
| 2,016 | 160 | 49 | 111 |
| 2,017 | 161 | 51 | 110 |
| 2,018 | 195 | 44 | 151 |
| 2,019 | 163 | 25 | 138 |
| 2,020 | 593 | 72 | 521 |
| 2,021 | 518 | 68 | 450 |
| 2,022 | 394 | 75 | 319 |
| 2,023 | 379 | 54 | 325 |
| 2,024 | 601 | 113 | 488 |
| 2,025 | 877 | 111 | 766 |
| 2,026 | 992 | 201 | 791 |

Largest unexplained moves:

| date | ticker | prev_close | close | ratio | split_ratio |
|---|---|---|---|---|---|
| 2010-05-28 | ZYSZZ | 200,000 | 0.0001 | 5e-10 |  |
| 2010-02-08 | AAZST | 8,000 | 0.0001 | 1.25e-08 |  |
| 2010-04-07 | AAZST | 8,000 | 0.0001 | 1.25e-08 |  |
| 2010-02-11 | AAZST | 200,000 | 0.73 | 3.65e-06 |  |
| 2007-09-24 | AAZST | 200,000 | 1 | 5e-06 |  |
| 2007-08-13 | ZYYZZ | 200,000 | 1.45 | 7.25e-06 |  |
| 2008-03-18 | AAZST | 10,000 | 0.1 | 1e-05 |  |
| 2008-12-22 | AAZST | 200,000 | 4 | 2e-05 |  |
| 2010-05-25 | AAZST | 200,000 | 9 | 4.5e-05 |  |
| 2007-06-01 | AAZST | 200,000 | 18 | 9e-05 |  |
| 2007-03-21 | Z | 1,026 | 0.1 | 9.746e-05 |  |
| 2009-09-14 | MJZST | 10,000 | 1 | 0.0001 |  |
| 2008-09-22 | PSTL | 200,000 | 24.83 | 0.0001242 |  |
| 2007-03-13 | Z | 200,000 | 25.35 | 0.0001268 |  |
| 2009-01-06 | CGZST | 7,000 | 1.1 | 0.0001571 |  |
| 2010-02-26 | AAZST | 200,000 | 72.16 | 0.0003608 |  |
| 2009-07-17 | YJZST | 10,000 | 4.03 | 0.000403 |  |
| 2021-04-14 | COIN | 0.145 | 328.3 | 2,264 |  |
| 2007-04-19 | AAZST | 200,000 | 94.8 | 0.000474 |  |
| 2008-09-29 | WB | 10 | 0.01 | 0.001 |  |
| 2008-12-26 | AAZST | 8,000 | 14 | 0.00175 |  |
| 2007-07-16 | AAZST | 10,000 | 18 | 0.0018 |  |
| 2021-05-18 | GPOR | 0.1383 | 72.95 | 527.5 |  |
| 2007-08-07 | AAZST | 200,000 | 543.9 | 0.00272 |  |
| 2007-09-13 | AAZST | 543.9 | 200,000 | 367.7 |  |

## Ticker reference data

### Point-in-time snapshots

275 month-end snapshots (2004-01-30 → 2026-11-30). Year-end snapshot shown per year:

| snapshot_date | all_types | CS | ADRC_OS | ETF | type_null | CS_no_figi | CS_no_cik |
|---|---|---|---|---|---|---|---|
| 2004-12-31 | 8,186 | 2,632 | 0 | 88 | 4,428 | 1,599 | 219 |
| 2005-12-30 | 8,189 | 2,643 | 0 | 91 | 4,389 | 1,559 | 199 |
| 2006-12-29 | 8,217 | 2,625 | 0 | 159 | 4,386 | 1,454 | 132 |
| 2007-12-31 | 8,312 | 2,567 | 0 | 269 | 4,510 | 1,354 | 97 |
| 2008-12-31 | 7,235 | 3,143 | 0 | 25 | 3,131 | 1,716 | 112 |
| 2009-12-31 | 7,850 | 3,003 | 0 | 36 | 2,905 | 1,526 | 96 |
| 2010-12-31 | 7,751 | 2,983 | 0 | 60 | 2,826 | 1,412 | 84 |
| 2011-12-30 | 7,857 | 2,980 | 0 | 67 | 2,702 | 1,320 | 64 |
| 2012-12-31 | 7,792 | 2,990 | 0 | 83 | 2,581 | 1,233 | 60 |
| 2013-12-31 | 7,887 | 3,019 | 0 | 106 | 2,627 | 1,162 | 54 |
| 2014-12-31 | 8,176 | 3,083 | 0 | 139 | 2,769 | 1,084 | 55 |
| 2015-12-31 | 8,382 | 3,040 | 0 | 187 | 2,879 | 943 | 52 |
| 2016-12-30 | 8,325 | 4,575 | 351 | 1,789 | 31 | 1,348 | 49 |
| 2017-12-29 | 8,487 | 4,540 | 360 | 1,910 | 52 | 1,044 | 41 |
| 2018-12-31 | 8,674 | 4,589 | 379 | 2,077 | 58 | 802 | 42 |
| 2019-12-31 | 8,870 | 4,553 | 404 | 2,204 | 83 | 610 | 33 |
| 2020-12-31 | 9,476 | 4,775 | 427 | 2,312 | 127 | 671 | 10 |
| 2021-12-31 | 11,740 | 5,717 | 454 | 2,703 | 162 | 785 | 17 |
| 2022-12-30 | 11,787 | 5,654 | 435 | 2,909 | 90 | 765 | 3 |
| 2023-12-29 | 11,102 | 5,338 | 422 | 3,213 | 0 | 751 | 11 |
| 2024-12-31 | 11,121 | 5,155 | 402 | 3,752 | 0 | 784 | 6 |
| 2025-12-31 | 12,126 | 5,231 | 380 | 4,613 | 0 | 1,013 | 6 |
| 2026-11-30 | 13,271 | 5,299 | 379 | 5,604 | 0 | 1,143 | 9 |


### Current ticker master (2026-12-09)

| status | type | n |
|---|---|---|
| active | ETF | 5,638 |
| active | CS | 5,287 |
| active | PFD | 419 |
| active | WARRANT | 410 |
| active | ADRC | 379 |
| active | UNIT | 297 |
| inactive | CS | 6,735 |
| inactive | WARRANT | 1,917 |
| inactive | PFD | 1,831 |
| inactive | ETF | 1,744 |
| inactive | UNIT | 1,161 |
| inactive | ADRC | 315 |

Inactive stock-type tickers by delisting year (survivorship check: these must exist back to 2004):

| delist_year | n |
|---|---|
|  | 214 |
| 2004 | 38 |
| 2005 | 80 |
| 2006 | 98 |
| 2007 | 141 |
| 2008 | 132 |
| 2009 | 205 |
| 2010 | 149 |
| 2011 | 107 |
| 2012 | 150 |
| 2013 | 158 |
| 2014 | 140 |
| 2015 | 158 |
| 2016 | 232 |
| 2017 | 372 |
| 2018 | 362 |
| 2019 | 392 |
| 2020 | 362 |
| 2021 | 504 |
| 2022 | 560 |
| 2023 | 733 |
| 2024 | 605 |
| 2025 | 545 |
| 2026 | 613 |


### Ticker events

- FIGIs queried: 8,450
- FIGIs with ≥1 event: 5,393
- FIGIs with ≥2 ticker_change events (an actual symbol change): 909

## Corporate actions

### Splits: 28,207 rows, 1978-10-25 → 2027-01-13

| adjustment_type | len |
|---|---|
| reverse_split | 16,162 |
| forward_split | 8,277 |
| stock_dividend | 3,768 |

Rows with execution_date ≥ 2004: 27,077


### Dividends: 738,026 rows, 2000-08-15 → 2027-12-02

| distribution_type | len |
|---|---|
| recurring | 583,268 |
| unknown | 134,870 |
| special | 13,389 |
| irregular | 5,068 |
| supplemental | 1,431 |

| null_cash_amount | cash_amount_le_0 | null_ex_date | null_adj_factor | non_usd |
|---|---|---|---|---|
| 0 | 0 | 0 | 129,170 | 127,583 |

## Financial statements

### income_statements: 433,015 rows

| timeframe | rows | ciks | first_period | last_period | median_lag_days | share_lag_gt_120d |
|---|---|---|---|---|---|---|
| annual | 53,123 | 5,371 | 2010-01-29 | 2026-10-31 | 781 | 0.9007 |
| quarterly | 194,307 | 4,790 | 2009-04-26 | 2026-11-01 | 403 | 0.9028 |
| trailing_twelve_months | 185,585 | 4,636 | 2010-01-30 | 2026-11-01 | 403 | 0.9012 |

### balance_sheets: 250,019 rows

| timeframe | rows | ciks | first_period | last_period | median_lag_days | share_lag_gt_120d |
|---|---|---|---|---|---|---|
| annual | 53,129 | 5,395 | 2010-01-29 | 2026-10-31 | 424 | 0.9771 |
| quarterly | 196,890 | 5,556 | 2009-04-30 | 2026-11-01 | 40 | 0.296 |

### cash_flow_statements: 432,071 rows

| timeframe | rows | ciks | first_period | last_period | median_lag_days | share_lag_gt_120d |
|---|---|---|---|---|---|---|
| annual | 53,020 | 5,358 | 2010-01-29 | 2026-10-31 | 781 | 0.9005 |
| quarterly | 193,981 | 4,764 | 2009-04-26 | 2026-11-01 | 403 | 0.9001 |
| trailing_twelve_months | 185,070 | 4,634 | 2010-01-30 | 2026-11-01 | 403 | 0.8983 |


`lag_days` = filing_date − period_end. A long lag means `filing_date` is a later filing (e.g. next year's 10-Q that repeats the period), not when the numbers were first public. Phase 2 must use original filing dates from the filing index.


## SEC filing index: 789,568 rows, 2003-01-02 → 2026-12-04

| form_type | len |
|---|---|
| 10-Q | 505,611 |
| 10-K | 190,340 |
| 10-K/A | 34,343 |
| 10-Q/A | 30,639 |
| 20-F | 19,839 |
| 20-F/A | 4,121 |
| 40-F | 3,449 |
| 40-F/A | 598 |
| 10-KT | 502 |
| 10-QT | 126 |

Rows with null ticker: 310,914 (39%); join on CIK.

## Clean layer: security master

- 35,825 securities from 41,675 ticker segments; 4,875 securities span more than one ticker.


### Segment breaks (a reused ticker starts a new security)

| break_reason | len |
|---|---|
| owner_change | 3,767 |
| price_jump | 726 |
| interleaved | 384 |
| long_gap | 315 |
| long_gap+price_jump | 90 |

### Links (one security continues under a new ticker)

| link_reason | len |
|---|---|
| same_cik | 2,415 |
| same_figi | 974 |
| price_continuity | 912 |
| interleaved | 768 |
| figi_event | 394 |
| name_match | 384 |
| ex_distribution | 3 |


### Inferred security type

| type | type_source | len |
|---|---|---|
| CS | snapshot_2016+ | 9,446 |
| ETF | snapshot_2016+ | 7,275 |
| CS | default_named | 4,141 |
| UNKNOWN | none | 2,142 |
| WARRANT | snapshot_2016+ | 2,045 |
| CS | snapshot_pre2016 | 1,835 |
| UNIT | snapshot_2016+ | 1,353 |
| SP | snapshot_pre2016 | 1,284 |
| PFD | snapshot_2016+ | 1,047 |
| ADRC | snapshot_2016+ | 641 |
| FUND | snapshot_2016+ | 568 |
| PFD | snapshot_pre2016 | 530 |
| SP | snapshot_2016+ | 514 |
| RIGHT | snapshot_2016+ | 424 |
| PFD | name_pattern | 407 |
| ADRC | name_pattern | 376 |
| ETF | snapshot_index_label | 344 |
| WARRANT | name_pattern | 303 |
| ETN | snapshot_2016+ | 275 |
| WARRANT | snapshot_pre2016 | 135 |
| ETS | snapshot_2016+ | 134 |
| TEST | ticker_pattern | 103 |
| ETV | snapshot_2016+ | 97 |
| INDEX | snapshot_2016+ | 95 |
| ETF | name_pattern | 92 |


### Securities trading on each year's last session, by inferred type

| date | CS_trading | ADRC_trading | ETF_trading | CS_dv_ge_20M | unknown_or_test |
|---|---|---|---|---|---|
| 2004-12-31 | 5,757 | 389 | 186 | 499 | 19 |
| 2005-12-30 | 5,776 | 388 | 234 | 656 | 13 |
| 2006-12-29 | 5,745 | 378 | 359 | 789 | 19 |
| 2007-12-31 | 5,684 | 336 | 575 | 952 | 15 |
| 2008-12-31 | 5,338 | 326 | 679 | 814 | 24 |
| 2009-12-31 | 4,946 | 315 | 774 | 691 | 5 |
| 2010-12-31 | 4,802 | 335 | 881 | 728 | 4 |
| 2011-12-30 | 4,691 | 340 | 1,032 | 737 | 4 |
| 2012-12-31 | 4,555 | 336 | 1,142 | 963 | 9 |
| 2013-12-31 | 4,591 | 334 | 1,206 | 1,016 | 26 |
| 2014-12-31 | 4,730 | 338 | 1,299 | 1,109 | 31 |
| 2015-12-31 | 4,731 | 345 | 1,416 | 1,090 | 31 |
| 2016-12-30 | 4,545 | 333 | 1,618 | 1,095 | 4 |
| 2017-12-29 | 4,529 | 346 | 1,764 | 1,211 | 1 |
| 2018-12-31 | 4,587 | 359 | 1,987 | 1,229 | 2 |
| 2019-12-31 | 4,532 | 377 | 2,128 | 1,264 | 0 |
| 2020-12-31 | 4,819 | 407 | 2,241 | 1,414 | 0 |
| 2021-12-31 | 5,636 | 433 | 2,598 | 1,347 | 0 |
| 2022-12-30 | 5,584 | 407 | 2,889 | 1,258 | 0 |
| 2023-12-29 | 5,241 | 400 | 3,215 | 1,398 | 0 |
| 2024-12-31 | 5,112 | 381 | 3,719 | 1,585 | 0 |
| 2025-12-31 | 5,163 | 367 | 4,576 | 1,702 | 0 |
| 2026-12-08 | 5,154 | 374 | 5,637 | 1,821 | 18 |


## Clean layer: price adjustments

| event | all | liquid_(dv>=$20M) |
|---|---|---|
| bad closes repaired | 1,840 | 57 |
| inferred splits | 177 | 23 |
| Massive split records rejected | 115 | 17 |
| suspect returns (>5x, unexplained) | 2,107 | 342 |
| dividends rejected (contradicted by the price) | 32 | 2 |
| derived spinoff factors | 81 | 65 |

Inferred splits on liquid names (review these):

| date | ticker | prev_close | close | close_clean | split_factor | ret |
|---|---|---|---|---|---|---|
| 2004-03-15 | CTX | 112.8 | 56.62 | 56.62 | 2 | 0.004257 |
| 2004-05-13 | DNA | 121.8 | 61.35 | 61.35 | 2 | 0.006976 |
| 2004-07-12 | URBN | 58.01 | 29.08 | 29.08 | 2 | 0.002586 |
| 2005-06-01 | WLP | 133 | 66.61 | 66.61 | 2 | 0.001654 |
| 2005-08-30 | SPF | 82.7 | 41.78 | 41.78 | 2 | 0.0104 |
| 2006-05-16 | ACI | 100 | 50.1 | 50.1 | 2 | 0.002 |
| 2006-06-15 | LUK | 57.8 | 28.97 | 28.97 | 2 | 0.002422 |
| 2006-10-18 | SAY | 43.68 | 22.1 | 22.1 | 2 | 0.0119 |
| 2007-07-31 | CTRP | 76.83 | 38.55 | 38.55 | 2 | 0.003514 |
| 2008-05-27 | WFT | 84.48 | 42.87 | 42.87 | 2 | 0.01491 |
| 2008-12-22 | GW | 6.36 | 3.14 | 3.14 | 2 | -0.01258 |
| 2010-07-01 | STR | 45.49 | 15.22 | 15.22 | 3 | 0.003737 |
| 2012-10-01 | TYC | 56.26 | 28.5 | 28.5 | 2 | 0.01315 |
| 2013-05-24 | DF | 20.41 | 10.1 | 10.1 | 2 | -0.01029 |
| 2014-04-03 | GOOG | 1,135 | 569.7 | 569.7 | 2 | 0.003859 |
| 2014-06-18 | UFS | 86.93 | 43.88 | 43.88 | 2 | 0.009548 |
| 2014-07-10 | ALK | 96.86 | 49.01 | 49.01 | 2 | 0.01198 |
| 2014-08-07 | DISCA | 83.02 | 40.98 | 40.98 | 2 | -0.01289 |
| 2014-08-28 | RKT | 95.99 | 48.26 | 48.26 | 2 | 0.005521 |
| 2016-07-01 | HTZ | 11.07 | 43.87 | 43.87 | 0.25 | -0.009259 |
| 2016-09-08 | TIVO | 11.34 | 22.59 | 22.59 | 0.5 | -0.003968 |
| 2026-04-28 | VISN | 19.53 | 9.9 | 9.9 | 2 | 0.01382 |
| 2026-11-11 | CORD | 6.425 | 3.24 | 3.24 | 2 | 0.00856 |

Rejected Massive split records on liquid names:

| date | ticker | prev_close | close | k_api | ret |
|---|---|---|---|---|---|
| 2004-07-01 | VVI | 27.01 | 26.61 | 1 | -0.01481 |
| 2004-09-20 | ALE | 26.68 | 26.55 | 1 | -0.004873 |
| 2004-11-22 | VIP | 122.3 | 123 | 1 | 0.005313 |
| 2004-12-06 | PLT | 43.45 | 43.01 | 1 | -0.01013 |
| 2004-12-17 | DV | 16.95 | 17.02 | 1 | 0.00413 |
| 2006-05-16 | HOC | 76.73 | 80.19 | 1 | 0.04509 |
| 2006-07-10 | MNST | 38.68 | 37.76 | 1 | -0.02378 |
| 2007-08-16 | LTM | 52.88 | 51.88 | 1 | -0.01891 |
| 2010-11-09 | VXZ | 69.12 | 69.84 | 1 | 0.01042 |
| 2013-06-17 | THRX | 36.04 | 35.41 | 1 | -0.01748 |
| 2014-07-03 | HCN | 62.34 | 61.92 | 1 | -0.006737 |
| 2016-07-01 | HRI | 34.4 | 33.05 | 1 | -0.03924 |
| 2016-09-22 | TOT | 47.14 | 47.59 | 1 | 0.02375 |
| 2017-03-15 | TOT | 49.2 | 49.64 | 1 | 0.02213 |
| 2018-07-16 | SPB | 82.95 | 79.6 | 1 | -0.04039 |
| 2019-03-15 | TOT | 58.37 | 57.82 | 1 | 0.002869 |
| 2024-01-31 | SIG | 101 | 99.48 | 1 | -0.01515 |

Suspect returns on liquid names (not corrected; downstream must not hold positions across them):

| date | ticker | prev_close | close | close_clean | split_factor | ret |
|---|---|---|---|---|---|---|
| 2025-04-09 | FMTO | 2.81 | 0.0536 | 0.0536 | 1 | -0.9809 |
| 2025-01-30 | CLEU | 7.75 | 0.1482 | 0.1482 | 1 | -0.9809 |
| 2025-12-10 | WOK | 5.57 | 0.19 | 0.19 | 1 | -0.9659 |
| 2024-08-28 | WTO | 2.23 | 0.085 | 0.085 | 1 | -0.9619 |
| 2026-12-04 | RETO | 10.37 | 0.408 | 0.408 | 1 | -0.9607 |
| 2024-10-25 | TWG | 13.5 | 0.5396 | 0.5396 | 1 | -0.96 |
| 2022-09-01 | ATXG | 656.5 | 30 | 30 | 1 | -0.9543 |
| 2022-10-04 | BHVN | 151.8 | 8.3 | 8.3 | 1 | -0.9453 |
| 2022-10-24 | TCDA | 10.88 | 0.6002 | 0.6002 | 1 | -0.9448 |
| 2008-09-15 | LEH | 3.65 | 0.21 | 0.21 | 1 | -0.9425 |
| 2025-06-26 | OST | 9.02 | 0.55 | 0.55 | 1 | -0.939 |
| 2026-12-03 | JEM | 31.94 | 2.02 | 2.02 | 1 | -0.9368 |
| 2023-08-24 | BETR | 17.44 | 1.15 | 1.15 | 1 | -0.9341 |
| 2024-06-17 | AVTE | 24.62 | 1.65 | 1.65 | 1 | -0.933 |
| 2025-10-07 | YYAI | 2.51 | 0.18 | 0.18 | 1 | -0.9283 |
| 2014-10-06 | GTAT | 11.05 | 0.8 | 0.8 | 1 | -0.9276 |
| 2008-07-01 | SSP | 41.54 | 3.01 | 3.01 | 1 | -0.9275 |
| 2025-07-08 | PHH | 41.01 | 2.99 | 2.99 | 1 | -0.9271 |
| 2024-12-09 | EQC | 20.39 | 1.5 | 1.5 | 1 | -0.9264 |
| 2024-08-23 | UBXG | 31.9 | 2.35 | 2.35 | 1 | -0.9263 |
| 2026-04-24 | CHSN | 2.49 | 0.1837 | 0.1837 | 1 | -0.9262 |
| 2018-02-06 | XIV | 99 | 7.35 | 7.35 | 1 | -0.9258 |
| 2025-12-01 | PAVS | 1.05 | 0.078 | 0.078 | 1 | -0.9257 |
| 2026-09-28 | XHLD | 12.95 | 0.978 | 0.978 | 1 | -0.9245 |
| 2018-09-21 | GTXI | 23.29 | 1.8 | 1.8 | 1 | -0.9227 |
| 2024-05-21 | CTNT | 14.76 | 1.18 | 1.18 | 1 | -0.9201 |
| 2024-09-16 | JBDI | 26.45 | 2.13 | 2.13 | 1 | -0.9195 |
| 2019-06-05 | IFRX | 37.29 | 3.06 | 3.06 | 1 | -0.9179 |
| 2026-10-14 | WFF | 2.12 | 0.175 | 0.175 | 1 | -0.9175 |
| 2018-03-28 | EDGE | 15.59 | 1.31 | 1.31 | 1 | -0.916 |
| 2026-05-06 | EZGO | 1.9 | 0.16 | 0.16 | 1 | -0.9158 |
| 2026-06-30 | YHC | 0.93 | 0.079 | 0.079 | 1 | -0.9151 |
| 2022-11-07 | HUDI | 180 | 15.81 | 15.81 | 1 | -0.9122 |
| 2026-08-10 | SION | 51.04 | 4.5 | 4.5 | 1 | -0.9118 |
| 2021-10-08 | MIC | 40.7 | 3.71 | 3.71 | 1 | -0.9088 |
| 2024-11-27 | PGHL | 107.4 | 1.65 | 1.65 | 1 | -0.9079 |
| 2024-12-18 | XCH | 23.33 | 2.15 | 2.15 | 1 | -0.9078 |
| 2026-07-20 | LBGJ | 2.41 | 0.2223 | 0.2223 | 1 | -0.9078 |
| 2025-07-14 | RYET | 20.22 | 1.9 | 1.9 | 1 | -0.906 |
| 2026-05-14 | TDIC | 23.05 | 0.8 | 0.8 | 1 | -0.904 |


### Total-return sanity check

| security | from | to | price_x | total_return_x | price_cagr | tr_cagr |
|---|---|---|---|---|---|---|
| SPY@2004-01-02 | 2004-01-02 | 2026-12-08 | 6.512 | 9.784 | 0.08514 | 0.1046 |
| AAPL@2004-01-02 | 2004-01-02 | 2026-12-08 | 933.9 | 1,116 | 0.3475 | 0.358 |
| MSFT@2004-01-02 | 2004-01-02 | 2026-12-08 | 17.39 | 28.39 | 0.1326 | 0.1571 |
| KO@2004-01-02 | 2004-01-02 | 2026-12-08 | 3.855 | 7.611 | 0.06061 | 0.09254 |


_Cross-sectional checks use bars from 2004-01-02 on; `veyra validate` compares against Massive's own adjusted series (reports/validation.md)._

## Universe: top 1000 US common stocks

- 264 monthly formations, 2004-12-31 to 2026-11-30; 2,873 securities were members at some point.
- Rules: type CS, not an ADR or fund, not a REIT (SIC 6798) or partnership, close >= $5, >= 50/60 and >= 240/252 sessions traded, no suspect return in 60 sessions; ranked by 60-session median dollar volume; members stay while ranked <= 1200.


### By year

`adv_share` is the members' share of all eligible dollar volume. Exits: `no_bar` = stopped trading (merger, delisting, halt); `rule` = became ineligible (mostly price < $5); `rank` = fell below the buffer.

| year | eligible_dec | min_adv_$m_dec | adv_share_dec | entries | exit_no_bar | exit_rank | exit_rule |
|---|---|---|---|---|---|---|---|
| 2005 | 3,749 | 9.7 | 0.908 | 159 | 51 | 84 | 24 |
| 2006 | 3,854 | 11.5 | 0.905 | 179 | 64 | 95 | 20 |
| 2007 | 3,601 | 14.8 | 0.926 | 180 | 85 | 84 | 11 |
| 2008 | 2,717 | 9.1 | 0.957 | 245 | 43 | 87 | 115 |
| 2009 | 3,023 | 8.5 | 0.941 | 125 | 19 | 58 | 48 |
| 2010 | 3,160 | 9.7 | 0.937 | 113 | 37 | 53 | 23 |
| 2011 | 2,947 | 10 | 0.942 | 119 | 42 | 52 | 25 |
| 2012 | 2,923 | 9.2 | 0.945 | 99 | 39 | 34 | 26 |
| 2013 | 3,129 | 12.9 | 0.924 | 99 | 28 | 50 | 21 |
| 2014 | 3,081 | 16.6 | 0.924 | 122 | 28 | 65 | 29 |
| 2015 | 3,029 | 14.8 | 0.926 | 150 | 63 | 51 | 36 |
| 2016 | 3,008 | 15.9 | 0.923 | 124 | 55 | 37 | 32 |
| 2017 | 2,975 | 18.4 | 0.92 | 114 | 47 | 49 | 18 |
| 2018 | 2,847 | 20.2 | 0.937 | 102 | 42 | 45 | 15 |
| 2019 | 2,928 | 16.7 | 0.929 | 101 | 39 | 41 | 21 |
| 2020 | 3,113 | 21.2 | 0.939 | 132 | 37 | 63 | 32 |
| 2021 | 3,328 | 25.1 | 0.937 | 115 | 28 | 71 | 16 |
| 2022 | 3,161 | 22.5 | 0.937 | 141 | 36 | 63 | 42 |
| 2023 | 3,131 | 24.8 | 0.943 | 98 | 31 | 41 | 26 |
| 2024 | 3,117 | 31 | 0.939 | 91 | 20 | 53 | 18 |
| 2025 | 3,095 | 43.1 | 0.938 | 108 | 31 | 56 | 21 |
| 2026 | 2,972 | 51.7 | 0.937 | 125 | 32 | 62 | 31 |


### Why members left (all months)

| why | len |
|---|---|
| rank | 1,294 |
| no_bar | 897 |
| price | 623 |
| reit | 17 |
| suspect_return | 6 |
| partnership | 2 |
| ticker_suffix | 1 |
| history | 1 |


### Exclusions at the latest formation (2026-11-30)

| reason | len |
|---|---|
| eligible | 2,972 |
| price | 1,612 |
| history | 379 |
| reit | 125 |
| partnership | 48 |
| suspect_return | 4 |
| thin_trading | 2 |
| ticker_suffix | 1 |
| adr | 1 |


### Share classes of one company in the same month

Both classes are kept (e.g. GOOG/GOOGL); research code should treat them as one company where that matters.

| cik | ticker |
|---|---|
| 0001652044 | GOOGL, GOOG |
| 0001754301 | FOXA, FOX |
| 0001067983 | BRK.B, BRK.A |
