# r2_in25_sell_abnormal_breadth__top

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); score -(NS - b) / sqrt(b + 1), carried; CEO, CFO, COO, president or chair sellers only (variant d); W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 312% / 14% / 1% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.75 |
| IC t-stat (Newey-West, 10 lags) | -2.38 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 65% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.36 | 0.47 |
| residual Sharpe after momentum and reversal | 0.72 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.50 |
| rank IC x 100 | -0.17 | -0.12 |
| IC t-stat | -2.38 | -1.95 |
| P&L t-stat, gross, unsmoothed | 1.15 | 1.54 |
| Sharpe, gross, best-net half-life | 0.23 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.26 |
| best-net half-life | 2 | 0 |
| style R² | 0.29 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.36 | **0.72** | -0.14 | -0.03 | 0.27 |
| unsmoothed (h0) | 0.36 | 0.72 | -0.14 | -0.03 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.07 | -0.20 | 0.03 | -0.02 | -0.03 | -0.49 | 0.09 | -0.25 | -0.04 | 0.23 | 0.21 | 0.26 | 0.22 | -0.23 | 0.29 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.36 | -0.56% | 0.75% | 6.0% |
| 2 | -0.43 | 0.23 | -0.53% | 0.57% | 4.5% |
| 5 | -0.44 | 0.16 | -0.55% | 0.50% | 4.0% |
| 10 | -0.47 | 0.08 | -0.60% | 0.45% | 3.6% |
| 20 | -0.51 | -0.01 | -0.67% | 0.40% | 3.2% |
| 40 | -0.51 | -0.07 | -0.69% | 0.35% | 2.7% |
| 60 | -0.48 | -0.06 | -0.66% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.19 | -0.19 | -0.20 | -0.19 | -0.18 | -0.15 | -0.15 | -0.15 | -0.16 | -0.15 | -0.17 | -0.17 | -0.16 | -0.16 | -0.17 | -0.20 | -0.21 | -0.20 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.29 | 0.28 | 1.29 | 0.28 | 1.03 | 0.21 |
| 2013 | 0.12 | 1.61 | 0.57 | 1.61 | 0.57 | 1.55 | 0.72 |
| 2014 | -0.19 | -1.00 | -2.08 | -1.00 | -2.08 | -1.18 | -2.04 |
| 2015 | -0.29 | 0.24 | -0.59 | 0.24 | -0.59 | 0.21 | -0.47 |
| 2016 | 0.10 | 2.89 | 2.02 | 2.89 | 2.02 | 2.80 | 2.10 |
| 2017 | -0.38 | 0.43 | -0.58 | 0.43 | -0.58 | 0.13 | -0.65 |
| 2018 | -0.66 | -1.21 | -2.06 | -1.21 | -2.06 | -1.30 | -1.99 |
| 2019 | 0.04 | 0.85 | -0.04 | 0.85 | -0.04 | 0.47 | -0.23 |
| 2020 | 0.13 | -0.74 | -1.26 | -0.74 | -1.26 | -0.74 | -1.17 |
| 2021 | -0.52 | 0.33 | -0.44 | 0.33 | -0.44 | 0.22 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.36

- Top 1% of name-days: 312% of the gross P&L (14% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.46% against 0.44%).
- Against the market: long side 0.27% a year (Sharpe 0.24), short side 0.18% (Sharpe 0.21; positive = its names lagged the market); long share 60%. Raw: long 8.13%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.22% | 0.30 | 0.31 |
| mid | 12% | 0.05% | 0.07 | 0.33 |
| high | 38% | 0.17% | 0.25 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVTA@2015-02-12 | NVTA | -0.053% | -11.9% | 819 |
| CDIS@2004-01-02 | HLX | 0.049% | 11.0% | 1968 |
| FLGT@2016-09-29 | FLGT | -0.043% | -9.6% | 442 |
| APPY@2007-08-28 | RIOT | 0.041% | 9.2% | 439 |
| SGEN@2004-01-02 | SGEN | 0.037% | 8.5% | 2517 |
| CLR@2007-05-15 | CLR | 0.037% | 8.4% | 2517 |
| FMI@2013-09-25 |  | -0.034% | -7.7% | 655 |
| FIVN@2014-04-04 | FIVN | -0.032% | -7.3% | 1300 |
| MELI@2007-08-10 | MELI | 0.032% | 7.3% | 2517 |
| RUN@2015-08-05 | RUN | -0.032% | -7.2% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00094 | 168.1% | 0.1582% | 3.6% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00207 | 65.2% | 0.1350% | 3.1% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00158 | 85.2% | -0.1349% | -3.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00127 | -92.8% | -0.1174% | -2.7% | yes |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00184 | 60.8% | 0.1118% | 2.5% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00155 | -72.0% | -0.1116% | -2.5% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00138 | -78.8% | 0.1090% | 2.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00154 | 68.6% | -0.1055% | -2.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00119 | -84.5% | -0.1002% | -2.3% | yes |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00134 | -73.9% | 0.0989% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.22 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **51,872**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
