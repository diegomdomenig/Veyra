# r2_ea24_surp_carry_next_window__pre5

EA24: the latest release's SZ (own scale) held from X - 5 to X - 2 only (X: the next fiscal quarter's release date a year earlier + 364 days), ended by any release; the run-up before the expected date; ranked.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.78** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.77 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.73 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 14% / 28% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.25 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0056 / 1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / -0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 52% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.05 | 0.54 |
| residual Sharpe after momentum and reversal | 0.77 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.56 |
| rank IC x 100 | 0.13 | 0.16 |
| IC t-stat | 2.25 | 2.62 |
| P&L t-stat, gross, unsmoothed | -0.15 | 1.79 |
| Sharpe, gross, best-net half-life | 0.78 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.78 | **0.77** | 0.12 | -0.04 | 0.17 |
| unsmoothed (h0) | -0.05 | -0.05 | -0.02 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.15 | -0.11 | 0.07 | -0.02 | -0.06 | 0.34 | 0.10 | 0.14 | 0.11 | -0.19 | -0.18 | -0.01 | -0.13 | 0.14 | 0.19 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | -0.05 | -6.14% | 5.77% | 45.8% |
| 2 | -0.81 | -0.26 | -4.24% | 2.75% | 21.8% |
| 5 | -1.07 | -0.33 | -2.79% | 1.77% | 14.0% |
| 10 | -0.44 | 0.44 | -0.69% | 1.20% | 9.6% |
| 20 | 0.02 | 0.60 | 0.03% | 0.60% | 4.7% |
| 40 | 0.26 | 0.73 | 0.36% | 0.45% | 3.5% |
| 60 | 0.35 | 0.78 | 0.49% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.01 | -0.04 | -0.11 | -0.05 | -0.02 | 0.02 | 0.07 | -0.00 | 0.00 | 0.10 | 0.14 | 0.13 | 0.13 | 0.11 | 0.16 | 0.15 | 0.17 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.03 | 1.03 | 0.57 | 0.19 | -0.45 | 1.03 | 0.57 |
| 2014 | 0.15 | 1.56 | 0.96 | -0.07 | -1.28 | 1.56 | 0.96 |
| 2015 | 0.32 | 1.82 | 1.36 | 1.76 | 0.37 | 1.82 | 1.36 |
| 2016 | 0.13 | -1.61 | -2.06 | -1.55 | -2.85 | -1.61 | -2.06 |
| 2017 | 0.09 | 1.27 | 0.82 | 0.31 | -1.30 | 1.27 | 0.82 |
| 2018 | -0.03 | 1.54 | 1.05 | -0.92 | -2.08 | 1.54 | 1.05 |
| 2019 | -0.19 | -0.53 | -1.03 | -0.61 | -1.93 | -0.53 | -1.03 |
| 2020 | 0.26 | 0.51 | 0.10 | 0.98 | -0.09 | 0.51 | 0.10 |
| 2021 | 0.31 | 2.10 | 1.72 | -0.38 | -1.69 | 2.10 | 1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.78

- Top 1% of name-days: -13% of the gross P&L (14% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 0.99% against 1.09%).
- Against the market: long side 1.20% a year (Sharpe 1.34), short side -0.10% (Sharpe -0.12; positive = its names lagged the market); long share 109%. Raw: long 7.11%, short -6.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.58% | 0.68 | 0.27 |
| mid | 43% | 0.47% | 0.52 | 0.28 |
| high | 3% | 0.04% | 0.05 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IGTE@2004-01-02 |  | 0.067% | 6.2% | 457 |
| STMP@2004-01-02 |  | 0.067% | 6.2% | 2024 |
| BNGO@2018-09-21 | BNGO | 0.051% | 4.7% | 192 |
| WAL@2005-06-30 | WAL | 0.048% | 4.4% | 2071 |
| LPSN@2004-01-02 | LPSN | -0.045% | -4.1% | 2058 |
| MNK@2013-07-01 | MNK | -0.043% | -3.9% | 1217 |
| AGEN@2004-01-02 | AGEN | 0.041% | 3.8% | 64 |
| ITCI@2014-01-31 | ITCI | 0.040% | 3.7% | 973 |
| MRTX@2013-07-15 | MRTX | 0.038% | 3.5% | 969 |
| NVDA@2004-01-02 | NVDA | 0.037% | 3.4% | 2056 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-10 | IGTE@2004-01-02 | IGTE | 0.04681 | 10.9% | 0.5090% | 4.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00180 | 193.5% | 0.3480% | 3.2% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.01170 | 26.4% | 0.3089% | 2.8% |  |
| 2021-03-04 | BNGO@2018-09-21 | BNGO | -0.01548 | -19.3% | 0.2987% | 2.7% |  |
| 2019-06-27 | RAD@2004-01-02 | RAD | 0.01213 | 20.5% | 0.2490% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 230.9% | 0.2479% | 2.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00187 | 120.1% | -0.2243% | -2.1% |  |
| 2021-03-03 | BNGO@2018-09-21 | BNGO | -0.02279 | -9.8% | 0.2235% | 2.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00250 | 87.3% | 0.2179% | 2.0% |  |
| 2018-03-05 | MRTX@2013-07-15 | MRTX | 0.02245 | 9.3% | 0.2091% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 500% of the gross P&L (27% of the absolute contributions); top 10 names: -130%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.42% against -0.24%).
- Against the market: long side -1.83% a year (Sharpe -0.41), short side 1.61% (Sharpe 0.34; positive = its names lagged the market); long share 835%. Raw: long 4.02%, short -4.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -143% | 0.34% | 0.09 | 0.16 |
| mid | 448% | -1.06% | -0.33 | 0.16 |
| high | -205% | 0.49% | 0.18 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | -0.517% | 217.6% | 40 |
| LE@2014-04-07 | LE | 0.450% | -189.1% | 59 |
| DDS@2004-01-02 | DDS | -0.408% | 171.4% | 82 |
| GCO@2004-01-02 | GCO | -0.381% | 160.1% | 104 |
| ZQK@2004-01-02 | ZQK | 0.339% | -142.7% | 2 |
| XONE@2013-02-07 | XONE | 0.321% | -134.9% | 57 |
| ACV@2004-01-02 | SBH | -0.273% | 114.7% | 114 |
| KSS@2004-01-02 | KSS | 0.270% | -113.5% | 125 |
| FD@2004-01-02 | M | 0.262% | -110.2% | 99 |
| CPA@2005-12-15 | CPA | 0.245% | -103.0% | 115 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-02 | CONN@2004-01-02 | CONN | 0.11581 | -30.8% | -3.5727% | 150.4% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.07448 | -41.1% | 3.0615% | -128.9% |  |
| 2018-03-09 | CHRS@2014-11-06 | CHRS | -0.09770 | 30.2% | -2.9525% | 124.3% |  |
| 2018-11-08 | ACV@2004-01-02 | SBH | -0.11872 | 20.2% | -2.4010% | 101.1% |  |
| 2019-08-14 | JWN@2004-01-02 | JWN | -0.19050 | -10.6% | 2.0280% | -85.4% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | -0.03716 | -50.7% | 1.8844% | -79.3% |  |
| 2020-11-09 | CPA@2005-12-15 | CPA | 0.05443 | 33.0% | 1.7958% | -75.6% |  |
| 2015-11-10 | XONE@2013-02-07 | XONE | -0.07053 | -24.8% | 1.7515% | -73.7% |  |
| 2016-03-02 | CKP@2004-01-02 | CKP | -0.05735 | 29.3% | -1.6792% | 70.7% |  |
| 2020-03-13 | HQY@2014-07-31 | HQY | 0.11038 | 15.1% | 1.6686% | -70.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.16 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **62,400**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
