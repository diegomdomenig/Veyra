# r2_fq29_cash_backing_3y__ratio_inv

Among firms with positive 12-quarter net income: (D&A - capex) / net income over 12 quarters (the ratio's investment part).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.17 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.20 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 12% / 21% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.18 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.36 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / 0.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.31 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.10 | 0.27 |
| residual Sharpe after momentum and reversal | 0.17 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.35 |
| rank IC x 100 | -0.01 | 0.01 |
| IC t-stat | -0.18 | 0.07 |
| P&L t-stat, gross, unsmoothed | 0.36 | 0.96 |
| Sharpe, gross, best-net half-life | 0.15 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | 0.00 |
| best-net half-life | 10 | 10 |
| style R² | 0.05 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.15 | **0.17** | -0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.10 | 0.12 | -0.02 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.05 | -0.10 | -0.05 | 0.05 | -0.09 | -0.05 | -0.05 | -0.08 | 0.02 | 0.02 | 0.06 | 0.04 | 0.17 | -0.06 | 0.05 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.10 | -0.40% | 0.29% | 2.3% |
| 2 | -0.24 | 0.12 | -0.34% | 0.27% | 2.1% |
| 5 | -0.23 | 0.13 | -0.33% | 0.26% | 2.1% |
| 10 | -0.20 | 0.15 | -0.29% | 0.26% | 2.1% |
| 20 | -0.28 | 0.07 | -0.40% | 0.26% | 2.0% |
| 40 | -0.24 | 0.12 | -0.34% | 0.25% | 2.0% |
| 60 | -0.27 | 0.09 | -0.38% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.02 | -0.01 | -0.01 | -0.01 | -0.02 | -0.01 | -0.02 | -0.02 | -0.01 | -0.01 | -0.01 | -0.01 | -0.02 | -0.02 | -0.01 | -0.01 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 1.69 | 1.30 | 1.83 | 1.42 | 1.69 | 1.30 |
| 2013 | 0.25 | 0.33 | -0.08 | 0.53 | 0.09 | 0.33 | -0.08 |
| 2014 | 0.17 | 0.96 | 0.57 | 0.91 | 0.49 | 0.96 | 0.57 |
| 2015 | 0.05 | 0.83 | 0.46 | 0.64 | 0.25 | 0.83 | 0.46 |
| 2016 | 0.29 | 0.31 | -0.02 | 0.43 | 0.08 | 0.31 | -0.02 |
| 2017 | -0.03 | -0.26 | -0.70 | -0.42 | -0.88 | -0.26 | -0.70 |
| 2018 | -0.50 | -0.51 | -0.89 | -0.56 | -0.95 | -0.51 | -0.89 |
| 2019 | 0.13 | 0.72 | 0.36 | 0.79 | 0.42 | 0.72 | 0.36 |
| 2020 | -0.61 | -1.52 | -1.84 | -1.64 | -1.97 | -1.52 | -1.84 |
| 2021 | -0.32 | -0.14 | -0.45 | -0.48 | -0.83 | -0.14 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.15

- Top 1% of name-days: -47% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.28% against 0.22%).
- Against the market: long side -0.23% a year (Sharpe -0.16), short side 0.45% (Sharpe 0.32; positive = its names lagged the market); long share -106%. Raw: long 7.64%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.20% | 0.23 | 0.31 |
| mid | 155% | 0.34% | 0.40 | 0.33 |
| high | -146% | -0.32% | -0.39 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.099% | 45.1% | 2517 |
| PAYC@2014-04-15 | PAYC | -0.085% | -38.9% | 1701 |
| THC@2004-01-02 | THC | 0.081% | 37.2% | 2329 |
| FPL@2004-01-02 | NEE | 0.081% | 37.1% | 2517 |
| CDIS@2004-01-02 | HLX | 0.079% | 35.9% | 1075 |
| ALGN@2004-01-02 | ALGN | -0.075% | -34.1% | 2517 |
| CWT@2004-01-02 | CWT | 0.071% | 32.3% | 2517 |
| FB@2012-05-18 | FB | -0.069% | -31.4% | 2162 |
| MPWR@2004-11-19 | MPWR | -0.068% | -31.1% | 2428 |
| CCw@2015-06-19 | CC | -0.067% | -30.7% | 1385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00254 | 146.0% | -0.3713% | -17.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00306 | 62.9% | -0.1926% | -8.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00214 | 84.2% | 0.1801% | 8.2% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00322 | 55.7% | -0.1792% | -8.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00155 | 114.4% | -0.1768% | -8.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00272 | -64.1% | 0.1744% | 8.0% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00224 | 75.0% | 0.1680% | 7.7% |  |
| 2017-09-21 | CCC@2004-01-02 | CCC | -0.00254 | 62.1% | -0.1575% | -7.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00211 | 68.6% | 0.1445% | 6.6% |  |
| 2020-03-19 | RRR@2016-04-27 | RRR | -0.00265 | 53.7% | -0.1425% | -6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: -202% of the gross P&L (13% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.20% against 0.15%).
- Against the market: long side -0.30% a year (Sharpe -0.20), short side 0.45% (Sharpe 0.32; positive = its names lagged the market); long share -203%. Raw: long 7.57%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 0.13% | 0.15 | 0.31 |
| mid | 256% | 0.38% | 0.44 | 0.33 |
| high | -246% | -0.36% | -0.43 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.099% | 67.4% | 2517 |
| PAYC@2014-04-15 | PAYC | -0.086% | -58.9% | 1701 |
| FPL@2004-01-02 | NEE | 0.081% | 55.5% | 2517 |
| THC@2004-01-02 | THC | 0.077% | 52.5% | 2289 |
| ALGN@2004-01-02 | ALGN | -0.076% | -51.8% | 2517 |
| CDIS@2004-01-02 | HLX | 0.075% | 50.9% | 1055 |
| CWT@2004-01-02 | CWT | 0.071% | 48.1% | 2517 |
| FB@2012-05-18 | FB | -0.069% | -46.9% | 2162 |
| MPWR@2004-11-19 | MPWR | -0.068% | -46.5% | 2428 |
| CCw@2015-06-19 | CC | -0.067% | -46.0% | 1385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00239 | 146.0% | -0.3490% | -23.8% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00304 | 62.9% | -0.1914% | -13.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00218 | 84.2% | 0.1836% | 12.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00159 | 114.4% | -0.1823% | -12.5% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00229 | 75.0% | 0.1719% | 11.7% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00261 | -64.1% | 0.1676% | 11.4% |  |
| 2017-09-21 | CCC@2004-01-02 | CCC | -0.00255 | 62.1% | -0.1585% | -10.8% |  |
| 2020-03-19 | RRR@2016-04-27 | RRR | -0.00277 | 53.7% | -0.1491% | -10.2% |  |
| 2019-08-15 | BGG@2004-01-02 | BGG | -0.00309 | -44.5% | 0.1377% | 9.4% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00195 | 69.6% | -0.1358% | -9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.08 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **52,096**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
