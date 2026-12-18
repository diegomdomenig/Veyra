# r2_fq46_intangible_adj_bp__xmom

Rank of the main score less its fit on the rank of 12-1 momentum: intangible-adjusted value at equal momentum.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 12% / -11% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.66 |
| IC t-stat (Newey-West, 10 lags) | -1.92 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.12% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.47 |
| residual Sharpe after momentum and reversal | 0.71 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.42 |
| rank IC x 100 | -0.18 | -0.36 |
| IC t-stat | -1.92 | -2.68 |
| P&L t-stat, gross, unsmoothed | 1.51 | 1.40 |
| Sharpe, gross, best-net half-life | 0.46 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.18 |
| best-net half-life | 2 | 2 |
| style R² | 0.48 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.57 | **0.71** | -0.14 | 0.04 | 0.16 |
| unsmoothed (h0) | 0.57 | 0.71 | -0.14 | 0.04 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.14 | -0.14 | -0.02 | 0.10 | -0.08 | -0.38 | -0.01 | -0.42 | -0.04 | 0.29 | 0.55 | 0.24 | 0.15 | -0.26 | 0.48 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.57 | 0.16% | 0.51% | 4.1% |
| 2 | 0.11 | 0.46 | 0.17% | 0.32% | 2.5% |
| 5 | 0.06 | 0.39 | 0.09% | 0.28% | 2.2% |
| 10 | 0.00 | 0.32 | 0.01% | 0.26% | 2.0% |
| 20 | -0.05 | 0.26 | -0.08% | 0.25% | 2.0% |
| 40 | -0.08 | 0.23 | -0.13% | 0.24% | 1.9% |
| 60 | -0.09 | 0.22 | -0.14% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.19 | -0.20 | -0.20 | -0.21 | -0.21 | -0.21 | -0.22 | -0.22 | -0.21 | -0.22 | -0.22 | -0.23 | -0.24 | -0.24 | -0.24 | -0.25 | -0.25 | -0.26 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 1.14 | 0.55 | 1.14 | 0.55 | 1.05 | 0.64 |
| 2013 | -0.15 | 0.52 | -0.04 | 0.52 | -0.04 | 0.51 | 0.09 |
| 2014 | 0.02 | 0.41 | -0.14 | 0.41 | -0.14 | 0.43 | 0.02 |
| 2015 | -0.55 | -0.29 | -0.76 | -0.29 | -0.76 | -0.39 | -0.73 |
| 2016 | 0.43 | 1.82 | 1.32 | 1.82 | 1.32 | 1.82 | 1.45 |
| 2017 | -0.61 | -1.73 | -2.27 | -1.73 | -2.27 | -1.79 | -2.21 |
| 2018 | -0.17 | 0.43 | -0.09 | 0.43 | -0.09 | 0.26 | -0.13 |
| 2019 | -0.69 | -0.47 | -0.96 | -0.47 | -0.96 | -0.50 | -0.87 |
| 2020 | -0.37 | 0.50 | 0.09 | 0.50 | 0.09 | 0.06 | -0.26 |
| 2021 | 0.30 | 2.46 | 2.12 | 2.46 | 2.12 | 2.41 | 2.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.57

- Top 1% of name-days: 79% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.89% against 0.92%).
- Against the market: long side 0.70% a year (Sharpe 0.50), short side 0.21% (Sharpe 0.20; positive = its names lagged the market); long share 77%. Raw: long 8.59%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 121% | 1.11% | 1.10 | 0.34 |
| mid | -37% | -0.34% | -0.31 | 0.33 |
| high | 16% | 0.15% | 0.18 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.064% | -7.0% | 2517 |
| MU@2004-01-02 | MU | 0.046% | 5.1% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.046% | -5.0% | 1471 |
| MOH@2004-01-02 | MOH | -0.039% | -4.2% | 2517 |
| PCS@2007-04-19 | TMUS | 0.037% | 4.0% | 2517 |
| UBNT@2011-10-14 | UI | -0.036% | -3.9% | 2307 |
| AVII@2004-01-02 | SRPT | 0.035% | 3.9% | 2327 |
| LNG@2004-01-02 | LNG | -0.035% | -3.9% | 2517 |
| BAC@2004-01-02 | BAC | 0.035% | 3.8% | 2517 |
| NAV@2004-01-02 |  | -0.035% | -3.8% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00071 | 281.1% | -0.1986% | -2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00065 | 295.4% | -0.1923% | -2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00099 | 151.2% | -0.1499% | -1.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00156 | -87.3% | 0.1363% | 1.5% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00115 | 114.4% | -0.1319% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00057 | 230.9% | 0.1314% | 1.4% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00166 | 76.6% | -0.1269% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00064 | 193.5% | 0.1231% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00081 | 145.0% | -0.1169% | -1.3% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00160 | 71.6% | -0.1144% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.11 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **48,638**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
