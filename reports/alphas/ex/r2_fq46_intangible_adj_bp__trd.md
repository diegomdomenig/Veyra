# r2_fq46_intangible_adj_bp__trd

Tangible book plus R&D capital: ind((equity - goodwill - other intangibles + R&D capital) / market cap): acquired intangibles out, home-grown R&D in.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 12% / -9% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.59 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.11 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.55 |
| residual Sharpe after momentum and reversal | 0.90 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.47 |
| rank IC x 100 | -0.14 | -0.33 |
| IC t-stat | -1.59 | -2.69 |
| P&L t-stat, gross, unsmoothed | 2.11 | 1.70 |
| Sharpe, gross, best-net half-life | 0.74 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.28 |
| best-net half-life | 0 | 0 |
| style R² | 0.36 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.90** | -0.12 | 0.01 | 0.11 |
| unsmoothed (h0) | 0.74 | 0.90 | -0.12 | 0.01 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.14 | 0.11 | 0.01 | 0.05 | 0.01 | -0.30 | -0.01 | -0.14 | -0.12 | 0.09 | 0.30 | -0.03 | -0.20 | -0.08 | 0.36 | 0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.35 | 0.74 | 0.57% | 0.37% | 3.0% |
| 2 | 0.33 | 0.66 | 0.53% | 0.28% | 2.2% |
| 5 | 0.29 | 0.60 | 0.46% | 0.26% | 2.1% |
| 10 | 0.25 | 0.57 | 0.40% | 0.25% | 2.0% |
| 20 | 0.23 | 0.54 | 0.36% | 0.24% | 1.9% |
| 40 | 0.23 | 0.54 | 0.36% | 0.24% | 1.9% |
| 60 | 0.23 | 0.54 | 0.36% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.14 | -0.15 | -0.16 | -0.17 | -0.17 | -0.18 | -0.18 | -0.18 | -0.18 | -0.18 | -0.18 | -0.19 | -0.19 | -0.19 | -0.19 | -0.19 | -0.19 | -0.20 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.46 | 0.05 | 0.46 | 0.05 | 0.46 | 0.05 |
| 2013 | -0.46 | -0.58 | -1.03 | -0.58 | -1.03 | -0.58 | -1.03 |
| 2014 | 0.11 | 0.67 | 0.19 | 0.67 | 0.19 | 0.67 | 0.19 |
| 2015 | -0.67 | -0.13 | -0.49 | -0.13 | -0.49 | -0.13 | -0.49 |
| 2016 | 0.26 | 1.13 | 0.75 | 1.13 | 0.75 | 1.13 | 0.75 |
| 2017 | -0.36 | 0.13 | -0.31 | 0.13 | -0.31 | 0.13 | -0.31 |
| 2018 | 0.28 | 2.27 | 1.83 | 2.27 | 1.83 | 2.27 | 1.83 |
| 2019 | -0.58 | -0.13 | -0.56 | -0.13 | -0.56 | -0.13 | -0.56 |
| 2020 | -0.05 | 1.60 | 1.28 | 1.60 | 1.28 | 1.60 | 1.28 |
| 2021 | 0.18 | 1.43 | 1.05 | 1.43 | 1.05 | 1.43 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: 78% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.11% against 1.19%).
- Against the market: long side 0.99% a year (Sharpe 0.70), short side 0.19% (Sharpe 0.14; positive = its names lagged the market); long share 84%. Raw: long 8.88%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 1.13% | 1.09 | 0.35 |
| mid | -12% | -0.14% | -0.14 | 0.33 |
| high | 17% | 0.20% | 0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.056% | -4.7% | 2517 |
| CD@2004-01-02 | CAR | -0.053% | -4.5% | 2517 |
| MU@2004-01-02 | MU | 0.041% | 3.4% | 2517 |
| AVII@2004-01-02 | SRPT | 0.041% | 3.4% | 2327 |
| MOH@2004-01-02 | MOH | -0.039% | -3.3% | 2517 |
| BYD@2004-01-02 | BYD | -0.038% | -3.2% | 2517 |
| LNG@2004-01-02 | LNG | -0.037% | -3.1% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.036% | -3.1% | 1471 |
| RCAP@2013-06-05 | RCAP | 0.035% | 2.9% | 252 |
| SKX@2004-01-02 | SKX | 0.034% | 2.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 230.9% | 0.1970% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00087 | 193.5% | 0.1679% | 1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00123 | 114.4% | -0.1410% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00047 | 281.1% | -0.1322% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00094 | 140.1% | -0.1316% | -1.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00151 | -87.3% | 0.1315% | 1.1% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00145 | 85.8% | -0.1241% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00069 | 171.6% | 0.1190% | 1.0% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00165 | 70.5% | -0.1166% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 130.4% | 0.1141% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.08 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **48,848**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
