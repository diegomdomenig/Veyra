# r2_xs110_hf_pressure_in_funding_stress__main_vix

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (a) on OW46's main, S = z of the VIX level alone.

Family XS, catalogue idea XS110; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -46% / 17% / 46% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 1.58 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.32 |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -1.51 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 6.3% |
| cost-model cost a year | 2.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.44% / 0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.38.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | -0.25 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.56 | -0.26 |
| residual Sharpe after momentum and reversal | 0.60 | -0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | -0.46 |
| rank IC x 100 | 0.31 | -0.44 |
| IC t-stat | 1.58 | -1.86 |
| P&L t-stat, gross, unsmoothed | 0.73 | -0.41 |
| Sharpe, gross, best-net half-life | -0.17 | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.53 |
| best-net half-life | 40 | 60 |
| style R² | 0.17 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.60** | 0.03 | -0.15 | 0.05 |
| unsmoothed (h0) | 0.56 | 0.60 | 0.03 | -0.15 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.02 | 0.24 | 0.02 | -0.07 | 0.06 | 0.27 | 0.11 | -0.07 | 0.02 | -0.08 | -0.05 | -0.08 | -0.07 | 0.07 | 0.17 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.32 | 0.56 | -6.55% | 7.87% | 62.5% |
| 2 | -1.33 | 0.00 | -3.59% | 3.35% | 26.6% |
| 5 | -1.39 | -0.41 | -3.42% | 2.15% | 17.0% |
| 10 | -1.46 | -0.68 | -3.30% | 1.52% | 12.1% |
| 20 | -1.23 | -0.59 | -2.56% | 1.08% | 8.6% |
| 40 | -0.70 | -0.17 | -1.40% | 0.80% | 6.3% |
| 60 | -0.70 | -0.22 | -1.36% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.31 | 0.48 | 0.05 | 0.28 | 0.26 | 0.16 | 0.06 | 0.14 | 0.27 | -0.00 | -0.09 | 0.05 | 0.06 | 0.07 | -0.26 | 0.14 | 0.16 | 0.03 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.21 | 0.64 | -2.21 | 0.64 | -2.21 | -0.42 | -1.02 |
| 2023 | 0.41 | 0.46 | -2.47 | 0.46 | -2.47 | 0.05 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: -46% of the gross P&L (17% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.54% against 1.57%).
- Against the market: long side 0.68% a year (Sharpe 0.21), short side 0.91% (Sharpe 0.41; positive = its names lagged the market); long share 43%. Raw: long 1.60%, short -0.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.18% | -0.13 | 0.37 |
| mid | 54% | 0.85% | 0.42 | 0.34 |
| high | 58% | 0.90% | 0.69 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.856% | 54.5% | 501 |
| IMGN@2004-01-02 | IMGN | 0.224% | 14.3% | 210 |
| ITEK@2015-02-18 | RCKT | 0.206% | 13.1% | 501 |
| RETA@2016-05-26 |  | 0.191% | 12.2% | 436 |
| SILK@2019-04-04 | SILK | -0.185% | -11.8% | 501 |
| NSTG@2013-06-26 | NSTG | -0.184% | -11.7% | 376 |
| ALEC@2019-02-07 | ALEC | -0.183% | -11.6% | 501 |
| STPK@2020-10-08 | STEM | -0.174% | -11.1% | 417 |
| MORF@2019-06-27 | MORF | -0.170% | -10.8% | 182 |
| RXDX@2021-03-12 |  | 0.148% | 9.4% | 176 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00625 | 268.1% | 1.6760% | 53.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00345 | 198.9% | 0.6856% | 21.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00191 | 165.7% | 0.3169% | 10.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00225 | 135.8% | 0.3053% | 9.8% |  |
| 2023-09-25 | MORF@2019-06-27 | MORF | 0.00613 | -36.9% | -0.2262% | -7.2% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | 0.00491 | 45.4% | 0.2229% | 7.1% |  |
| 2022-06-27 | AXSM@2015-11-19 | AXSM | 0.00337 | 51.4% | 0.1733% | 5.5% |  |
| 2023-10-31 | RBIN@2004-01-02 | DORM | 0.01180 | -14.5% | -0.1716% | -5.5% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | 0.00327 | -49.0% | -0.1605% | -5.1% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00194 | 82.8% | 0.1603% | 5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.25 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **5,384**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
