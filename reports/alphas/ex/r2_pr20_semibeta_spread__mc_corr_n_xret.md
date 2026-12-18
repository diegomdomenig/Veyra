# r2_pr20_semibeta_spread__mc_corr_n_xret

ρN ⟂ [ρ, 252- and 21-session returns], exact centring, monthly.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.05 / -0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.08 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -77% / 12% / -85% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.69 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.12% / 0.21% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.14 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.21 | -0.04 |
| residual Sharpe after momentum and reversal | -0.05 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.18 |
| rank IC x 100 | 0.06 | 0.23 |
| IC t-stat | 0.69 | 2.08 |
| P&L t-stat, gross, unsmoothed | -0.59 | -0.11 |
| Sharpe, gross, best-net half-life | 0.07 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.13 |
| best-net half-life | 60 | 40 |
| style R² | 0.21 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.07 | **-0.05** | 0.03 | 0.05 | 0.02 |
| unsmoothed (h0) | -0.21 | -0.46 | 0.04 | 0.11 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.17 | 0.21 | 0.16 | -0.14 | 0.09 | 0.10 | -0.16 | 0.22 | -0.10 | -0.14 | -0.01 | -0.16 | 0.00 | 0.24 | 0.21 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | -0.21 | -1.32% | 0.72% | 5.7% |
| 2 | -0.58 | -0.15 | -0.96% | 0.47% | 3.7% |
| 5 | -0.48 | -0.08 | -0.77% | 0.39% | 3.1% |
| 10 | -0.42 | -0.04 | -0.66% | 0.35% | 2.8% |
| 20 | -0.37 | -0.00 | -0.57% | 0.32% | 2.5% |
| 40 | -0.30 | 0.05 | -0.46% | 0.29% | 2.3% |
| 60 | -0.28 | 0.07 | -0.43% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.05 | 0.06 | 0.05 | 0.06 | 0.06 | 0.06 | 0.05 | 0.05 | 0.04 | 0.03 | 0.03 | 0.04 | 0.03 | 0.02 | 0.04 | 0.04 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.60 | -0.95 | -0.08 | -0.72 | -0.60 | -0.95 |
| 2013 | 0.12 | 0.29 | -0.12 | -0.07 | -0.79 | 0.29 | -0.12 |
| 2014 | -0.40 | -0.85 | -1.25 | -1.77 | -2.45 | -0.85 | -1.25 |
| 2015 | -0.38 | -1.69 | -2.10 | -1.81 | -2.48 | -1.69 | -2.10 |
| 2016 | -0.06 | -1.56 | -1.90 | -1.10 | -1.66 | -1.56 | -1.90 |
| 2017 | 0.77 | 2.00 | 1.66 | 1.58 | 0.83 | 2.00 | 1.66 |
| 2018 | -0.58 | -1.34 | -1.76 | -2.23 | -2.98 | -1.34 | -1.76 |
| 2019 | 0.41 | 2.43 | 1.95 | 2.85 | 2.04 | 2.43 | 1.95 |
| 2020 | 0.30 | 0.77 | 0.43 | 0.57 | 0.11 | 0.77 | 0.43 |
| 2021 | 0.57 | 0.73 | 0.50 | -0.17 | -0.63 | 0.73 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.07

- Top 1% of name-days: -77% of the gross P&L (12% of the absolute contributions); top 10 names: -85%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.12% against 0.11%).
- Against the market: long side -0.12% a year (Sharpe -0.13), short side 0.21% (Sharpe 0.25; positive = its names lagged the market); long share -126%. Raw: long 7.75%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -493% | -0.53% | -0.56 | 0.35 |
| mid | 373% | 0.40% | 0.45 | 0.34 |
| high | 219% | 0.23% | 0.32 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | -0.049% | -46.1% | 2475 |
| AVII@2004-01-02 | SRPT | -0.044% | -41.1% | 2328 |
| BOOT@2014-10-30 | BOOT | 0.040% | 37.6% | 1471 |
| PI@2016-07-21 | PI | 0.034% | 32.0% | 1113 |
| TDSC@2004-01-02 | DDD | -0.034% | -31.4% | 2434 |
| ACAD@2004-05-27 | ACAD | -0.033% | -31.1% | 2245 |
| SSYS@2004-01-02 | SSYS | -0.032% | -30.1% | 2517 |
| TGH@2007-10-10 | TGH | -0.030% | -28.5% | 2517 |
| RUN@2015-08-05 | RUN | 0.029% | 26.7% | 1300 |
| EDIT@2016-02-03 | EDIT | 0.028% | 26.5% | 1219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00089 | 281.1% | 0.2494% | 23.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00160 | 121.7% | 0.1945% | 18.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00155 | 110.5% | 0.1711% | 16.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1626% | 15.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00088 | 168.1% | 0.1482% | 13.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00071 | 199.7% | -0.1424% | -13.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00070 | 193.5% | 0.1346% | 12.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00128 | 98.0% | -0.1257% | -11.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1208% | 11.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00121 | 87.3% | 0.1054% | 9.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: 54% of the gross P&L (12% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.35% against -0.35%).
- Against the market: long side -0.40% a year (Sharpe -0.40), short side 0.04% (Sharpe 0.05; positive = its names lagged the market); long share 110%. Raw: long 7.48%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 165% | -0.57% | -0.59 | 0.34 |
| mid | -34% | 0.12% | 0.13 | 0.34 |
| high | -30% | 0.11% | 0.14 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PI@2016-07-21 | PI | 0.034% | -9.9% | 1113 |
| AVII@2004-01-02 | SRPT | -0.033% | 9.4% | 2328 |
| STMP@2004-01-02 |  | -0.032% | 9.2% | 2464 |
| RCII@2004-01-02 | RCII | -0.031% | 9.0% | 2517 |
| SIG@2004-11-16 | SIG | 0.030% | -8.6% | 2517 |
| BWS@2004-01-02 | CAL | -0.030% | 8.5% | 2517 |
| TDSC@2004-01-02 | DDD | -0.029% | 8.3% | 2434 |
| EDIT@2016-02-03 | EDIT | 0.028% | -8.0% | 1219 |
| TRGP@2010-12-07 | TRGP | 0.028% | -7.9% | 2517 |
| MED@2004-01-02 | MED | -0.027% | 7.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00074 | 281.1% | 0.2086% | -6.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00119 | 168.1% | 0.2003% | -5.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00101 | 193.5% | 0.1964% | -5.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00105 | 171.6% | 0.1805% | -5.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1457% | 4.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00128 | 110.5% | 0.1412% | -4.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00114 | 121.7% | 0.1393% | -4.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00128 | 98.0% | -0.1255% | 3.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00128 | 86.9% | 0.1114% | -3.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00094 | 108.0% | 0.1012% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | 0.12 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **11,496**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
