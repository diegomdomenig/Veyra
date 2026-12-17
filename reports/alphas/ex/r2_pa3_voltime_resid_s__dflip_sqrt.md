# r2_pa3_voltime_resid_s__dflip_sqrt

__dflip at half strength: (Vbar / dv)^0.5 after calm sessions, (dv / Vbar)^0.5 after high dispersion.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.28** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.06 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.35 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.07 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.84% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.28 | 1.03 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.17 | 0.95 |
| residual Sharpe after momentum and reversal | 1.06 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 1.10 |
| rank IC x 100 | 0.11 | 0.08 |
| IC t-stat | 1.37 | 0.95 |
| P&L t-stat, gross, unsmoothed | 3.07 | 2.56 |
| Sharpe, gross, best-net half-life | 1.06 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.30 |
| best-net half-life | 40 | 40 |
| style R² | 0.18 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.28 | **1.06** | -0.00 | 0.17 | 0.18 |
| unsmoothed (h0) | 1.17 | 0.89 | 0.02 | 0.24 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.25 | 0.02 | -0.05 | 0.03 | 0.16 | -0.16 | -0.26 | -0.00 | -0.24 | 0.08 | 0.13 | 0.10 | 0.04 | -0.04 | 0.18 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.64 | 1.17 | -2.68% | 4.35% | 34.5% |
| 2 | -0.23 | 1.26 | -0.35% | 2.02% | 16.1% |
| 5 | 0.13 | 1.28 | 0.19% | 1.44% | 11.5% |
| 10 | 0.27 | 1.24 | 0.40% | 1.18% | 9.3% |
| 20 | 0.37 | 1.19 | 0.56% | 1.00% | 7.9% |
| 40 | 0.38 | 1.06 | 0.62% | 0.86% | 6.9% |
| 60 | 0.36 | 0.96 | 0.62% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.09 | 0.11 | 0.12 | 0.08 | 0.09 | 0.04 | 0.05 | 0.06 | 0.04 | -0.01 | 0.01 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.82 | 0.33 | 1.80 | -2.65 | 2.21 | 1.43 |
| 2013 | 0.19 | 0.16 | -1.68 | 0.89 | -4.30 | 0.07 | -0.94 |
| 2014 | 0.21 | -0.15 | -1.49 | 0.74 | -2.79 | -1.17 | -1.81 |
| 2015 | 0.10 | 0.32 | -1.07 | 1.04 | -2.82 | -0.75 | -1.53 |
| 2016 | -0.13 | 0.51 | -0.69 | -0.35 | -3.55 | 1.72 | 0.88 |
| 2017 | 0.42 | 2.22 | 0.66 | 1.65 | -2.89 | 3.22 | 2.24 |
| 2018 | 0.22 | 1.53 | 0.14 | 2.52 | -1.04 | -0.69 | -1.46 |
| 2019 | -0.45 | 0.11 | -1.34 | -0.92 | -4.91 | 1.52 | 0.76 |
| 2020 | 0.26 | 2.20 | 1.56 | 1.92 | 0.57 | 2.29 | 1.86 |
| 2021 | 0.14 | 2.95 | 2.01 | 2.18 | -0.10 | 1.96 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.28

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 1.94% against 1.89%).
- Against the market: long side 0.93% a year (Sharpe 1.16), short side 0.97% (Sharpe 1.21; positive = its names lagged the market); long share 49%. Raw: long 8.77%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.60% | 0.76 | 0.34 |
| mid | 43% | 0.80% | 1.04 | 0.33 |
| high | 25% | 0.48% | 0.62 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.041% | -2.2% | 2014 |
| INSM@2004-01-02 | INSM | 0.037% | 1.9% | 2055 |
| SMTC@2004-01-02 | SMTC | 0.033% | 1.7% | 2512 |
| VRX@2004-01-02 | BHC | -0.028% | -1.5% | 2513 |
| NVAX@2004-01-02 | NVAX | 0.026% | 1.4% | 985 |
| SPWRA@2008-09-30 | SPWR | 0.026% | 1.4% | 2331 |
| MXWL@2004-01-02 | MXWL | -0.026% | -1.4% | 901 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.4% | 1616 |
| ASF@2004-01-02 | NSP | -0.025% | -1.3% | 2517 |
| TGI@2004-01-02 | TGI | 0.024% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00112 | 281.1% | -0.3154% | -1.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00106 | 229.0% | -0.2428% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1767% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00089 | 193.5% | -0.1724% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00087 | 151.2% | -0.1314% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00107 | 112.2% | -0.1202% | -0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00123 | 92.6% | -0.1139% | -0.6% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00134 | 78.7% | -0.1058% | -0.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00119 | 86.9% | 0.1035% | 0.5% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00054 | 188.8% | 0.1026% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.17

- Top 1% of name-days: 62% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 1.99% against 1.92%).
- Against the market: long side 1.07% a year (Sharpe 1.22), short side 0.85% (Sharpe 0.97; positive = its names lagged the market); long share 56%. Raw: long 8.92%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.69% | 0.84 | 0.34 |
| mid | 27% | 0.51% | 0.61 | 0.33 |
| high | 38% | 0.72% | 0.91 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.046% | 2.4% | 2037 |
| NVAX@2004-01-02 | NVAX | 0.039% | 2.0% | 967 |
| SPWRA@2008-09-30 | SPWR | 0.033% | 1.7% | 2319 |
| VECO@2004-01-02 | VECO | 0.033% | 1.7% | 2487 |
| TEX@2004-01-02 | TEX | 0.032% | 1.6% | 2483 |
| TK@2004-01-02 | TK | -0.028% | -1.5% | 1709 |
| ADS@2004-01-02 | ADS | -0.028% | -1.5% | 2495 |
| MOV@2004-01-02 | MOV | 0.028% | 1.4% | 2501 |
| ASF@2004-01-02 | NSP | -0.027% | -1.4% | 2501 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.4% | 1612 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00093 | 281.1% | -0.2609% | -1.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00072 | 229.0% | -0.1644% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00104 | 145.0% | 0.1514% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1514% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00102 | 130.4% | 0.1329% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1221% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00066 | 168.1% | 0.1111% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00064 | 171.6% | 0.1104% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00096 | 112.2% | -0.1078% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00056 | 193.5% | -0.1076% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.05 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **3,292**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
