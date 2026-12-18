# r2_fq46_intangible_adj_bp__init

As the main score plus the start values the 16-quarter window leaves out, extrapolated from inside it (the window's oldest 4 quarters' mean flow x 4 / 0.30, depreciated over the window); reads no data outside the window.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 120% / 12% / -39% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.91 |
| IC t-stat (Newey-West, 10 lags) | -2.69 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0032 / -2.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.41 |
| residual Sharpe after momentum and reversal | 0.88 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.37 |
| rank IC x 100 | -0.32 | -0.49 |
| IC t-stat | -2.69 | -2.96 |
| P&L t-stat, gross, unsmoothed | 1.16 | 1.25 |
| Sharpe, gross, best-net half-life | 0.41 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.21 |
| best-net half-life | 0 | 0 |
| style R² | 0.68 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.88** | -0.33 | 0.04 | 0.50 |
| unsmoothed (h0) | 0.41 | 0.88 | -0.33 | 0.04 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.18 | -0.18 | -0.02 | 0.08 | -0.06 | -0.66 | -0.06 | -0.46 | -0.09 | 0.36 | 0.57 | 0.31 | 0.25 | -0.31 | 0.68 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.41 | 0.21% | 0.41% | 3.3% |
| 2 | 0.07 | 0.33 | 0.15% | 0.29% | 2.3% |
| 5 | 0.02 | 0.27 | 0.04% | 0.27% | 2.1% |
| 10 | -0.02 | 0.22 | -0.04% | 0.25% | 2.0% |
| 20 | -0.05 | 0.18 | -0.11% | 0.25% | 2.0% |
| 40 | -0.07 | 0.17 | -0.14% | 0.24% | 1.9% |
| 60 | -0.08 | 0.16 | -0.16% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.32 | -0.33 | -0.34 | -0.35 | -0.35 | -0.36 | -0.36 | -0.36 | -0.35 | -0.36 | -0.36 | -0.37 | -0.37 | -0.37 | -0.37 | -0.38 | -0.38 | -0.39 | -0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 0.57 | 0.22 | 0.57 | 0.22 | 0.57 | 0.22 |
| 2013 | -0.15 | 0.62 | 0.18 | 0.62 | 0.18 | 0.62 | 0.18 |
| 2014 | -0.09 | 0.47 | 0.07 | 0.47 | 0.07 | 0.47 | 0.07 |
| 2015 | -1.04 | -0.75 | -1.01 | -0.75 | -1.01 | -0.75 | -1.01 |
| 2016 | 0.53 | 2.04 | 1.71 | 2.04 | 1.71 | 2.04 | 1.71 |
| 2017 | -0.75 | -1.69 | -2.12 | -1.69 | -2.12 | -1.69 | -2.12 |
| 2018 | -0.41 | 0.02 | -0.35 | 0.02 | -0.35 | 0.02 | -0.35 |
| 2019 | -0.72 | -0.02 | -0.31 | -0.02 | -0.31 | -0.02 | -0.31 |
| 2020 | -0.64 | 0.29 | 0.04 | 0.29 | 0.04 | 0.29 | 0.04 |
| 2021 | 0.27 | 2.20 | 1.91 | 2.20 | 1.91 | 2.20 | 1.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: 120% of the gross P&L (12% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.84% against 0.87%).
- Against the market: long side 0.83% a year (Sharpe 0.49), short side 0.04% (Sharpe 0.04; positive = its names lagged the market); long share 96%. Raw: long 8.72%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 141% | 1.23% | 1.15 | 0.34 |
| mid | -58% | -0.51% | -0.39 | 0.33 |
| high | 17% | 0.15% | 0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.070% | -8.0% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.046% | -5.3% | 1471 |
| NAV@2004-01-02 |  | -0.040% | -4.6% | 2391 |
| MU@2004-01-02 | MU | 0.040% | 4.6% | 2517 |
| MOH@2004-01-02 | MOH | -0.039% | -4.5% | 2517 |
| UBNT@2011-10-14 | UI | -0.039% | -4.5% | 2307 |
| LNG@2004-01-02 | LNG | -0.039% | -4.4% | 2517 |
| IMMU@2004-01-02 |  | -0.036% | -4.2% | 921 |
| STRP@2013-08-01 |  | -0.035% | -4.0% | 565 |
| DPZ@2004-07-13 | DPZ | -0.035% | -4.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2509% | -2.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1778% | 2.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00120 | 140.1% | -0.1674% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00086 | 193.5% | 0.1658% | 1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1551% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00102 | 145.0% | -0.1482% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00098 | 151.2% | -0.1477% | -1.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00125 | 114.4% | -0.1429% | -1.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00157 | -87.3% | 0.1374% | 1.6% | yes |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00159 | 76.6% | -0.1217% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.28 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **47,714**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
