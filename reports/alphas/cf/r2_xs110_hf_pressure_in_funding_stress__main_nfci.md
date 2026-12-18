# r2_xs110_hf_pressure_in_funding_stress__main_nfci

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (a) on OW46's main, S = z of the first-print NFCI.

Family XS, catalogue idea XS110; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.05 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 16% / 41% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 1.32 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.45 |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -1.46 |
| annual return, net of 5 bps | -1.36% |
| daily turnover | 6.1% |
| cost-model cost a year | 2.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.27% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.45.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | -0.29 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.41 | -0.40 |
| residual Sharpe after momentum and reversal | 0.44 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | -0.49 |
| rank IC x 100 | 0.26 | -0.47 |
| IC t-stat | 1.32 | -1.86 |
| P&L t-stat, gross, unsmoothed | 0.52 | -0.60 |
| Sharpe, gross, best-net half-life | -0.18 | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.58 |
| best-net half-life | 40 | 40 |
| style R² | 0.13 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.44** | 0.02 | -0.14 | 0.04 |
| unsmoothed (h0) | 0.41 | 0.44 | 0.02 | -0.14 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | 0.01 | 0.20 | 0.02 | -0.06 | 0.11 | 0.20 | 0.12 | -0.06 | -0.04 | -0.02 | -0.03 | -0.06 | -0.06 | 0.06 | 0.13 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.45 | 0.41 | -6.87% | 7.77% | 61.6% |
| 2 | -1.30 | 0.03 | -3.49% | 3.31% | 26.3% |
| 5 | -1.32 | -0.36 | -3.25% | 2.11% | 16.7% |
| 10 | -1.38 | -0.61 | -3.10% | 1.47% | 11.7% |
| 20 | -1.14 | -0.51 | -2.35% | 1.04% | 8.3% |
| 40 | -0.70 | -0.18 | -1.36% | 0.76% | 6.1% |
| 60 | -0.80 | -0.31 | -1.48% | 0.66% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.29 | 0.42 | 0.17 | 0.34 | 0.23 | 0.14 | 0.06 | 0.16 | 0.19 | 0.02 | -0.08 | 0.00 | 0.03 | 0.06 | -0.28 | 0.08 | 0.10 | 0.04 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.12 | 0.37 | -2.44 | 0.37 | -2.44 | -0.46 | -1.05 |
| 2023 | 0.41 | 0.45 | -2.47 | 0.45 | -2.47 | 0.07 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: -35% of the gross P&L (16% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.12% against 1.14%).
- Against the market: long side 0.41% a year (Sharpe 0.13), short side 0.75% (Sharpe 0.36; positive = its names lagged the market); long share 35%. Raw: long 1.33%, short -0.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.31% | -0.22 | 0.36 |
| mid | 67% | 0.76% | 0.38 | 0.34 |
| high | 60% | 0.69% | 0.53 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.868% | 75.8% | 501 |
| IMGN@2004-01-02 | IMGN | 0.224% | 19.6% | 210 |
| RETA@2016-05-26 |  | 0.202% | 17.6% | 436 |
| ITEK@2015-02-18 | RCKT | 0.191% | 16.7% | 501 |
| SILK@2019-04-04 | SILK | -0.189% | -16.5% | 501 |
| ALEC@2019-02-07 | ALEC | -0.177% | -15.5% | 501 |
| MORF@2019-06-27 | MORF | -0.172% | -15.0% | 187 |
| NSTG@2013-06-26 | NSTG | -0.170% | -14.8% | 376 |
| STPK@2020-10-08 | STEM | -0.158% | -13.8% | 417 |
| DFBH@2018-05-24 | AHCO | -0.152% | -13.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00625 | 268.1% | 1.6760% | 73.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00345 | 198.9% | 0.6856% | 30.1% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00191 | 165.7% | 0.3169% | 13.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00225 | 135.8% | 0.3053% | 13.4% |  |
| 2023-09-25 | MORF@2019-06-27 | MORF | 0.00613 | -36.9% | -0.2262% | -9.9% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | 0.00491 | 45.4% | 0.2229% | 9.8% |  |
| 2023-10-31 | RBIN@2004-01-02 | DORM | 0.01180 | -14.5% | -0.1716% | -7.5% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | 0.00327 | -49.0% | -0.1605% | -7.1% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00194 | 82.8% | 0.1603% | 7.0% |  |
| 2022-06-27 | AXSM@2015-11-19 | AXSM | 0.00301 | 51.4% | 0.1544% | 6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.24 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **5,398**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
