# r2_ps18_lowvol_move_rev__int_bot

Interaction alone (+ sum clip(av, -1, 1) z / sqrt 3) within the less liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 98% / 16% / 54% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.91 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -1.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -1.95 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 10.1% |
| cost-model cost a year | 5.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.48 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.25 | -0.32 |
| residual Sharpe after momentum and reversal | 0.48 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.36 |
| rank IC x 100 | -0.09 | -0.10 |
| IC t-stat | -1.91 | -2.24 |
| P&L t-stat, gross, unsmoothed | -0.79 | -0.98 |
| Sharpe, gross, best-net half-life | 0.54 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.48** | 0.22 | -0.04 | 0.22 |
| unsmoothed (h0) | -0.25 | -0.02 | 0.00 | -0.14 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | 0.15 | 0.02 | -0.01 | -0.07 | 0.43 | 0.01 | 0.15 | 0.13 | -0.24 | -0.19 | -0.19 | -0.15 | 0.13 | 0.24 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.83 | -0.25 | -9.70% | 9.03% | 71.7% |
| 2 | -3.75 | -0.37 | -6.44% | 5.56% | 44.1% |
| 5 | -2.63 | -0.30 | -4.65% | 3.87% | 30.7% |
| 10 | -1.88 | -0.17 | -3.39% | 2.83% | 22.5% |
| 20 | -1.14 | 0.08 | -2.14% | 2.05% | 16.2% |
| 40 | -0.48 | 0.39 | -0.96% | 1.50% | 11.9% |
| 60 | -0.18 | 0.54 | -0.38% | 1.27% | 10.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.06 | -0.08 | -0.08 | -0.04 | -0.05 | -0.01 | -0.02 | -0.08 | -0.06 | -0.14 | -0.10 | -0.11 | -0.04 | -0.01 | 0.00 | -0.01 | 0.02 | -0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | -0.75 | -1.55 | -2.89 | -9.70 | -0.75 | -1.55 |
| 2013 | -0.22 | 2.69 | 1.81 | -0.13 | -7.62 | 2.69 | 1.81 |
| 2014 | 0.08 | 2.09 | 1.38 | 1.13 | -4.84 | 2.09 | 1.38 |
| 2015 | 0.00 | 0.37 | -0.34 | 0.50 | -5.60 | 0.37 | -0.34 |
| 2016 | -0.05 | 0.93 | 0.06 | 0.55 | -5.30 | 0.93 | 0.06 |
| 2017 | -0.04 | 0.55 | -0.24 | 0.08 | -6.28 | 0.55 | -0.24 |
| 2018 | -0.27 | 1.33 | 0.58 | -1.53 | -8.05 | 1.33 | 0.58 |
| 2019 | 0.06 | -0.45 | -1.23 | 0.54 | -5.18 | -0.45 | -1.23 |
| 2020 | 0.06 | -0.31 | -0.84 | -0.97 | -4.81 | -0.31 | -0.84 |
| 2021 | -0.08 | -0.14 | -0.83 | -0.01 | -4.48 | -0.14 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: 98% of the gross P&L (16% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.88% against 1.14%).
- Against the market: long side 0.80% a year (Sharpe 0.42), short side 0.35% (Sharpe 0.19; positive = its names lagged the market); long share 69%. Raw: long 8.66%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.83% | 0.51 | 0.63 |
| mid | 24% | 0.27% | 0.21 | 0.36 |
| high | 4% | 0.04% | 0.25 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.093% | 8.2% | 2013 |
| EROS@2013-11-13 | EROS | 0.079% | 7.0% | 962 |
| TNDM@2013-11-14 | TNDM | 0.063% | 5.5% | 902 |
| ALLK@2018-07-19 | ALLK | 0.062% | 5.4% | 609 |
| DNJR@2018-03-20 | BTBT | 0.058% | 5.1% | 162 |
| ITCI@2014-01-31 | ITCI | 0.054% | 4.8% | 1594 |
| TTGT@2007-05-17 | TTGT | 0.053% | 4.7% | 860 |
| ATRA@2014-10-16 | ATRA | 0.053% | 4.6% | 1573 |
| RDYN@2006-06-28 | CSII | 0.052% | 4.6% | 1615 |
| SDT@2011-04-07 | SDT | 0.052% | 4.6% | 627 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00274 | 281.1% | 0.7710% | 6.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00469 | 110.5% | 0.5185% | 4.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00445 | 109.7% | 0.4878% | 4.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00243 | 146.0% | 0.3544% | 3.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00328 | 86.9% | 0.2845% | 2.5% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00373 | 75.0% | 0.2798% | 2.5% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00439 | 61.6% | 0.2707% | 2.4% |  |
| 2014-03-26 | EXEL@2004-01-02 | EXEL | -0.00619 | -39.4% | 0.2439% | 2.1% |  |
| 2017-09-11 | HIIQ@2013-02-08 | HIIQ | -0.00991 | -21.9% | 0.2172% | 1.9% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00413 | -48.6% | -0.2004% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: 25% of the gross P&L (11% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.55% against -0.42%).
- Against the market: long side -0.11% a year (Sharpe -0.06), short side -0.32% (Sharpe -0.17; positive = its names lagged the market); long share 26%. Raw: long 7.77%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | -0.32% | -0.23 | 0.67 |
| mid | 25% | -0.10% | -0.10 | 0.33 |
| high | -0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.059% | 14.0% | 1395 |
| ICPT@2012-10-11 | ICPT | 0.053% | -12.6% | 297 |
| ALLK@2018-07-19 | ALLK | 0.049% | -11.6% | 470 |
| SCHN@2004-01-02 | SCHN | 0.046% | -10.9% | 2517 |
| WNC@2004-01-02 | WNC | -0.044% | 10.5% | 2517 |
| UIS@2004-01-02 | UIS | 0.043% | -10.2% | 2496 |
| CHRS@2014-11-06 | CHRS | -0.043% | 10.2% | 1490 |
| ECPG@2004-01-02 | ECPG | -0.042% | 10.0% | 2517 |
| LACO@2004-01-02 | GDEN | -0.041% | 9.7% | 495 |
| VNDA@2006-04-12 | VNDA | -0.040% | 9.5% | 2096 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00166 | 281.1% | 0.4677% | -11.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00194 | 193.5% | -0.3755% | 8.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00215 | 146.0% | 0.3142% | -7.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00191 | 145.0% | -0.2763% | 6.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00227 | 119.6% | -0.2719% | 6.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00216 | 121.7% | -0.2624% | 6.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00148 | 172.2% | -0.2543% | 6.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00224 | 112.4% | 0.2514% | -5.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00142 | 170.8% | -0.2422% | 5.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00187 | 120.1% | -0.2248% | 5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.09 | 1.10 |

## Trials

Trials in this window, every evaluation counted: **18,818**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
