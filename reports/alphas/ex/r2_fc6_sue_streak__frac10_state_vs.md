# r2_fc6_sue_streak__frac10_state_vs

10-quarter track record (__frac10) as a state signal, sized by inverse volatility.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.85 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.01 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 11% / 21% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 2.43 |
| IC t-stat (Newey-West, 10 lags) | 7.28 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 17% |
| event IC (scored names only), mean / t-stat | 0.0067 / 7.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.47 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.86 | 0.38 |
| residual Sharpe after momentum and reversal | 0.85 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.57 |
| rank IC x 100 | 0.58 | 0.74 |
| IC t-stat | 7.28 | 6.72 |
| P&L t-stat, gross, unsmoothed | 2.70 | 1.20 |
| Sharpe, gross, best-net half-life | 0.93 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.93 | **0.85** | 0.06 | 0.00 | 0.06 |
| unsmoothed (h0) | 0.86 | 0.73 | 0.09 | 0.02 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.05 | -0.10 | 0.12 | -0.05 | -0.05 | 0.23 | -0.02 | 0.37 | 0.04 | -0.13 | -0.20 | 0.12 | -0.13 | 0.14 | 0.25 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 0.86 | 0.41% | 0.38% | 3.1% |
| 2 | 0.32 | 0.82 | 0.39% | 0.35% | 2.7% |
| 5 | 0.32 | 0.81 | 0.38% | 0.33% | 2.6% |
| 10 | 0.32 | 0.81 | 0.37% | 0.32% | 2.6% |
| 20 | 0.33 | 0.83 | 0.38% | 0.32% | 2.5% |
| 40 | 0.38 | 0.87 | 0.43% | 0.31% | 2.5% |
| 60 | 0.43 | 0.93 | 0.48% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.57 | 0.56 | 0.55 | 0.55 | 0.55 | 0.55 | 0.55 | 0.54 | 0.53 | 0.53 | 0.54 | 0.53 | 0.52 | 0.51 | 0.52 | 0.51 | 0.51 | 0.51 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.69 | 0.45 | -0.05 | 0.76 | 0.19 | 0.45 | -0.05 |
| 2013 | 0.61 | 1.09 | 0.41 | 0.88 | 0.15 | 1.09 | 0.41 |
| 2014 | 0.42 | 0.80 | 0.22 | 0.99 | 0.29 | 0.80 | 0.22 |
| 2015 | 1.00 | 2.25 | 1.66 | 2.44 | 1.84 | 2.25 | 1.66 |
| 2016 | 0.26 | -0.48 | -0.98 | -0.28 | -0.79 | -0.48 | -0.98 |
| 2017 | 1.11 | 1.84 | 1.29 | 1.96 | 1.36 | 1.84 | 1.29 |
| 2018 | 0.39 | 1.09 | 0.59 | 0.76 | 0.19 | 1.09 | 0.59 |
| 2019 | 0.39 | 0.86 | 0.38 | 0.32 | -0.22 | 0.86 | 0.38 |
| 2020 | 0.04 | 0.19 | -0.24 | -0.22 | -0.62 | 0.19 | -0.24 |
| 2021 | 0.91 | 1.87 | 1.46 | 2.13 | 1.69 | 1.87 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.93

- Top 1% of name-days: -29% of the gross P&L (11% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.12% against 1.04%).
- Against the market: long side 0.85% a year (Sharpe 0.58), short side 0.19% (Sharpe 0.15; positive = its names lagged the market); long share 82%. Raw: long 8.72%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.20% | 0.31 | 0.28 |
| mid | 57% | 0.60% | 0.87 | 0.32 |
| high | 23% | 0.24% | 0.35 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAC@2004-01-02 | BAC | -0.049% | -4.7% | 2517 |
| POOL@2004-01-02 | POOL | 0.043% | 4.1% | 2442 |
| DPZ@2004-07-13 | DPZ | 0.042% | 4.1% | 2185 |
| MTD@2004-01-02 | MTD | 0.042% | 4.0% | 2431 |
| TMO@2004-01-02 | TMO | 0.038% | 3.7% | 2517 |
| UNH@2004-01-02 | UNH | 0.035% | 3.4% | 2517 |
| CRM@2004-06-23 | CRM | -0.035% | -3.4% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.034% | 3.2% | 2441 |
| NFLX@2004-01-02 | NFLX | 0.033% | 3.2% | 2517 |
| AAPL@2004-01-02 | AAPL | 0.032% | 3.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00088 | 171.6% | -0.1509% | -1.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00109 | 101.1% | 0.1099% | 1.1% |  |
| 2012-01-10 | BWA@2004-01-02 | BWA | 0.00781 | 12.3% | 0.0957% | 0.9% |  |
| 2012-01-26 | NFLX@2004-01-02 | NFLX | 0.00433 | 22.1% | 0.0956% | 0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00071 | 124.5% | -0.0884% | -0.9% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00150 | 58.5% | 0.0878% | 0.8% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00455 | 18.8% | -0.0856% | -0.8% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | -0.00197 | 39.6% | -0.0779% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00060 | 130.0% | 0.0775% | 0.7% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00096 | 80.4% | -0.0769% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: -41% of the gross P&L (11% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.11% against 1.05%).
- Against the market: long side 0.79% a year (Sharpe 0.53), short side 0.24% (Sharpe 0.18; positive = its names lagged the market); long share 77%. Raw: long 8.67%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.25% | 0.38 | 0.28 |
| mid | 59% | 0.61% | 0.87 | 0.32 |
| high | 18% | 0.19% | 0.26 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAC@2004-01-02 | BAC | -0.047% | -4.5% | 2517 |
| POOL@2004-01-02 | POOL | 0.040% | 3.8% | 2442 |
| MTD@2004-01-02 | MTD | 0.040% | 3.8% | 2431 |
| DPZ@2004-07-13 | DPZ | 0.039% | 3.8% | 2056 |
| TMO@2004-01-02 | TMO | 0.037% | 3.5% | 2517 |
| CRM@2004-06-23 | CRM | -0.037% | -3.5% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.033% | 3.2% | 2517 |
| UNH@2004-01-02 | UNH | 0.032% | 3.1% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.030% | 2.8% | 2441 |
| BIIB@2004-01-02 | BIIB | 0.030% | 2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1399% | -1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00088 | 130.0% | 0.1149% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00046 | 230.9% | 0.1073% | 1.0% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00510 | 18.8% | -0.0957% | -0.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00094 | 101.1% | 0.0946% | 0.9% |  |
| 2012-01-26 | NFLX@2004-01-02 | NFLX | 0.00415 | 22.1% | 0.0915% | 0.9% |  |
| 2012-01-10 | BWA@2004-01-02 | BWA | 0.00744 | 12.3% | 0.0912% | 0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00066 | 124.5% | -0.0819% | -0.8% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00136 | 58.5% | 0.0796% | 0.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00087 | -89.9% | 0.0784% | 0.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.65 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **31,558**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
