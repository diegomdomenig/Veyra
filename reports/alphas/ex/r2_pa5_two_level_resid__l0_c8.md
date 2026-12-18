# r2_pa5_two_level_resid__l0_c8

__l0 (specific leg alone) with clusters of about 8 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.00 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.19 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 12% / 1% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.20 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.31 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 13.0% |
| cost-model cost a year | 3.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 1.03% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.94 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.94 |
| residual Sharpe after momentum and reversal | 1.00 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.97 |
| rank IC x 100 | -0.02 | -0.01 |
| IC t-stat | -0.20 | -0.06 |
| P&L t-stat, gross, unsmoothed | 2.31 | 2.03 |
| Sharpe, gross, best-net half-life | 0.89 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.24 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.13 | **1.00** | -0.12 | 0.51 | 0.59 |
| unsmoothed (h0) | 1.05 | 0.77 | -0.01 | 0.58 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.37 | -0.02 | -0.11 | 0.07 | 0.25 | -0.47 | -0.47 | -0.12 | -0.31 | 0.21 | 0.32 | 0.21 | 0.23 | -0.09 | 0.60 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.04 | 1.05 | -5.05% | 7.39% | 58.7% |
| 2 | -0.67 | 1.10 | -1.67% | 4.16% | 33.1% |
| 5 | -0.12 | 1.13 | -0.30% | 3.00% | 23.8% |
| 10 | 0.17 | 1.10 | 0.45% | 2.28% | 18.1% |
| 20 | 0.21 | 0.89 | 0.60% | 1.64% | 13.0% |
| 40 | 0.10 | 0.60 | 0.30% | 1.24% | 9.9% |
| 60 | 0.04 | 0.46 | 0.13% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | 0.02 | -0.03 | -0.04 | -0.06 | -0.00 | 0.05 | 0.09 | 0.08 | 0.07 | 0.03 | 0.01 | -0.02 | -0.05 | -0.01 | -0.11 | -0.21 | -0.17 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 2.32 | 0.22 | 2.96 | -3.06 | 2.73 | 1.83 |
| 2013 | 0.04 | 0.88 | -1.56 | 1.91 | -4.91 | 0.23 | -0.85 |
| 2014 | -0.06 | 1.85 | -0.18 | 0.69 | -4.34 | 1.05 | -0.08 |
| 2015 | -0.03 | 0.08 | -1.73 | 0.77 | -4.40 | -0.93 | -1.73 |
| 2016 | -0.51 | 2.02 | 0.09 | -0.40 | -5.23 | 2.51 | 1.59 |
| 2017 | 0.30 | 0.73 | -1.75 | 1.62 | -5.22 | 0.34 | -0.74 |
| 2018 | 0.04 | -0.02 | -2.01 | 1.24 | -3.93 | -1.05 | -1.91 |
| 2019 | -0.62 | 0.69 | -1.17 | -0.91 | -6.17 | 1.48 | 0.64 |
| 2020 | 0.27 | 1.67 | 1.14 | 1.99 | 0.73 | 1.42 | 1.11 |
| 2021 | -0.04 | 2.09 | 0.85 | 1.46 | -1.61 | 1.26 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.13

- Top 1% of name-days: 77% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 3.02% against 2.95%).
- Against the market: long side 1.59% a year (Sharpe 1.10), short side 1.36% (Sharpe 1.03; positive = its names lagged the market); long share 54%. Raw: long 9.47%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.37% | 0.37 | 0.33 |
| mid | 47% | 1.38% | 1.25 | 0.33 |
| high | 41% | 1.20% | 1.04 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.038% | 1.3% | 1799 |
| MGNX@2013-10-10 | MGNX | 0.035% | 1.2% | 1379 |
| GLNG@2004-01-02 | GLNG | 0.033% | 1.1% | 2416 |
| UAUA@2006-02-02 | UAL | 0.030% | 1.0% | 2517 |
| INSP@2004-01-02 | BCOR | -0.028% | -1.0% | 2216 |
| PCR@2004-01-02 | TPC | 0.028% | 0.9% | 2517 |
| WLT@2004-01-02 | WLT | -0.026% | -0.9% | 627 |
| PRTA@2012-12-21 | PRTA | -0.026% | -0.9% | 1705 |
| INGN@2014-02-14 | INGN | -0.025% | -0.9% | 1390 |
| MXWL@2004-01-02 | MXWL | -0.025% | -0.9% | 886 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00096 | 193.5% | -0.1865% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00162 | 112.4% | -0.1820% | -0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00213 | 74.6% | 0.1592% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00114 | 130.4% | 0.1488% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00059 | 230.9% | 0.1359% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00109 | 120.1% | -0.1304% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00131 | 95.1% | -0.1246% | -0.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00148 | 84.4% | -0.1245% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00042 | 295.4% | -0.1234% | -0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00071 | 170.8% | 0.1208% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.05

- Top 1% of name-days: 71% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 2.57% against 2.59%).
- Against the market: long side 1.31% a year (Sharpe 0.96), short side 1.29% (Sharpe 1.00; positive = its names lagged the market); long share 50%. Raw: long 9.19%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.49% | 0.50 | 0.32 |
| mid | 42% | 1.08% | 0.97 | 0.33 |
| high | 39% | 1.02% | 0.98 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.035% | 1.4% | 1349 |
| CWEI@2004-01-02 |  | -0.033% | -1.3% | 1288 |
| GCO@2004-01-02 | GCO | 0.029% | 1.1% | 2382 |
| MXWL@2004-01-02 | MXWL | -0.028% | -1.1% | 876 |
| SGMS@2004-01-02 | SGMS | -0.028% | -1.1% | 2487 |
| DB@2004-01-02 | DB | -0.027% | -1.0% | 2467 |
| WLT@2004-01-02 | WLT | -0.026% | -1.0% | 627 |
| HOLI@2008-08-01 | HOLI | 0.025% | 1.0% | 2234 |
| BZH@2004-01-02 | BZH | 0.025% | 1.0% | 2184 |
| CLF@2004-01-02 | CLF | -0.025% | -0.9% | 2029 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 230.9% | 0.2133% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00085 | 168.1% | 0.1428% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1381% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00065 | 193.5% | 0.1262% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00126 | 95.1% | -0.1193% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00092 | 119.6% | 0.1099% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00087 | 121.7% | 0.1064% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00095 | 99.8% | 0.0948% | 0.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00112 | -84.5% | 0.0946% | 0.4% | yes |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00178 | -52.4% | -0.0932% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | 0.01 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **12,504**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
