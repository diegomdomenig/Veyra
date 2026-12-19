# r2_pa59_ll_overnight_peer_gap__bal

PA59 (ON-t) with the two legs at equal weight: robust z of the peer term (b x peers' overnight residual / sd) plus robust z of minus the own overnight residual / sd.

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.13 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -294% / 10% / -206% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.05 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -12.68 |
| Sharpe, net, traded one session later | -2.03 |
| Sharpe, net of the cost model ($100M) | -4.17 |
| annual return, net of 5 bps | -3.64% |
| daily turnover | 15.1% |
| cost-model cost a year | 5.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.30% / -0.21% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.12 |
| residual Sharpe after momentum and reversal | 0.13 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.11 |
| rank IC x 100 | 0.13 | 0.10 |
| IC t-stat | 1.05 | 0.78 |
| P&L t-stat, gross, unsmoothed | 0.22 | 0.19 |
| Sharpe, gross, best-net half-life | -0.90 | -1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.20 | -2.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.13** | 0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.14 | 0.13 | 0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.06 | -0.03 | -0.13 | -0.03 | 0.04 | -0.04 | -0.10 | -0.19 | 0.02 | 0.24 | 0.40 | 0.15 | 0.35 | -0.14 | 0.26 | -3.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.68 | 0.14 | -16.80% | 16.73% | 132.8% |
| 2 | -7.13 | -0.16 | -10.30% | 9.82% | 77.9% |
| 5 | -4.96 | -0.23 | -7.15% | 6.56% | 52.1% |
| 10 | -3.60 | -0.19 | -5.19% | 4.67% | 37.0% |
| 20 | -2.77 | -0.42 | -4.13% | 3.26% | 25.9% |
| 40 | -2.43 | -0.83 | -3.85% | 2.29% | 18.2% |
| 60 | -2.20 | -0.90 | -3.64% | 1.90% | 15.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | -0.08 | 0.03 | -0.00 | -0.03 | -0.06 | -0.04 | 0.01 | -0.32 | -0.25 | 0.06 | 0.03 | 0.14 | 0.07 | 0.11 | -0.10 | 0.09 | 0.09 | 0.06 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.12 | 0.01 | -11.35 | 0.01 | -11.35 | -0.23 | -1.45 |
| 2023 | 0.14 | 0.31 | -14.69 | 0.31 | -14.69 | -1.70 | -3.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: -294% of the gross P&L (10% of the absolute contributions); top 10 names: -206%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.17% against 0.19%).
- Against the market: long side 0.76% a year (Sharpe 0.87), short side -0.57% (Sharpe -0.69; positive = its names lagged the market); long share 400%. Raw: long 1.69%, short -1.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 526% | 0.98% | 1.09 | 0.32 |
| mid | 3% | 0.00% | 0.01 | 0.32 |
| high | -429% | -0.80% | -0.86 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TPIC@2016-07-22 | TPIC | 0.130% | 69.7% | 439 |
| NTRA@2015-07-02 | NTRA | 0.116% | 62.6% | 501 |
| SNTA@2007-02-06 | MDGL | -0.111% | -59.6% | 501 |
| BBBY@2004-01-02 | BBBY | -0.111% | -59.5% | 185 |
| ENPH@2012-03-30 | ENPH | -0.109% | -58.9% | 501 |
| SEDG@2015-03-26 | SEDG | -0.106% | -56.9% | 501 |
| RETA@2016-05-26 | RETA | -0.101% | -54.5% | 407 |
| DMYI@2021-01-04 | IONQ | -0.098% | -52.9% | 285 |
| TWST@2018-10-31 | TWST | 0.097% | 52.0% | 501 |
| FVRR@2019-06-13 | FVRR | -0.089% | -48.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00092 | 198.9% | -0.1828% | -49.4% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00060 | 268.1% | -0.1603% | -43.3% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00114 | 87.5% | 0.0996% | 26.9% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00075 | 118.4% | 0.0891% | 24.1% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00127 | 68.4% | -0.0867% | -23.4% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00063 | 124.8% | 0.0783% | 21.2% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00113 | -67.2% | 0.0756% | 20.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00078 | 97.0% | 0.0754% | 20.4% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00081 | 92.9% | -0.0751% | -20.3% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | -0.00104 | 68.5% | -0.0714% | -19.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.19 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **6,854**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
