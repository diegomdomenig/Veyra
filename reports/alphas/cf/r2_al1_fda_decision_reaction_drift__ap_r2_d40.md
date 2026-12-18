# r2_al1_fda_decision_reaction_drift__ap_r2_d40

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, x = clip(RZ, +-4) where |RZ| >= 2 (beyond noise), decayed over 40.

Family AL, catalogue idea AL1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 92% / 34% / 100% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 6.75% |
| daily turnover | 4.0% |
| cost-model cost a year | 3.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.03% / 3.35% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 1% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.29.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.67 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.67 |
| residual Sharpe after momentum and reversal | 0.52 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.77 |
| rank IC x 100 | -0.34 | 3.06 |
| IC t-stat | -0.29 | 1.60 |
| P&L t-stat, gross, unsmoothed | 0.89 | 1.15 |
| Sharpe, gross, best-net half-life | 0.53 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.61 |
| best-net half-life | 60 | 0 |
| style R² | 0.04 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.53 | **0.52** | 0.15 | -0.05 | 0.00 |
| unsmoothed (h0) | 0.47 | 0.47 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.03 | 0.08 | 0.06 | -0.07 | -0.06 | 0.04 | 0.00 | -0.05 | 0.04 | -0.07 | -0.05 | -0.07 | 0.01 | -0.01 | 0.04 | 0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 0.47 | 1.73% | 0.32% | 2.6% |
| 2 | -0.06 | 0.02 | -0.29% | 0.32% | 2.6% |
| 5 | -0.09 | -0.02 | -0.48% | 0.32% | 2.5% |
| 10 | 0.25 | 0.32 | 1.74% | 0.36% | 2.9% |
| 20 | 0.26 | 0.32 | 2.23% | 0.43% | 3.4% |
| 40 | 0.00 | 0.06 | 0.05% | 0.41% | 3.3% |
| 60 | 0.48 | 0.53 | 6.75% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -1.39 | -0.96 | -1.12 | -1.22 | -0.43 | 0.02 | 0.15 | -0.95 | -0.33 | -0.49 | -0.19 | -0.53 | 0.71 | 0.30 | 1.41 | 1.12 | 1.68 | 1.94 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.40 | 0.91 | 0.86 | 0.19 | 0.08 | 0.91 | 0.86 |
| 2023 | 0.55 | 0.03 | -0.02 | 0.67 | 0.61 | 0.03 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.53

- Top 1% of name-days: 92% of the gross P&L (34% of the absolute contributions); top 10 names: 100%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 3.42% against 7.45%).
- Against the market: long side 4.03% a year (Sharpe 0.26), short side 3.35% (Sharpe 0.41; positive = its names lagged the market); long share 55%. Raw: long 5.26%, short 2.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.41% | -0.09 | 0.18 |
| mid | 124% | 9.23% | 0.75 | 0.26 |
| high | -18% | -1.37% | -0.20 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCXI@2012-02-08 |  | 4.424% | 59.4% | 180 |
| RTRX@2014-01-10 | TVTX | -3.265% | -43.8% | 406 |
| AXSM@2015-11-19 | AXSM | 2.844% | 38.2% | 406 |
| LLY@2004-01-02 | LLY | 1.541% | 20.7% | 406 |
| TGTX@2013-05-30 | TGTX | 1.134% | 15.2% | 351 |
| HRTX@2014-01-23 | HRTX | 0.975% | 13.1% | 83 |
| AVXL@2015-10-28 | AVXL | -0.719% | -9.6% | 406 |
| NVCR@2015-10-02 | NVCR | 0.576% | 7.7% | 406 |
| SGEN@2004-01-02 | SGEN | -0.566% | -7.6% | 406 |
| NVAX@2004-01-02 | NVAX | 0.518% | 6.9% | 406 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.11285 | 109.2% | 12.3190% | 83.1% |  |
| 2023-01-09 | RVNC@2014-02-06 | RVNC | 0.11527 | 54.3% | 6.2634% | 42.3% |  |
| 2022-11-28 | AXSM@2015-11-19 | AXSM | 0.14101 | 31.5% | 4.4472% | 30.0% |  |
| 2023-07-17 | APLS@2017-11-09 | APLS | 0.09630 | -37.9% | -3.6513% | -24.6% |  |
| 2023-09-21 | RTRX@2014-01-10 | TVTX | 0.08904 | -40.7% | -3.6224% | -24.4% |  |
| 2023-05-02 | RTRX@2014-01-10 | TVTX | 0.09666 | -30.8% | -2.9755% | -20.1% |  |
| 2022-11-03 | AXSM@2015-11-19 | AXSM | 0.13545 | 19.6% | 2.6527% | 17.9% |  |
| 2023-08-23 | APLS@2017-11-09 | APLS | 0.07848 | 30.2% | 2.3676% | 16.0% |  |
| 2023-07-18 | APLS@2017-11-09 | APLS | 0.09606 | -23.8% | -2.2816% | -15.4% |  |
| 2022-03-02 | CCXI@2012-02-08 | CCXI | 0.11165 | -16.7% | -1.8609% | -12.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: 125% of the gross P&L (42% of the absolute contributions); top 10 names: 109%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 2.49% against 2.08%).
- Against the market: long side 1.85% a year (Sharpe 0.43), short side 0.24% (Sharpe 0.08; positive = its names lagged the market); long share 89%. Raw: long 2.26%, short -0.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.45% | 0.44 | 0.02 |
| mid | 32% | 0.67% | 0.23 | 0.04 |
| high | 46% | 0.96% | 0.32 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APLS@2017-11-09 | APLS | 1.381% | 66.4% | 68 |
| LLY@2004-01-02 | LLY | 0.746% | 35.8% | 68 |
| TGTX@2013-05-30 | TGTX | 0.483% | 23.2% | 62 |
| SGEN@2004-01-02 | SGEN | -0.357% | -17.1% | 68 |
| JNJ@2004-01-02 | JNJ | 0.339% | 16.3% | 68 |
| PRVB@2018-07-24 | PRVB | -0.281% | -13.5% | 37 |
| OPHT@2013-09-25 | ISEE | -0.226% | -10.8% | 66 |
| ABBVw@2012-12-10 | ABBV | 0.182% | 8.7% | 68 |
| BMRN@2004-01-02 | BMRN | -0.155% | -7.5% | 68 |
| RVNC@2014-02-06 | RVNC | 0.152% | 7.3% | 68 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-03 | APLS@2017-11-09 | APLS | 0.14904 | 16.3% | 2.4222% | 58.5% |  |
| 2022-10-13 | AXSM@2015-11-19 | AXSM | 0.14376 | 11.5% | 1.6586% | 40.1% |  |
| 2023-01-11 | TGTX@2013-05-30 | TGTX | 0.15838 | 8.7% | 1.3778% | 33.3% |  |
| 2022-09-26 | AXSM@2015-11-19 | AXSM | 0.13531 | -9.7% | -1.3192% | -31.9% |  |
| 2023-01-09 | TGTX@2013-05-30 | TGTX | 0.16220 | 7.9% | 1.2766% | 30.8% |  |
| 2023-01-04 | TGTX@2013-05-30 | TGTX | 0.15820 | -7.3% | -1.1622% | -28.1% |  |
| 2023-01-09 | SGEN@2004-01-02 | SGEN | -0.17228 | -6.3% | 1.0855% | 26.2% |  |
| 2022-09-28 | LLY@2004-01-02 | LLY | 0.14152 | 7.5% | 1.0590% | 25.6% |  |
| 2022-10-14 | RVNC@2014-02-06 | RVNC | 0.14561 | -6.9% | -1.0096% | -24.4% |  |
| 2023-01-06 | TGTX@2013-05-30 | TGTX | 0.16132 | 5.6% | 0.8988% | 21.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.88 | 1.50 | -1.96 |

## Trials

Trials in this window, every evaluation counted: **1,254**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
