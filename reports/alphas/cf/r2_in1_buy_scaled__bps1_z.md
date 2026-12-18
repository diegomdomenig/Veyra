# r2_in1_buy_scaled__bps1_z

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases of at least 1 bp of market cap; size LB, decayed over 40 sessions, z-scored.

Family IN, catalogue idea IN1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.74 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 122% / 35% / -142% |
| rank IC (1 session ahead), mean | 0.0137 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 2.22 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0055 / 1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.57 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 9.7% |
| cost-model cost a year | 6.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 1.08% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.17 |
| residual Sharpe after momentum and reversal | 0.59 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.23 |
| rank IC x 100 | 1.37 | 0.35 |
| IC t-stat | 2.22 | 0.99 |
| P&L t-stat, gross, unsmoothed | 0.63 | 0.23 |
| Sharpe, gross, best-net half-life | 0.53 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | -0.08 |
| best-net half-life | 0 | 0 |
| style R² | 0.14 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.59** | -0.16 | 0.05 | 0.06 |
| unsmoothed (h0) | 0.53 | 0.59 | -0.16 | 0.05 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.14 | 0.02 | -0.01 | 0.02 | 0.13 | -0.23 | -0.06 | 0.05 | -0.07 | 0.20 | 0.13 | -0.10 | 0.09 | -0.00 | 0.14 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.53 | 0.30% | 1.23% | 9.7% |
| 2 | -0.16 | 0.19 | -0.53% | 0.93% | 7.4% |
| 5 | -0.13 | 0.16 | -0.45% | 0.74% | 5.9% |
| 10 | -0.19 | 0.08 | -0.61% | 0.63% | 5.0% |
| 20 | -0.24 | 0.02 | -0.72% | 0.53% | 4.2% |
| 40 | -0.25 | 0.01 | -0.69% | 0.46% | 3.6% |
| 60 | -0.19 | 0.07 | -0.49% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.37 | 1.41 | 1.41 | 1.45 | 1.48 | 1.41 | 1.42 | 1.31 | 1.31 | 1.27 | 1.24 | 1.20 | 1.23 | 1.22 | 1.32 | 1.26 | 1.23 | 1.11 | 1.13 | 1.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.59 | -0.11 | -0.50 | -0.11 | -0.50 | -0.11 | -0.50 |
| 2023 | 1.13 | 1.32 | 0.82 | 1.32 | 0.82 | 1.32 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 122% of the gross P&L (35% of the absolute contributions); top 10 names: -142%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 2.29% against 1.78%).
- Against the market: long side 0.69% a year (Sharpe 0.14), short side 1.08% (Sharpe 0.34; positive = its names lagged the market); long share 39%. Raw: long 2.26%, short -0.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.22% | -0.09 | 0.45 |
| mid | 89% | 1.59% | 0.69 | 0.32 |
| high | 23% | 0.42% | 0.26 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOD@2018-10-04 | KOD | -0.857% | -48.2% | 40 |
| BBBY@2004-01-02 | BBBY | 0.706% | 39.7% | 190 |
| GPAC@2015-10-29 | PRPL | -0.515% | -28.9% | 83 |
| KRTX@2019-06-28 | KRTX | 0.511% | 28.8% | 475 |
| TPIC@2016-07-22 | TPIC | -0.476% | -26.8% | 434 |
| BBIO@2019-06-27 | BBIO | -0.417% | -23.4% | 496 |
| IHRT@2019-07-18 | IHRT | -0.384% | -21.6% | 308 |
| BAND@2017-11-10 | BAND | -0.380% | -21.4% | 496 |
| CUTR@2004-03-31 | CUTR | -0.356% | -20.0% | 456 |
| CTRN@2005-05-18 | CTRN | -0.352% | -19.8% | 496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.01687 | -80.4% | -1.3568% | -38.4% | yes |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.01113 | 71.8% | 0.7997% | 22.6% |  |
| 2023-11-02 | SBGI@2004-01-02 | SBGI | 0.01501 | 34.3% | 0.5149% | 14.6% |  |
| 2022-11-10 | CVNA@2017-04-28 | CVNA | 0.01449 | 31.6% | 0.4582% | 13.0% |  |
| 2022-08-05 | CVNA@2017-04-28 | CVNA | 0.01071 | 40.1% | 0.4292% | 12.1% |  |
| 2023-03-14 | FCBP@2004-01-02 | PACW | 0.01168 | 33.8% | 0.3952% | 11.2% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | 0.00913 | -42.9% | -0.3919% | -11.1% |  |
| 2022-08-08 | BBBY@2004-01-02 | BBBY | 0.00917 | 39.8% | 0.3653% | 10.3% |  |
| 2022-05-12 | CVNA@2017-04-28 | CVNA | 0.01465 | 24.7% | 0.3615% | 10.2% |  |
| 2022-08-19 | BBBY@2004-01-02 | BBBY | 0.00883 | -40.5% | -0.3581% | -10.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.32 | 1.22 | 1.19 |

## Trials

Trials in this window, every evaluation counted: **904**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
