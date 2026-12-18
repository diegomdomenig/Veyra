# r2_fq46_intangible_adj_bp__q8

As the main score with the capital stocks over 8 quarters instead of 16.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 110% / 12% / -28% |
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.86 |
| IC t-stat (Newey-West, 10 lags) | -2.57 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0028 / -2.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / -0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | 0.36 |
| residual Sharpe after momentum and reversal | 0.75 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.31 |
| rank IC x 100 | -0.28 | -0.47 |
| IC t-stat | -2.57 | -2.98 |
| P&L t-stat, gross, unsmoothed | 0.97 | 1.07 |
| Sharpe, gross, best-net half-life | 0.35 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.14 |
| best-net half-life | 0 | 0 |
| style R² | 0.64 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.35 | **0.75** | -0.29 | 0.03 | 0.46 |
| unsmoothed (h0) | 0.35 | 0.75 | -0.29 | 0.03 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.19 | -0.13 | -0.02 | 0.09 | -0.04 | -0.62 | -0.06 | -0.40 | -0.11 | 0.33 | 0.57 | 0.28 | 0.16 | -0.28 | 0.64 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.35 | 0.02% | 0.41% | 3.2% |
| 2 | -0.02 | 0.26 | -0.04% | 0.29% | 2.3% |
| 5 | -0.07 | 0.20 | -0.13% | 0.26% | 2.1% |
| 10 | -0.10 | 0.16 | -0.19% | 0.25% | 2.0% |
| 20 | -0.13 | 0.13 | -0.25% | 0.25% | 2.0% |
| 40 | -0.14 | 0.12 | -0.26% | 0.24% | 1.9% |
| 60 | -0.14 | 0.11 | -0.27% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.29 | -0.30 | -0.31 | -0.31 | -0.32 | -0.32 | -0.33 | -0.33 | -0.32 | -0.33 | -0.33 | -0.34 | -0.34 | -0.34 | -0.34 | -0.35 | -0.35 | -0.35 | -0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 0.54 | 0.18 | 0.54 | 0.18 | 0.54 | 0.18 |
| 2013 | -0.25 | 0.10 | -0.33 | 0.10 | -0.33 | 0.10 | -0.33 |
| 2014 | -0.08 | 0.05 | -0.37 | 0.05 | -0.37 | 0.05 | -0.37 |
| 2015 | -0.95 | -0.75 | -1.03 | -0.75 | -1.03 | -0.75 | -1.03 |
| 2016 | 0.42 | 1.71 | 1.36 | 1.71 | 1.36 | 1.71 | 1.36 |
| 2017 | -0.61 | -1.50 | -1.96 | -1.50 | -1.96 | -1.50 | -1.96 |
| 2018 | -0.27 | 0.19 | -0.21 | 0.19 | -0.21 | 0.19 | -0.21 |
| 2019 | -0.68 | -0.14 | -0.45 | -0.14 | -0.45 | -0.14 | -0.45 |
| 2020 | -0.45 | 0.54 | 0.26 | 0.54 | 0.26 | 0.54 | 0.26 |
| 2021 | 0.23 | 2.17 | 1.84 | 2.17 | 1.84 | 2.17 | 1.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.35

- Top 1% of name-days: 110% of the gross P&L (12% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.67% against 0.68%).
- Against the market: long side 0.69% a year (Sharpe 0.41), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 103%. Raw: long 8.58%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 182% | 1.23% | 1.16 | 0.34 |
| mid | -73% | -0.50% | -0.38 | 0.33 |
| high | -8% | -0.06% | -0.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.067% | -9.8% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.045% | -6.7% | 1471 |
| MU@2004-01-02 | MU | 0.043% | 6.3% | 2517 |
| MOH@2004-01-02 | MOH | -0.041% | -6.0% | 2517 |
| LNG@2004-01-02 | LNG | -0.040% | -5.9% | 2517 |
| RH@2012-11-02 | RH | -0.037% | -5.4% | 2055 |
| BAC@2004-01-02 | BAC | 0.037% | 5.4% | 2517 |
| NAV@2004-01-02 |  | -0.036% | -5.3% | 2391 |
| CD@2004-01-02 | CAR | -0.036% | -5.3% | 2517 |
| PCS@2007-04-19 | TMUS | 0.036% | 5.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00076 | 281.1% | -0.2127% | -3.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00124 | 140.1% | -0.1740% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1653% | 2.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00129 | 114.4% | -0.1476% | -2.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00163 | -87.3% | 0.1420% | 2.1% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00072 | 193.5% | 0.1401% | 2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00080 | 151.2% | -0.1214% | -1.8% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00171 | 70.5% | -0.1208% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00082 | 145.0% | -0.1194% | -1.8% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00153 | 76.6% | -0.1173% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.23 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **47,630**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
