# r2_fq46_intangible_adj_bp__x

The main ratio across industries, without ind() (variant d).

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.14 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 272% / 13% / -58% |
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -1.07 |
| IC t-stat (Newey-West, 10 lags) | -3.24 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0042 / -3.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.21 |
| residual Sharpe after momentum and reversal | 0.53 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.17 |
| rank IC x 100 | -0.42 | -0.62 |
| IC t-stat | -3.24 | -3.43 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.63 |
| Sharpe, gross, best-net half-life | 0.14 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.69 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.53** | -0.37 | 0.03 | 0.51 |
| unsmoothed (h0) | 0.14 | 0.53 | -0.37 | 0.03 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.18 | -0.19 | -0.03 | 0.09 | -0.09 | -0.66 | -0.03 | -0.46 | -0.10 | 0.37 | 0.56 | 0.32 | 0.23 | -0.33 | 0.69 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.14 | -0.31% | 0.39% | 3.1% |
| 2 | -0.16 | 0.07 | -0.37% | 0.29% | 2.3% |
| 5 | -0.19 | 0.02 | -0.46% | 0.27% | 2.1% |
| 10 | -0.22 | -0.01 | -0.53% | 0.26% | 2.0% |
| 20 | -0.25 | -0.04 | -0.60% | 0.25% | 2.0% |
| 40 | -0.27 | -0.06 | -0.63% | 0.25% | 2.0% |
| 60 | -0.28 | -0.06 | -0.65% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.43 | -0.43 | -0.44 | -0.45 | -0.45 | -0.45 | -0.45 | -0.45 | -0.45 | -0.45 | -0.45 | -0.46 | -0.47 | -0.46 | -0.47 | -0.48 | -0.48 | -0.48 | -0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | 0.45 | 0.13 | 0.45 | 0.13 | 0.45 | 0.13 |
| 2013 | -0.41 | -0.18 | -0.57 | -0.18 | -0.57 | -0.18 | -0.57 |
| 2014 | -0.03 | 0.02 | -0.32 | 0.02 | -0.32 | 0.02 | -0.32 |
| 2015 | -1.15 | -0.85 | -1.09 | -0.85 | -1.09 | -0.85 | -1.09 |
| 2016 | 0.48 | 1.71 | 1.42 | 1.71 | 1.42 | 1.71 | 1.42 |
| 2017 | -0.84 | -2.10 | -2.47 | -2.10 | -2.47 | -2.10 | -2.47 |
| 2018 | -0.54 | -0.17 | -0.48 | -0.17 | -0.48 | -0.17 | -0.48 |
| 2019 | -0.83 | -0.20 | -0.45 | -0.20 | -0.45 | -0.20 | -0.45 |
| 2020 | -0.83 | -0.03 | -0.23 | -0.03 | -0.23 | -0.03 | -0.23 |
| 2021 | 0.19 | 2.01 | 1.76 | 2.01 | 1.76 | 2.01 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: 272% of the gross P&L (13% of the absolute contributions); top 10 names: -58%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.33% against 0.33%).
- Against the market: long side 0.60% a year (Sharpe 0.36), short side -0.27% (Sharpe -0.23; positive = its names lagged the market); long share 185%. Raw: long 8.48%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 358% | 1.17% | 0.90 | 0.34 |
| mid | -213% | -0.69% | -0.44 | 0.33 |
| high | -46% | -0.15% | -0.13 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.056% | -17.2% | 2517 |
| LNG@2004-01-02 | LNG | -0.051% | -15.5% | 2517 |
| PCS@2007-04-19 | TMUS | 0.049% | 14.9% | 2517 |
| NAV@2004-01-02 |  | -0.048% | -14.6% | 2391 |
| MWD@2004-01-02 | MS | 0.047% | 14.5% | 2517 |
| IBP@2014-02-13 | IBP | -0.046% | -14.0% | 1342 |
| UBNT@2011-10-14 | UI | -0.044% | -13.6% | 2307 |
| MU@2004-01-02 | MU | 0.044% | 13.5% | 2517 |
| GNRC@2010-02-11 | GNRC | -0.043% | -13.2% | 2517 |
| STRP@2013-08-01 |  | -0.043% | -13.1% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00212 | 114.4% | -0.2423% | -7.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00085 | 281.1% | -0.2390% | -7.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 230.9% | 0.2327% | 7.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00126 | 140.1% | -0.1764% | -5.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00110 | 151.2% | -0.1660% | -5.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00085 | 193.5% | 0.1636% | 5.0% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00219 | 70.5% | -0.1540% | -4.7% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | -0.00307 | 50.1% | -0.1539% | -4.7% |  |
| 2020-03-27 | CRC@2014-12-01 | CRC | -0.00315 | -46.6% | 0.1467% | 4.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00163 | -87.3% | 0.1426% | 4.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.34 | -0.64 |

## Trials

Trials in this window, every evaluation counted: **47,140**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
