# r2_ps33_clv_resid__bot

Main within the less liquid half.

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.84 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 208% / 15% / -1% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.94 |
| IC t-stat (Newey-West, 10 lags) | -2.78 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0021 / -2.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -1.69 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 9.3% |
| cost-model cost a year | 4.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.60 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.60 |
| residual Sharpe after momentum and reversal | 0.84 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.58 |
| rank IC x 100 | -0.15 | -0.19 |
| IC t-stat | -2.78 | -3.16 |
| P&L t-stat, gross, unsmoothed | 2.02 | 1.77 |
| Sharpe, gross, best-net half-life | 0.57 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.69 | **0.84** | -0.20 | 0.09 | 0.25 |
| unsmoothed (h0) | 0.69 | 0.51 | -0.04 | 0.13 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.12 | 0.01 | 0.00 | -0.07 | 0.17 | -0.54 | -0.06 | -0.28 | -0.17 | 0.22 | 0.24 | 0.09 | 0.21 | -0.14 | 0.40 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.84 | 0.69 | -9.35% | 10.20% | 80.9% |
| 2 | -3.18 | 0.27 | -5.31% | 5.52% | 43.8% |
| 5 | -1.89 | 0.39 | -3.28% | 3.71% | 29.4% |
| 10 | -1.00 | 0.60 | -1.83% | 2.67% | 21.2% |
| 20 | -0.42 | 0.69 | -0.82% | 1.91% | 15.1% |
| 40 | -0.15 | 0.63 | -0.31% | 1.39% | 11.0% |
| 60 | -0.08 | 0.57 | -0.17% | 1.18% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.16 | -0.23 | -0.26 | -0.16 | -0.10 | -0.10 | -0.16 | -0.11 | 0.00 | -0.01 | -0.05 | -0.05 | -0.04 | 0.03 | 0.00 | -0.04 | -0.05 | -0.03 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 3.23 | 1.83 | 2.70 | -4.91 | 3.19 | 2.37 |
| 2013 | -0.35 | 1.18 | -0.15 | 0.52 | -8.32 | 1.42 | 0.66 |
| 2014 | -0.04 | 0.97 | -0.37 | 2.14 | -5.25 | 0.25 | -0.52 |
| 2015 | 0.11 | -0.72 | -1.67 | 1.52 | -4.71 | -1.34 | -1.89 |
| 2016 | -0.45 | 0.17 | -0.97 | 0.55 | -6.43 | 0.84 | 0.17 |
| 2017 | -0.15 | 0.68 | -0.62 | -0.57 | -8.28 | 1.14 | 0.37 |
| 2018 | 0.00 | 0.57 | -0.65 | 0.29 | -6.87 | -0.29 | -1.01 |
| 2019 | 0.11 | 1.91 | 0.81 | 0.66 | -6.12 | 1.51 | 0.88 |
| 2020 | -0.39 | 0.00 | -0.76 | 0.01 | -4.28 | 0.19 | -0.27 |
| 2021 | -0.27 | 0.19 | -0.97 | -0.20 | -6.39 | -0.06 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.69

- Top 1% of name-days: 208% of the gross P&L (15% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.29% against 1.34%).
- Against the market: long side 0.69% a year (Sharpe 0.37), short side 0.65% (Sharpe 0.35; positive = its names lagged the market); long share 52%. Raw: long 8.56%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.02% | 0.68 | 0.65 |
| mid | 27% | 0.35% | 0.32 | 0.34 |
| high | -3% | -0.04% | -0.47 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | -0.052% | -3.9% | 2517 |
| ALLK@2018-07-19 | ALLK | 0.052% | 3.9% | 609 |
| IDIX@2004-07-22 | IDIX | 0.050% | 3.8% | 206 |
| ESPR@2013-06-26 | ESPR | -0.050% | -3.8% | 1761 |
| ICPT@2012-10-11 | ICPT | -0.049% | -3.7% | 2013 |
| AXSM@2015-11-19 | AXSM | -0.047% | -3.5% | 694 |
| HRIw@2016-06-20 | HRI | -0.044% | -3.3% | 1132 |
| TGH@2007-10-10 | TGH | 0.044% | 3.3% | 2517 |
| ENOC@2007-05-18 | ENOC | 0.043% | 3.3% | 985 |
| CRBP@2015-04-16 | CRBP | 0.043% | 3.2% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00156 | 281.1% | -0.4393% | -3.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00329 | 109.7% | 0.3614% | 2.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00263 | 110.5% | 0.2901% | 2.2% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00569 | -48.4% | 0.2757% | 2.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00304 | 86.9% | -0.2643% | -2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00197 | 130.0% | 0.2566% | 1.9% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00271 | -91.8% | -0.2485% | -1.9% | yes |
| 2012-01-09 | IDIX@2004-07-22 | IDIX | 0.00663 | 37.0% | 0.2456% | 1.8% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | -0.00504 | -48.6% | 0.2449% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00145 | 168.1% | 0.2438% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 76% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.04% against 1.10%).
- Against the market: long side 0.45% a year (Sharpe 0.25), short side 0.65% (Sharpe 0.35; positive = its names lagged the market); long share 41%. Raw: long 8.34%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 0.96% | 0.70 | 0.67 |
| mid | 13% | 0.14% | 0.15 | 0.33 |
| high | 0% | 0.00% | 0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSTM@2013-05-23 | CSTM | 0.061% | 5.5% | 1663 |
| FTK@2005-07-27 | FTK | -0.055% | -5.0% | 1371 |
| ICPT@2012-10-11 | ICPT | 0.055% | 5.0% | 297 |
| OSTK@2004-01-02 | OSTK | 0.049% | 4.5% | 1291 |
| REGI@2012-01-19 | REGI | -0.044% | -4.0% | 1804 |
| MNTA@2004-06-22 | MNTA | -0.043% | -3.9% | 2093 |
| LCI@2004-01-02 | LCI | 0.042% | 3.8% | 1110 |
| RETA@2016-05-26 | RETA | 0.041% | 3.7% | 404 |
| PLT@2004-01-02 | POLY | -0.040% | -3.6% | 2465 |
| HCI@2012-10-25 | HCI | -0.040% | -3.6% | 1720 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00164 | 281.1% | 0.4596% | 4.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00152 | 171.6% | -0.2606% | -2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00145 | 170.8% | -0.2476% | -2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00156 | 151.2% | -0.2354% | -2.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00193 | 121.7% | -0.2347% | -2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00180 | 130.4% | 0.2344% | 2.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00184 | 120.1% | -0.2207% | -2.0% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00248 | 84.4% | -0.2092% | -1.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00239 | -87.3% | 0.2089% | 1.9% | yes |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00242 | 84.2% | -0.2037% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.28 | -0.56 |

## Trials

Trials in this window, every evaluation counted: **80,236**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
