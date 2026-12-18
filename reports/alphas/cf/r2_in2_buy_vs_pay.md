# r2_in2_buy_vs_pay

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); x = ln(1 + r) capped at ln 6, linearly decayed over 60 sessions, summed over owners.

Family IN, catalogue idea IN2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.15 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.25 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 173% / 14% / -28% |
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 1.59 |
| IC t-stat (Newey-West, 10 lags) | 2.55 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0113 / 1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.94% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 1.22% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.54 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.70 | 0.36 |
| residual Sharpe after momentum and reversal | 1.15 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 0.62 |
| rank IC x 100 | 0.69 | 0.14 |
| IC t-stat | 2.55 | 0.64 |
| P&L t-stat, gross, unsmoothed | 1.05 | 0.54 |
| Sharpe, gross, best-net half-life | 1.02 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.02 | **1.15** | -0.09 | 0.02 | 0.11 |
| unsmoothed (h0) | 0.70 | 0.81 | -0.11 | 0.04 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.09 | -0.20 | -0.14 | -0.04 | 0.06 | -0.29 | -0.09 | -0.08 | -0.01 | 0.33 | 0.36 | 0.15 | 0.42 | -0.05 | 0.35 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.70 | 0.26% | 0.68% | 5.4% |
| 2 | 0.17 | 0.63 | 0.29% | 0.55% | 4.3% |
| 5 | 0.24 | 0.67 | 0.41% | 0.50% | 3.9% |
| 10 | 0.34 | 0.76 | 0.58% | 0.46% | 3.6% |
| 20 | 0.49 | 0.90 | 0.79% | 0.41% | 3.3% |
| 40 | 0.59 | 0.99 | 0.91% | 0.37% | 2.9% |
| 60 | 0.62 | 1.02 | 0.94% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.66 | 0.63 | 0.64 | 0.66 | 0.68 | 0.68 | 0.61 | 0.65 | 0.63 | 0.60 | 0.55 | 0.56 | 0.55 | 0.56 | 0.57 | 0.57 | 0.57 | 0.56 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.62 | 1.62 | 1.20 | 0.93 | 0.37 | 1.62 | 1.20 |
| 2023 | 0.77 | 0.41 | 0.03 | 0.47 | -0.06 | 0.41 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.02

- Top 1% of name-days: 173% of the gross P&L (14% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 1.82% against 1.54%).
- Against the market: long side 0.31% a year (Sharpe 0.20), short side 1.22% (Sharpe 1.33; positive = its names lagged the market); long share 20%. Raw: long 1.23%, short 0.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.10% | 0.10 | 0.35 |
| mid | 21% | 0.32% | 0.36 | 0.33 |
| high | 73% | 1.12% | 1.37 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | -0.278% | -18.0% | 378 |
| SMCI@2007-03-29 | SMCI | 0.170% | 11.1% | 376 |
| JWS@2020-07-06 | CANO | -0.154% | -10.0% | 103 |
| MNDL@2013-06-12 | APPS | -0.138% | -8.9% | 461 |
| GMHI@2019-03-25 | LAZR | -0.133% | -8.6% | 400 |
| XM@2021-01-28 |  | -0.116% | -7.5% | 355 |
| TDW@2004-01-02 | TDW | 0.113% | 7.4% | 270 |
| BHVN@2022-10-04 | BHVN | 0.105% | 6.8% | 62 |
| RSVA@2021-01-05 | ENVX | 0.104% | 6.8% | 500 |
| CDLX@2018-02-09 | CDLX | -0.103% | -6.7% | 293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00266 | -67.2% | -0.1787% | -5.8% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | 0.00218 | -62.6% | -0.1362% | -4.5% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00044 | 268.1% | -0.1170% | -3.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00044 | 259.7% | -0.1141% | -3.7% |  |
| 2023-05-05 | RILY@2015-07-16 | RILY | 0.00359 | 30.6% | 0.1099% | 3.6% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00202 | 53.7% | 0.1083% | 3.5% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | 0.00202 | -53.4% | -0.1078% | -3.5% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00129 | -80.4% | -0.1038% | -3.4% | yes |
| 2023-07-31 | SVFC@2021-03-09 | SYM | 0.00204 | 50.6% | 0.1033% | 3.4% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | 0.00201 | 50.7% | 0.1018% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: 211% of the gross P&L (16% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.50% against 1.19%).
- Against the market: long side -0.06% a year (Sharpe -0.03), short side 1.25% (Sharpe 1.01; positive = its names lagged the market); long share -5%. Raw: long 0.84%, short 0.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.05% | -0.04 | 0.35 |
| mid | 34% | 0.40% | 0.43 | 0.33 |
| high | 70% | 0.84% | 0.84 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALGN@2004-01-02 | ALGN | 0.180% | 15.1% | 501 |
| HMST@2012-02-10 | HMST | 0.174% | 14.6% | 461 |
| CDLX@2018-02-09 | CDLX | -0.168% | -14.1% | 293 |
| SI@2019-11-07 | SI | 0.159% | 13.4% | 314 |
| SMCI@2007-03-29 | SMCI | 0.149% | 12.5% | 376 |
| CVNA@2017-04-28 | CVNA | -0.134% | -11.3% | 481 |
| RDFN@2017-07-28 | RDFN | 0.124% | 10.4% | 420 |
| BBBY@2004-01-02 | BBBY | 0.124% | 10.4% | 190 |
| TWST@2018-10-31 | TWST | 0.119% | 10.0% | 501 |
| KOD@2018-10-04 | KOD | -0.109% | -9.1% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00230 | -80.4% | -0.1849% | -7.8% | yes |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | 0.00274 | -62.6% | -0.1715% | -7.3% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00229 | -67.2% | -0.1540% | -6.5% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00213 | 71.8% | 0.1529% | 6.5% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | 0.00254 | -53.4% | -0.1357% | -5.7% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00198 | 66.3% | 0.1310% | 5.5% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | 0.00249 | 50.7% | 0.1263% | 5.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00047 | 268.1% | -0.1247% | -5.3% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | 0.00240 | 51.2% | 0.1227% | 5.2% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | 0.00268 | -42.9% | -0.1152% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.73 | 0.70 |

## Trials

Trials in this window, every evaluation counted: **1,632**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
