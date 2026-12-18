# r2_lc11_ctrl_rev1

Control: minus every stock's standardised residual move of t-1 (1-day reversal, [D]).

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.31 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.83 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 14% / -2% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.33 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.84 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.73 |
| annual return, net of 5 bps | -1.24% |
| daily turnover | 26.5% |
| cost-model cost a year | 9.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / 0.82% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.59 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.36 | 0.11 |
| residual Sharpe after momentum and reversal | 0.31 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.62 |
| rank IC x 100 | -0.04 | -0.06 |
| IC t-stat | -0.33 | -0.37 |
| P&L t-stat, gross, unsmoothed | 1.00 | 0.35 |
| Sharpe, gross, best-net half-life | 0.55 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.17 |
| best-net half-life | 20 | 40 |
| style R² | 0.67 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.79 | **0.31** | -0.11 | 0.99 | 0.84 |
| unsmoothed (h0) | 0.36 | -0.23 | 0.02 | 0.55 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.37 | 0.00 | -0.10 | 0.07 | 0.22 | -0.42 | -0.60 | -0.12 | -0.32 | 0.22 | 0.31 | 0.22 | 0.23 | -0.07 | 0.67 | -1.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.52 | 0.36 | -17.17% | 18.04% | 143.1% |
| 2 | -1.80 | 0.75 | -7.01% | 9.68% | 76.9% |
| 5 | -0.84 | 0.79 | -3.44% | 6.41% | 50.9% |
| 10 | -0.43 | 0.75 | -1.78% | 4.62% | 36.7% |
| 20 | -0.29 | 0.55 | -1.24% | 3.34% | 26.5% |
| 40 | -0.32 | 0.28 | -1.44% | 2.47% | 19.6% |
| 60 | -0.36 | 0.14 | -1.71% | 2.11% | 16.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.01 | 0.15 | -0.21 | -0.13 | 0.03 | -0.04 | 0.02 | -0.22 | -0.10 | 0.10 | 0.08 | 0.14 | -0.15 | -0.11 | 0.03 | 0.04 | 0.01 | -0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 2.19 | -1.15 | 2.62 | -7.73 | 2.17 | 0.84 |
| 2013 | 0.01 | 0.87 | -3.06 | 0.36 | -12.72 | 0.03 | -1.62 |
| 2014 | -0.52 | -0.36 | -2.71 | -2.01 | -11.40 | -0.66 | -1.73 |
| 2015 | 0.26 | 0.16 | -2.06 | 0.48 | -7.37 | -0.79 | -1.72 |
| 2016 | -0.34 | 0.31 | -2.27 | 0.04 | -7.77 | 1.28 | 0.00 |
| 2017 | -0.10 | 0.69 | -2.47 | -0.05 | -10.12 | 0.44 | -0.90 |
| 2018 | 0.33 | 1.24 | -1.58 | 1.74 | -7.21 | 0.07 | -1.15 |
| 2019 | -0.67 | 0.19 | -2.38 | -1.44 | -10.08 | 1.32 | 0.11 |
| 2020 | 0.38 | 1.84 | 1.13 | 1.30 | -1.38 | 1.02 | 0.63 |
| 2021 | -0.35 | 0.67 | -0.64 | -0.13 | -4.38 | 0.84 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.79

- Top 1% of name-days: 76% of the gross P&L (14% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 3.30% against 3.23%).
- Against the market: long side 1.82% a year (Sharpe 0.82), short side 1.41% (Sharpe 0.70; positive = its names lagged the market); long share 56%. Raw: long 9.68%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.69% | 0.48 | 0.34 |
| mid | 41% | 1.31% | 0.83 | 0.34 |
| high | 38% | 1.22% | 0.70 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.038% | 1.2% | 2055 |
| CWEI@2004-01-02 |  | -0.036% | -1.1% | 1340 |
| BTE@2006-03-27 | BTE | -0.033% | -1.0% | 984 |
| ICPT@2012-10-11 | ICPT | -0.033% | -1.0% | 2014 |
| GME@2004-01-02 | GME | -0.033% | -1.0% | 2285 |
| VECO@2004-01-02 | VECO | 0.031% | 1.0% | 2517 |
| BAS@2005-12-09 | BAS | 0.031% | 1.0% | 1383 |
| CTRN@2005-05-18 | CTRN | -0.030% | -0.9% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.029% | -0.9% | 2181 |
| SIG@2004-11-16 | SIG | 0.029% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00141 | 281.1% | -0.3966% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00155 | 171.6% | 0.2658% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00117 | 199.7% | -0.2335% | -0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00153 | 140.1% | 0.2141% | 0.7% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00690 | -29.0% | 0.2000% | 0.6% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00427 | -41.2% | 0.1759% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00152 | 112.4% | -0.1712% | -0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00224 | -75.9% | 0.1697% | 0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00152 | 110.5% | 0.1680% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 130.4% | 0.1627% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 11% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.12% against 1.12%).
- Against the market: long side 0.43% a year (Sharpe 0.25), short side 0.69% (Sharpe 0.43; positive = its names lagged the market); long share 38%. Raw: long 8.31%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.36% | 0.28 | 0.34 |
| mid | 41% | 0.46% | 0.33 | 0.34 |
| high | 26% | 0.29% | 0.22 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.087% | -7.8% | 2285 |
| WATT@2014-03-28 | WATT | 0.037% | 3.3% | 669 |
| HOLI@2008-08-01 | HOLI | 0.037% | 3.3% | 2390 |
| ICPT@2012-10-11 | ICPT | -0.036% | -3.2% | 2013 |
| LCI@2004-01-02 | LCI | 0.032% | 2.9% | 1639 |
| ZAGG@2009-11-10 | ZAGG | 0.032% | 2.8% | 1087 |
| MED@2004-01-02 | MED | -0.031% | -2.8% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.030% | 2.7% | 1491 |
| MBI@2004-01-02 | MBI | -0.030% | -2.7% | 2517 |
| GDP@2004-01-02 | GDP | -0.029% | -2.6% | 755 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00099 | 281.1% | -0.2786% | -2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00154 | 168.1% | 0.2586% | 2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00132 | 193.5% | 0.2550% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 230.9% | -0.2015% | -1.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00214 | -87.3% | -0.1872% | -1.7% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1772% | 1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00150 | 103.9% | -0.1559% | -1.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00162 | 84.4% | 0.1369% | 1.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00182 | 73.9% | 0.1345% | 1.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00170 | 77.5% | 0.1318% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.07 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **14,282**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
