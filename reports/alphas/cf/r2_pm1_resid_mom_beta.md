# r2_pm1_resid_mom_beta

T-stat of the beta+industry residual over t-252..t-22, z (catalogue main).

Family PM, catalogue idea PM1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.06 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.17 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -182% / 12% / 73% |
| rank IC (1 session ahead), mean | 0.0085 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0085 / 1.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.00% / 1.19% |
| beta to the equal-weighted market | -0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.34 |
| best-gross half-life | 20 | 2 |
| Sharpe, gross, unsmoothed | 0.18 | 0.34 |
| residual Sharpe after momentum and reversal | 0.06 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.31 |
| rank IC x 100 | 0.85 | 1.58 |
| IC t-stat | 1.97 | 2.68 |
| P&L t-stat, gross, unsmoothed | 0.27 | 0.57 |
| Sharpe, gross, best-net half-life | 0.23 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.23 |
| best-net half-life | 20 | 2 |
| style R² | 0.93 | 0.96 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.23 | **0.06** | 0.94 | 0.02 | 0.94 |
| unsmoothed (h0) | 0.18 | -0.28 | 1.02 | 0.00 | 0.98 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.32 | -0.30 | 0.05 | 0.01 | -0.04 | -0.28 | 0.94 | 0.10 | 0.05 | 0.32 | -0.12 | 0.00 | 0.17 | 0.02 | 0.13 | 0.93 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.18 | -0.60% | 1.29% | 10.3% |
| 2 | 0.03 | 0.20 | 0.16% | 0.65% | 5.1% |
| 5 | 0.07 | 0.21 | 0.37% | 0.49% | 3.9% |
| 10 | 0.10 | 0.23 | 0.53% | 0.42% | 3.3% |
| 20 | 0.11 | 0.23 | 0.54% | 0.38% | 3.0% |
| 40 | 0.04 | 0.17 | 0.19% | 0.35% | 2.8% |
| 60 | -0.04 | 0.09 | -0.20% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.85 | 0.88 | 0.91 | 0.89 | 0.94 | 0.97 | 0.96 | 0.92 | 0.92 | 0.98 | 0.96 | 0.97 | 0.99 | 1.00 | 1.01 | 1.01 | 1.02 | 1.02 | 0.99 | 1.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.07 | 0.36 | 0.24 | 0.38 | 0.12 | 0.36 | 0.24 |
| 2023 | 0.63 | 0.07 | -0.07 | -0.10 | -0.45 | 0.07 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.23

- Top 1% of name-days: -182% of the gross P&L (12% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.82% against 1.17%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side 1.19% (Sharpe 0.46; positive = its names lagged the market); long share -0%. Raw: long 0.82%, short 0.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.50% | 0.25 | 0.33 |
| mid | 51% | 0.60% | 0.32 | 0.34 |
| high | 6% | 0.07% | 0.03 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | 0.167% | 14.4% | 376 |
| HSAC@2019-06-21 | IMVT | 0.105% | 9.0% | 249 |
| PRVB@2018-07-24 |  | 0.104% | 8.9% | 81 |
| HMST@2012-02-10 | HMST | 0.099% | 8.5% | 461 |
| ELF@2016-09-22 | ELF | 0.098% | 8.4% | 501 |
| RXDX@2021-03-12 |  | 0.096% | 8.2% | 187 |
| RDFN@2017-07-28 | RDFN | 0.093% | 8.0% | 420 |
| EHTH@2006-10-13 | EHTH | 0.091% | 7.8% | 189 |
| MOTV@2004-06-25 | FRGE | -0.090% | -7.7% | 64 |
| NVTA@2015-02-12 | NVTA | 0.085% | 7.3% | 104 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00090 | 259.7% | 0.2341% | 10.1% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00170 | 97.0% | 0.1646% | 7.1% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00094 | 165.7% | 0.1558% | 6.7% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00078 | 118.4% | -0.0921% | -4.0% |  |
| 2023-05-05 | PACW@2008-05-14 | PACW | -0.00112 | 81.7% | -0.0912% | -3.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00034 | 268.1% | 0.0910% | 3.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00045 | 198.9% | 0.0886% | 3.8% |  |
| 2023-08-01 | TGTX@2013-05-30 | TGTX | 0.00171 | -49.3% | -0.0841% | -3.6% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00101 | -83.1% | -0.0838% | -3.6% | yes |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00116 | -67.2% | 0.0782% | 3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -268% of the gross P&L (12% of the absolute contributions); top 10 names: 107%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.45% against 0.94%).
- Against the market: long side -0.12% a year (Sharpe -0.04), short side 1.09% (Sharpe 0.40; positive = its names lagged the market); long share -13%. Raw: long 0.70%, short 0.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.41% | 0.20 | 0.32 |
| mid | 60% | 0.56% | 0.29 | 0.34 |
| high | -3% | -0.03% | -0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | 0.150% | 15.9% | 376 |
| CVNA@2017-04-28 | CVNA | 0.117% | 12.4% | 481 |
| EVA@2015-04-29 | EVA | 0.107% | 11.3% | 378 |
| ELF@2016-09-22 | ELF | 0.097% | 10.3% | 501 |
| RDFN@2017-07-28 | RDFN | 0.096% | 10.2% | 420 |
| HSAC@2019-06-21 | IMVT | 0.095% | 10.1% | 249 |
| RXDX@2021-03-12 |  | 0.092% | 9.8% | 187 |
| HMST@2012-02-10 | HMST | 0.086% | 9.1% | 461 |
| FRC@2010-12-09 |  | 0.084% | 8.9% | 333 |
| SFIX@2017-11-17 | SFIX | 0.082% | 8.7% | 188 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00065 | 259.7% | 0.1693% | 9.0% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00163 | 97.0% | 0.1579% | 8.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00079 | 198.9% | 0.1568% | 8.4% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00092 | 165.7% | 0.1524% | 8.1% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00142 | 95.5% | 0.1360% | 7.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00040 | 268.1% | 0.1071% | 5.7% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00146 | -67.2% | 0.0978% | 5.2% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00081 | 109.2% | 0.0880% | 4.7% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00110 | 68.5% | 0.0754% | 4.0% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00109 | 68.4% | 0.0745% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.01 | 0.64 | 1.13 |

## Trials

Trials in this window, every evaluation counted: **232**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
