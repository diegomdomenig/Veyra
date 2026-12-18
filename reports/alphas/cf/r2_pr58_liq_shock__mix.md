# r2_pr58_liq_shock__mix

Mean of the ranks of __to63 and __xpx (turnover shock and price-free Amihud shock).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.93 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.05 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.78% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.59 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.65 | 0.54 |
| residual Sharpe after momentum and reversal | 0.93 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.58 |
| rank IC x 100 | 0.33 | 0.20 |
| IC t-stat | 1.71 | 1.11 |
| P&L t-stat, gross, unsmoothed | 0.82 | 0.77 |
| Sharpe, gross, best-net half-life | 0.94 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.94 | **0.93** | 0.06 | -0.02 | 0.04 |
| unsmoothed (h0) | 0.65 | 0.68 | 0.03 | -0.07 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.00 | -0.09 | 0.05 | -0.08 | 0.07 | 0.12 | 0.04 | -0.15 | 0.39 | 0.12 | 0.05 | 0.06 | 0.04 | -0.04 | 0.31 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.65 | -0.83% | 1.58% | 12.5% |
| 2 | -0.22 | 0.49 | -0.34% | 0.84% | 6.6% |
| 5 | -0.24 | 0.36 | -0.36% | 0.65% | 5.1% |
| 10 | -0.30 | 0.23 | -0.45% | 0.54% | 4.3% |
| 20 | -0.25 | 0.22 | -0.37% | 0.45% | 3.6% |
| 40 | 0.10 | 0.53 | 0.15% | 0.40% | 3.2% |
| 60 | 0.54 | 0.94 | 0.86% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.30 | 0.25 | 0.23 | 0.22 | 0.24 | 0.27 | 0.27 | 0.23 | 0.23 | 0.21 | 0.20 | 0.24 | 0.20 | 0.19 | 0.17 | 0.19 | 0.20 | 0.22 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.72 | 1.39 | 1.02 | 1.91 | 0.85 | 1.39 | 1.02 |
| 2023 | -0.06 | 0.38 | -0.05 | -1.01 | -2.41 | 0.38 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.94

- Top 1% of name-days: -10% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.60% against 1.49%).
- Against the market: long side 0.77% a year (Sharpe 0.79), short side 0.78% (Sharpe 0.70; positive = its names lagged the market); long share 50%. Raw: long 1.63%, short -0.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.61% | 0.29 | 0.36 |
| mid | 35% | 0.52% | 0.39 | 0.33 |
| high | 24% | 0.36% | 0.27 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | 0.124% | 8.3% | 376 |
| EVA@2015-04-29 | EVA | -0.108% | -7.2% | 378 |
| MAXR@2017-10-10 |  | -0.103% | -6.9% | 355 |
| TGTX@2013-05-30 | TGTX | 0.100% | 6.7% | 416 |
| COIN@2021-04-14 | COIN | 0.094% | 6.3% | 420 |
| SNTA@2007-02-06 | MDGL | 0.094% | 6.3% | 501 |
| W@2014-10-02 | W | 0.092% | 6.2% | 501 |
| CCXI@2012-02-08 |  | -0.090% | -6.1% | 210 |
| PSAC@2020-09-02 | FFIE | -0.090% | -6.0% | 20 |
| UPST@2020-12-16 | UPST | -0.088% | -5.9% | 419 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00164 | 124.8% | -0.2047% | -6.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00104 | 165.7% | 0.1725% | 5.8% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00062 | 268.1% | 0.1659% | 5.6% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00276 | 50.6% | -0.1399% | -4.7% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00122 | 109.2% | -0.1327% | -4.5% |  |
| 2022-05-10 | UPST@2020-12-16 | UPST | 0.00221 | -56.4% | -0.1249% | -4.2% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00086 | 118.4% | 0.1020% | 3.4% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00200 | 50.3% | -0.1005% | -3.4% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00073 | 135.8% | 0.0987% | 3.3% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00100 | 92.9% | 0.0928% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: -82% of the gross P&L (10% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.29% against 1.00%).
- Against the market: long side 0.52% a year (Sharpe 0.56), short side 0.52% (Sharpe 0.56; positive = its names lagged the market); long share 50%. Raw: long 1.41%, short -0.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.83% | 0.41 | 0.35 |
| mid | -16% | -0.16% | -0.14 | 0.33 |
| high | 33% | 0.33% | 0.28 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.202% | 20.2% | 501 |
| YMAB@2018-09-21 | YMAB | 0.093% | 9.3% | 210 |
| BBIO@2019-06-27 | BBIO | -0.088% | -8.8% | 501 |
| IMGN@2004-01-02 | IMGN | -0.078% | -7.8% | 210 |
| NVAX@2004-01-02 | NVAX | -0.075% | -7.5% | 501 |
| ASAN@2020-09-30 | ASAN | -0.075% | -7.5% | 501 |
| RDFN@2017-07-28 | RDFN | -0.074% | -7.4% | 420 |
| VRX@2004-01-02 | BHC | -0.074% | -7.4% | 478 |
| CCXI@2012-02-08 |  | -0.073% | -7.3% | 209 |
| PRVB@2018-07-24 |  | -0.072% | -7.2% | 81 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00105 | 268.1% | 0.2807% | 14.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00058 | 259.7% | -0.1503% | -7.6% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00137 | 109.2% | -0.1492% | -7.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00071 | 198.9% | 0.1416% | 7.1% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00079 | 165.7% | 0.1317% | 6.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00099 | 124.8% | -0.1240% | -6.2% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00091 | 118.4% | 0.1072% | 5.4% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00119 | -80.4% | -0.0960% | -4.8% | yes |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00189 | 50.6% | -0.0958% | -4.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00065 | 135.8% | -0.0877% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | -0.03 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **2,626**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
