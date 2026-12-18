# r2_in2_buy_vs_pay__ctr0p5_z_h120

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, decayed over 120 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.55 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 198% / 22% / 52% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.84 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.64 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.57 | 0.52 |
| residual Sharpe after momentum and reversal | 0.55 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.60 |
| rank IC x 100 | -0.08 | -0.05 |
| IC t-stat | -0.84 | -0.59 |
| P&L t-stat, gross, unsmoothed | 1.86 | 1.69 |
| Sharpe, gross, best-net half-life | 0.58 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.55** | -0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.57 | 0.58 | -0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | -0.00 | -0.09 | 0.05 | 0.02 | -0.05 | -0.09 | 0.01 | 0.01 | 0.06 | -0.01 | -0.02 | 0.02 | -0.01 | 0.03 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.57 | 0.13% | 0.62% | 4.9% |
| 2 | 0.09 | 0.52 | 0.16% | 0.49% | 3.9% |
| 5 | 0.10 | 0.49 | 0.17% | 0.44% | 3.5% |
| 10 | 0.11 | 0.48 | 0.19% | 0.40% | 3.2% |
| 20 | 0.12 | 0.48 | 0.20% | 0.36% | 2.9% |
| 40 | 0.18 | 0.53 | 0.31% | 0.33% | 2.6% |
| 60 | 0.25 | 0.58 | 0.41% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.09 | -0.10 | -0.11 | -0.10 | -0.11 | -0.13 | -0.15 | -0.16 | -0.15 | -0.16 | -0.17 | -0.16 | -0.19 | -0.19 | -0.23 | -0.22 | -0.22 | -0.22 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -0.09 | -0.38 | 0.22 | -0.26 | -0.09 | -0.38 |
| 2013 | 0.25 | -0.58 | -0.96 | -0.48 | -0.99 | -0.58 | -0.96 |
| 2014 | -0.19 | -0.06 | -0.44 | -0.79 | -1.38 | -0.06 | -0.44 |
| 2015 | -0.34 | 0.34 | 0.00 | -0.07 | -0.56 | 0.34 | 0.00 |
| 2016 | -0.15 | 2.56 | 2.21 | 2.19 | 1.70 | 2.56 | 2.21 |
| 2017 | 0.20 | 0.21 | -0.16 | 0.86 | 0.32 | 0.21 | -0.16 |
| 2018 | -0.11 | -0.56 | -0.89 | 0.01 | -0.53 | -0.56 | -0.89 |
| 2019 | -0.33 | 1.79 | 1.50 | 1.54 | 1.11 | 1.79 | 1.50 |
| 2020 | 0.09 | 1.17 | 0.83 | 1.02 | 0.53 | 1.17 | 0.83 |
| 2021 | -0.22 | 0.52 | 0.17 | 0.74 | 0.24 | 0.52 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: 198% of the gross P&L (22% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.81% against 0.97%).
- Against the market: long side 0.75% a year (Sharpe 0.38), short side 0.19% (Sharpe 0.13; positive = its names lagged the market); long share 80%. Raw: long 8.64%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.53% | 0.45 | 0.33 |
| mid | 11% | 0.11% | 0.09 | 0.32 |
| high | 34% | 0.33% | 0.38 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.130% | 13.4% | 336 |
| AVII@2004-01-02 | SRPT | 0.112% | 11.5% | 2328 |
| ITCI@2014-01-31 | ITCI | 0.108% | 11.2% | 1595 |
| TDG@2006-03-15 | TDG | 0.098% | 10.1% | 2517 |
| MNK@2013-07-01 | MNK | 0.094% | 9.7% | 1302 |
| UPWK@2018-10-03 | UPWK | 0.094% | 9.7% | 568 |
| FFIN@2004-01-02 | FFIN | 0.083% | 8.6% | 2517 |
| RCAP@2013-06-05 | RCAP | -0.073% | -7.6% | 252 |
| OVAS@2013-04-30 | OVAS | -0.073% | -7.6% | 463 |
| LC@2014-12-11 | LC | -0.071% | -7.3% | 819 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00480 | 199.7% | 0.9592% | 9.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00469 | 193.5% | 0.9078% | 9.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00568 | 87.3% | 0.4959% | 5.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00443 | -81.2% | -0.3599% | -3.7% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00302 | 112.2% | 0.3383% | 3.5% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00637 | 51.3% | 0.3265% | 3.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00365 | 87.7% | -0.3200% | -3.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00490 | -64.1% | 0.3140% | 3.3% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00432 | 71.9% | 0.3111% | 3.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00279 | 103.9% | 0.2900% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: 181% of the gross P&L (26% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.91% against 0.99%).
- Against the market: long side 0.68% a year (Sharpe 0.30), short side 0.29% (Sharpe 0.16; positive = its names lagged the market); long share 70%. Raw: long 8.57%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.55% | 0.47 | 0.32 |
| mid | 13% | 0.13% | 0.10 | 0.32 |
| high | 32% | 0.32% | 0.32 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.117% | 11.7% | 336 |
| MDCA@2004-01-02 | MDCA | 0.109% | 11.0% | 692 |
| ITCI@2014-01-31 | ITCI | 0.105% | 10.6% | 1595 |
| MNK@2013-07-01 | MNK | 0.094% | 9.4% | 1302 |
| AVII@2004-01-02 | SRPT | 0.090% | 9.0% | 2328 |
| UPWK@2018-10-03 | UPWK | 0.087% | 8.8% | 568 |
| TDG@2006-03-15 | TDG | 0.086% | 8.7% | 2517 |
| MDCO@2004-01-02 |  | 0.085% | 8.5% | 2034 |
| TROX@2012-06-18 | TROX | -0.081% | -8.1% | 1658 |
| LC@2014-12-11 | LC | -0.077% | -7.7% | 819 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00492 | 193.5% | 0.9517% | 9.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00411 | 199.7% | 0.8205% | 8.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00496 | 87.3% | 0.4331% | 4.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00272 | 112.2% | 0.3052% | 3.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00376 | -81.2% | -0.3050% | -3.1% | yes |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00509 | -59.5% | 0.3030% | 3.1% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00558 | 51.3% | 0.2862% | 2.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00395 | 66.2% | -0.2618% | -2.6% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00542 | 48.3% | 0.2617% | 2.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00396 | -64.1% | 0.2540% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.13 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **23,214**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
