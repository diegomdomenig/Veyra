# r2_pa59_ll_overnight_peer_gap

Overnight peer gap (ON-t): (b x the P_10 peers' overnight market residual into t - the stock's own) / sd of its overnight residual; b = 252-session slope of own on peers' overnight residual, clipped to [0, 2].

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.10** |
| Sharpe, gross, unsmoothed | -0.47 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.19 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.19 / -0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -42% / 12% / -525% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 0.74 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.75 |
| Sharpe, net, traded one session later | -1.19 |
| Sharpe, net of the cost model ($100M) | -3.06 |
| annual return, net of 5 bps | -2.81% |
| daily turnover | 14.7% |
| cost-model cost a year | 5.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.54% / -0.19% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.30 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | -0.47 | 0.30 |
| residual Sharpe after momentum and reversal | 0.19 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.29 |
| rank IC x 100 | 0.15 | 0.25 |
| IC t-stat | 0.74 | 0.73 |
| P&L t-stat, gross, unsmoothed | -0.67 | 0.40 |
| Sharpe, gross, best-net half-life | -0.36 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.40 | -0.69 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.10 | **0.19** | -0.16 | 0.14 | 0.34 |
| unsmoothed (h0) | -0.47 | -0.51 | 0.03 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.23 | -0.03 | 0.03 | 0.00 | 0.25 | -0.57 | -0.24 | -0.08 | -0.33 | 0.04 | 0.13 | 0.05 | 0.14 | -0.09 | 0.48 | -2.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.08 | -0.47 | -17.85% | 16.77% | 133.1% |
| 2 | -5.79 | -0.35 | -10.60% | 9.71% | 77.0% |
| 5 | -3.76 | -0.15 | -6.97% | 6.44% | 51.1% |
| 10 | -2.52 | 0.10 | -4.64% | 4.57% | 36.3% |
| 20 | -1.75 | 0.10 | -3.25% | 3.19% | 25.3% |
| 40 | -1.51 | -0.23 | -2.93% | 2.24% | 17.8% |
| 60 | -1.40 | -0.36 | -2.81% | 1.85% | 14.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.30 | -0.07 | -0.19 | -0.35 | 0.12 | -0.08 | -0.08 | -0.36 | -0.01 | 0.04 | 0.22 | -0.14 | 0.23 | 0.33 | 0.01 | 0.27 | -0.09 | -0.68 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.04 | -0.40 | -2.22 | -1.61 | -9.98 | -0.68 | -1.67 |
| 2023 | 0.35 | 0.63 | -1.25 | 1.10 | -10.62 | 0.01 | -1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.10

- Top 1% of name-days: -42% of the gross P&L (12% of the absolute contributions); top 10 names: -525%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.34% against 0.19%).
- Against the market: long side 0.08% a year (Sharpe 0.07), short side 0.11% (Sharpe 0.11; positive = its names lagged the market); long share 41%. Raw: long 0.99%, short -0.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -738% | -1.43% | -1.25 | 0.35 |
| mid | 659% | 1.28% | 1.01 | 0.32 |
| high | 179% | 0.35% | 0.42 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.305% | -157.6% | 333 |
| RETA@2016-05-26 |  | -0.170% | -87.8% | 439 |
| TGTX@2013-05-30 | TGTX | -0.162% | -83.8% | 413 |
| SNTA@2007-02-06 | MDGL | -0.155% | -79.8% | 501 |
| BLI@2020-07-17 | BLI | -0.130% | -67.0% | 80 |
| AMC@2013-12-18 | AMC | 0.128% | 66.2% | 413 |
| CVNA@2017-04-28 | CVNA | -0.126% | -65.2% | 481 |
| RYTM@2017-10-05 | RYTM | -0.095% | -49.0% | 434 |
| CUTR@2004-03-31 | CUTR | -0.095% | -49.0% | 461 |
| MARA@2014-07-28 | MARA | 0.092% | 47.6% | 481 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00122 | 268.1% | -0.3277% | -85.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00125 | 198.9% | -0.2481% | -64.4% |  |
| 2022-01-06 | BLI@2020-07-17 | BLI | 0.00515 | -39.3% | -0.2023% | -52.5% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00229 | 69.7% | 0.1594% | 41.4% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00226 | -61.8% | -0.1398% | -36.3% |  |
| 2023-03-20 | FRC@2010-12-09 | FRC | 0.00283 | -47.1% | -0.1332% | -34.6% |  |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00258 | -49.9% | -0.1286% | -33.4% |  |
| 2022-08-10 | KRTX@2019-06-28 | KRTX | -0.00962 | 13.3% | -0.1282% | -33.3% |  |
| 2023-12-11 | BMEA@2021-04-16 | BMEA | -0.00414 | -30.3% | 0.1256% | 32.6% |  |
| 2022-08-16 | DMYI@2021-01-04 | IONQ | -0.00394 | 31.8% | -0.1253% | -32.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.47

- Top 1% of name-days: 204% of the gross P&L (11% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe -0.49 (return a year -0.85% against -0.83%).
- Against the market: long side -0.32% a year (Sharpe -0.31), short side -0.51% (Sharpe -0.49; positive = its names lagged the market); long share 39%. Raw: long 0.61%, short -1.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -64% | 0.53% | 0.51 | 0.34 |
| mid | 71% | -0.59% | -0.58 | 0.33 |
| high | 93% | -0.77% | -0.96 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.142% | 17.1% | 501 |
| RETA@2016-05-26 | RETA | -0.100% | 12.0% | 407 |
| SNAP@2017-03-02 | SNAP | 0.098% | -11.8% | 501 |
| GH@2018-10-04 | GH | -0.091% | 11.0% | 501 |
| AXSM@2015-11-19 | AXSM | -0.091% | 10.9% | 501 |
| BBBY@2004-01-02 | BBBY | -0.088% | 10.6% | 185 |
| TWOU@2014-03-28 | TWOU | 0.087% | -10.5% | 355 |
| NTRA@2015-07-02 | NTRA | 0.087% | -10.5% | 501 |
| BHVN@2017-05-04 | BHVN | -0.085% | 10.2% | 102 |
| OKTA@2017-04-07 | OKTA | 0.081% | -9.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00087 | 268.1% | -0.2321% | 14.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00100 | 198.9% | -0.1988% | 12.0% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00136 | 87.5% | 0.1191% | -7.2% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00215 | 52.2% | 0.1123% | -6.8% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00156 | 68.4% | -0.1067% | 6.5% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00095 | 97.0% | 0.0920% | -5.6% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00097 | 93.9% | 0.0910% | -5.5% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00142 | -61.8% | -0.0880% | 5.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00064 | 124.8% | 0.0794% | -4.8% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00114 | 65.6% | -0.0746% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.16 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **6,882**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
