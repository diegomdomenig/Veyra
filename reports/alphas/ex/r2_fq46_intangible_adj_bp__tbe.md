# r2_fq46_intangible_adj_bp__tbe

Tangible book-to-price within industry: ind((equity - goodwill - other intangibles) / market cap) (variant c).

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 12% / -24% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -1.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0009 / -1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.43 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.40 |
| residual Sharpe after momentum and reversal | 0.67 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.35 |
| rank IC x 100 | -0.09 | -0.26 |
| IC t-stat | -1.07 | -2.28 |
| P&L t-stat, gross, unsmoothed | 1.43 | 1.24 |
| Sharpe, gross, best-net half-life | 0.51 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.38 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.67** | -0.12 | 0.01 | 0.12 |
| unsmoothed (h0) | 0.51 | 0.67 | -0.12 | 0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.15 | 0.05 | 0.02 | 0.05 | -0.03 | -0.30 | -0.01 | -0.15 | -0.09 | 0.15 | 0.37 | 0.10 | -0.16 | -0.14 | 0.38 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.51 | 0.16% | 0.36% | 2.9% |
| 2 | 0.09 | 0.43 | 0.13% | 0.28% | 2.2% |
| 5 | 0.04 | 0.37 | 0.06% | 0.26% | 2.0% |
| 10 | 0.02 | 0.34 | 0.03% | 0.25% | 2.0% |
| 20 | -0.00 | 0.32 | -0.01% | 0.24% | 1.9% |
| 40 | -0.00 | 0.32 | -0.00% | 0.24% | 1.9% |
| 60 | 0.01 | 0.33 | 0.01% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.10 | -0.11 | -0.12 | -0.12 | -0.12 | -0.13 | -0.13 | -0.14 | -0.13 | -0.14 | -0.14 | -0.14 | -0.14 | -0.14 | -0.15 | -0.15 | -0.15 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.25 | -0.16 | 0.25 | -0.16 | 0.25 | -0.16 |
| 2013 | -0.43 | -0.92 | -1.37 | -0.92 | -1.37 | -0.92 | -1.37 |
| 2014 | 0.04 | 0.01 | -0.47 | 0.01 | -0.47 | 0.01 | -0.47 |
| 2015 | -0.58 | -0.40 | -0.74 | -0.40 | -0.74 | -0.40 | -0.74 |
| 2016 | 0.30 | 1.28 | 0.90 | 1.28 | 0.90 | 1.28 | 0.90 |
| 2017 | -0.29 | -0.53 | -1.00 | -0.53 | -1.00 | -0.53 | -1.00 |
| 2018 | 0.27 | 1.86 | 1.40 | 1.86 | 1.40 | 1.86 | 1.40 |
| 2019 | -0.46 | -0.27 | -0.73 | -0.27 | -0.73 | -0.27 | -0.73 |
| 2020 | 0.04 | 1.55 | 1.22 | 1.55 | 1.22 | 1.55 | 1.22 |
| 2021 | 0.25 | 1.36 | 0.97 | 1.36 | 0.97 | 1.36 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 61% of the gross P&L (12% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.77% against 0.78%).
- Against the market: long side 0.73% a year (Sharpe 0.49), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 94%. Raw: long 8.62%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 132% | 1.03% | 1.09 | 0.35 |
| mid | -32% | -0.25% | -0.25 | 0.33 |
| high | -1% | -0.01% | -0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.055% | -7.0% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.053% | -6.8% | 2517 |
| MU@2004-01-02 | MU | 0.040% | 5.1% | 2517 |
| MOH@2004-01-02 | MOH | -0.039% | -5.0% | 2517 |
| BYD@2004-01-02 | BYD | -0.038% | -4.9% | 2517 |
| LNG@2004-01-02 | LNG | -0.037% | -4.8% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.036% | -4.6% | 1471 |
| AMHC@2004-01-02 | TVTY | -0.034% | -4.4% | 2517 |
| PCS@2007-04-19 | TMUS | 0.034% | 4.4% | 2517 |
| SKX@2004-01-02 | SKX | 0.034% | 4.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00070 | 230.9% | 0.1610% | 2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00085 | 172.2% | -0.1469% | -1.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00122 | 114.4% | -0.1392% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00067 | 193.5% | 0.1289% | 1.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00147 | -87.3% | 0.1283% | 1.7% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00138 | 85.8% | -0.1185% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00083 | 140.1% | -0.1156% | -1.5% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00164 | 70.5% | -0.1155% | -1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00077 | 146.0% | 0.1118% | 1.4% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00132 | 81.4% | -0.1072% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.03 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **47,084**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
