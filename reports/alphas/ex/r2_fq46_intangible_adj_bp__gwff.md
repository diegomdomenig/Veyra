# r2_fq46_intangible_adj_bp__gwff

As the main score with goodwill carried from up to 3 quarters back where the period's goodwill is not tagged.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 121% / 12% / -25% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.90 |
| IC t-stat (Newey-West, 10 lags) | -2.69 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0031 / -2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.07 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.39 |
| residual Sharpe after momentum and reversal | 0.81 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.34 |
| rank IC x 100 | -0.31 | -0.49 |
| IC t-stat | -2.69 | -3.01 |
| P&L t-stat, gross, unsmoothed | 1.07 | 1.16 |
| Sharpe, gross, best-net half-life | 0.38 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.18 |
| best-net half-life | 0 | 0 |
| style R² | 0.66 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.81** | -0.31 | 0.04 | 0.48 |
| unsmoothed (h0) | 0.38 | 0.81 | -0.31 | 0.04 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.19 | -0.16 | -0.02 | 0.09 | -0.05 | -0.64 | -0.06 | -0.44 | -0.10 | 0.34 | 0.57 | 0.29 | 0.21 | -0.30 | 0.66 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.38 | 0.11% | 0.41% | 3.3% |
| 2 | 0.03 | 0.29 | 0.05% | 0.29% | 2.3% |
| 5 | -0.02 | 0.23 | -0.04% | 0.27% | 2.1% |
| 10 | -0.06 | 0.19 | -0.11% | 0.25% | 2.0% |
| 20 | -0.09 | 0.16 | -0.17% | 0.25% | 2.0% |
| 40 | -0.10 | 0.15 | -0.20% | 0.24% | 1.9% |
| 60 | -0.10 | 0.15 | -0.21% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.31 | -0.32 | -0.34 | -0.34 | -0.34 | -0.34 | -0.35 | -0.35 | -0.34 | -0.34 | -0.35 | -0.36 | -0.36 | -0.36 | -0.36 | -0.37 | -0.37 | -0.38 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 0.57 | 0.22 | 0.57 | 0.22 | 0.57 | 0.22 |
| 2013 | -0.21 | 0.41 | -0.03 | 0.41 | -0.03 | 0.41 | -0.03 |
| 2014 | -0.09 | 0.18 | -0.22 | 0.18 | -0.22 | 0.18 | -0.22 |
| 2015 | -1.00 | -0.74 | -1.00 | -0.74 | -1.00 | -0.74 | -1.00 |
| 2016 | 0.46 | 1.84 | 1.50 | 1.84 | 1.50 | 1.84 | 1.50 |
| 2017 | -0.70 | -1.63 | -2.08 | -1.63 | -2.08 | -1.63 | -2.08 |
| 2018 | -0.34 | 0.12 | -0.27 | 0.12 | -0.27 | 0.12 | -0.27 |
| 2019 | -0.70 | -0.05 | -0.36 | -0.05 | -0.36 | -0.05 | -0.36 |
| 2020 | -0.56 | 0.39 | 0.13 | 0.39 | 0.13 | 0.39 | 0.13 |
| 2021 | 0.24 | 2.23 | 1.92 | 2.23 | 1.92 | 2.23 | 1.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 121% of the gross P&L (12% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.75% against 0.77%).
- Against the market: long side 0.75% a year (Sharpe 0.44), short side 0.02% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 8.63%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 154% | 1.19% | 1.12 | 0.34 |
| mid | -63% | -0.49% | -0.38 | 0.33 |
| high | 9% | 0.07% | 0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.069% | -8.9% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.046% | -6.0% | 1471 |
| MU@2004-01-02 | MU | 0.042% | 5.4% | 2517 |
| MOH@2004-01-02 | MOH | -0.040% | -5.2% | 2517 |
| LNG@2004-01-02 | LNG | -0.040% | -5.1% | 2517 |
| NAV@2004-01-02 |  | -0.040% | -5.1% | 2391 |
| UBNT@2011-10-14 | UI | -0.038% | -4.9% | 2307 |
| BAC@2004-01-02 | BAC | 0.036% | 4.7% | 2517 |
| RH@2012-11-02 | RH | -0.036% | -4.7% | 2055 |
| PCS@2007-04-19 | TMUS | 0.036% | 4.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2335% | -3.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00123 | 140.1% | -0.1724% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1656% | 2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00080 | 193.5% | 0.1541% | 2.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00127 | 114.4% | -0.1457% | -1.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00161 | -87.3% | 0.1405% | 1.8% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00091 | 151.2% | -0.1378% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00095 | 145.0% | -0.1375% | -1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00043 | 295.4% | -0.1275% | -1.6% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00158 | 76.6% | -0.1210% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.26 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **47,840**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
