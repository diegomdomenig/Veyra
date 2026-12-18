# r2_xs110_hf_pressure_in_funding_stress__reb

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (d) the rebound: +rk(C) for 20 sessions after S falls below 0.5 following S > 1, none elsewhere.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 12% / -23% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.40% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | 0.13 |
| residual Sharpe after momentum and reversal | 0.30 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.56 |
| rank IC x 100 | 0.03 | 0.07 |
| IC t-stat | 0.11 | 0.29 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.36 |
| Sharpe, gross, best-net half-life | 0.58 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.30** | 0.16 | 0.11 | 0.20 |
| unsmoothed (h0) | 0.21 | 0.15 | 0.05 | -0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | 0.10 | 0.06 | -0.01 | 0.10 | 0.32 | -0.24 | 0.29 | 0.12 | -0.34 | -0.17 | -0.20 | -0.09 | 0.23 | 0.30 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.21 | -0.32% | 0.45% | 3.6% |
| 2 | -0.24 | 0.19 | -0.24% | 0.36% | 2.9% |
| 5 | -0.22 | 0.10 | -0.32% | 0.36% | 2.9% |
| 10 | -0.19 | 0.11 | -0.29% | 0.34% | 2.7% |
| 20 | 0.06 | 0.34 | 0.09% | 0.32% | 2.5% |
| 40 | 0.18 | 0.46 | 0.33% | 0.30% | 2.4% |
| 60 | 0.33 | 0.58 | 0.61% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.06 | 0.02 | 0.01 | -0.05 | -0.06 | -0.02 | -0.08 | -0.04 | -0.04 | 0.01 | 0.02 | -0.07 | -0.12 | -0.18 | -0.25 | -0.21 | -0.13 | -0.05 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 2.32 | 1.98 | n/a | n/a | 2.32 | 1.98 |
| 2013 | -0.10 | 1.16 | 0.67 | 1.55 | 0.56 | 1.16 | 0.67 |
| 2014 | 0.11 | 3.01 | 2.64 | 1.23 | 0.33 | 3.01 | 2.64 |
| 2015 | 0.22 | 1.42 | 1.10 | 0.25 | -0.37 | 1.42 | 1.10 |
| 2016 | -0.78 | -1.74 | -2.02 | -1.48 | -2.02 | -1.74 | -2.02 |
| 2017 | -0.09 | 1.61 | 1.29 | -0.43 | -1.09 | 1.61 | 1.29 |
| 2018 | -1.06 | -0.49 | -0.81 | -1.88 | -2.62 | -0.49 | -0.81 |
| 2019 | 0.29 | 1.15 | 0.82 | 1.13 | 0.48 | 1.15 | 0.82 |
| 2020 | 1.20 | -0.21 | -0.36 | 0.96 | 0.67 | -0.21 | -0.36 |
| 2021 | 1.57 | 1.46 | 1.21 | 0.23 | -0.00 | 1.46 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: -8% of the gross P&L (12% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.04% against 1.08%).
- Against the market: long side 0.69% a year (Sharpe 0.67), short side 0.40% (Sharpe 0.41; positive = its names lagged the market); long share 63%. Raw: long 6.21%, short -5.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.24% | 0.29 | 0.30 |
| mid | 48% | 0.52% | 0.65 | 0.29 |
| high | 30% | 0.32% | 0.40 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.052% | -4.8% | 2214 |
| TTD@2016-09-21 | TTD | -0.045% | -4.2% | 898 |
| AMD@2004-01-02 | AMD | -0.041% | -3.8% | 1333 |
| STRP@2013-08-01 |  | -0.039% | -3.6% | 554 |
| NVAX@2004-01-02 | NVAX | -0.039% | -3.6% | 819 |
| TDG@2006-03-15 | TDG | 0.036% | 3.3% | 2214 |
| ACAD@2004-05-27 | ACAD | 0.034% | 3.1% | 2089 |
| ROKU@2017-09-28 | ROKU | -0.034% | -3.1% | 612 |
| NVDA@2004-01-02 | NVDA | -0.033% | -3.1% | 2214 |
| TUSK@2016-10-14 | TUSK | -0.031% | -2.9% | 291 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00096 | 172.2% | 0.1655% | 1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00099 | 151.2% | -0.1490% | -1.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00192 | -75.9% | 0.1459% | 1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00126 | 114.4% | 0.1438% | 1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1437% | -1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00097 | 146.0% | 0.1418% | 1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00081 | 168.1% | -0.1357% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00078 | 170.8% | 0.1335% | 1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00119 | 112.2% | 0.1333% | 1.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00113 | 108.3% | 0.1227% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 10% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.19% against 0.20%).
- Against the market: long side 0.16% a year (Sharpe 0.30), short side 0.04% (Sharpe 0.07; positive = its names lagged the market); long share 82%. Raw: long 2.51%, short -2.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.08% | 0.19 | 0.09 |
| mid | 62% | 0.12% | 0.28 | 0.09 |
| high | -4% | -0.01% | -0.02 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABMD@2004-01-02 | ABMD | 0.020% | 10.0% | 652 |
| PCG@2004-01-02 | PCG | -0.018% | -9.4% | 652 |
| CEVA@2004-01-02 | CEVA | 0.017% | 8.9% | 652 |
| ITMN@2004-01-02 | ITMN | 0.014% | 7.3% | 157 |
| OCN@2004-01-02 | OCN | -0.014% | -6.9% | 330 |
| MBI@2004-01-02 | MBI | 0.014% | 6.9% | 652 |
| TDOC@2015-07-01 | TDOC | -0.014% | -6.9% | 298 |
| DXPE@2004-01-02 | DXPE | -0.013% | -6.8% | 619 |
| LXU@2004-01-02 | LXU | -0.013% | -6.7% | 468 |
| MRVL@2004-01-02 | MRVL | 0.013% | 6.7% | 595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00124 | 88.3% | -0.1096% | -5.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00074 | 130.0% | -0.0959% | -4.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00053 | 170.8% | 0.0898% | 4.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00103 | -87.3% | 0.0896% | 4.6% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00087 | 92.4% | -0.0808% | -4.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00093 | -81.2% | 0.0753% | 3.8% | yes |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00104 | -72.0% | -0.0745% | -3.8% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00096 | 71.5% | 0.0687% | 3.5% |  |
| 2016-03-07 | AVAN@2008-04-07 | CLDX | -0.00119 | -53.7% | 0.0640% | 3.3% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.00108 | 57.2% | -0.0620% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.13 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **72,592**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
