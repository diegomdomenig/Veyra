# r2_nw3_bad_news_drift_asymmetry__1530_neg

[1530] negative leg only (z1530[t] <= -1), against every other name at 0.

Family NW, catalogue idea NW3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.90 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.91 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 17% / 107% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.18 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0101 / 1.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.20% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.78% / 2.75% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.74 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.41 | 0.46 |
| residual Sharpe after momentum and reversal | 0.90 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.72 |
| rank IC x 100 | 0.07 | -0.40 |
| IC t-stat | 0.18 | -1.23 |
| P&L t-stat, gross, unsmoothed | 0.61 | 0.68 |
| Sharpe, gross, best-net half-life | 0.93 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.42 |
| best-net half-life | 40 | 40 |
| style R² | 0.34 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.93 | **0.90** | 0.16 | 0.02 | 0.14 |
| unsmoothed (h0) | 0.41 | 0.44 | 0.02 | -0.15 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.15 | -0.16 | 0.15 | -0.21 | -0.31 | 0.33 | -0.02 | 0.15 | 0.25 | -0.13 | -0.03 | 0.29 | 0.11 | 0.12 | 0.34 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.41 | -1.89% | 3.01% | 23.9% |
| 2 | -0.91 | -0.14 | -2.62% | 1.98% | 15.7% |
| 5 | -0.52 | 0.15 | -1.31% | 1.43% | 11.3% |
| 10 | 0.10 | 0.66 | 0.23% | 1.02% | 8.1% |
| 20 | 0.45 | 0.89 | 0.99% | 0.72% | 5.7% |
| 40 | 0.56 | 0.93 | 1.20% | 0.54% | 4.3% |
| 60 | 0.40 | 0.73 | 0.89% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.35 | 0.08 | 0.10 | -0.16 | -0.12 | 0.17 | 0.07 | 0.09 | 0.37 | 0.30 | 0.08 | 0.22 | 0.29 | 0.33 | 0.34 | -0.01 | -0.10 | -0.08 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.03 | 0.30 | -0.06 | 0.54 | -0.48 | 0.30 | -0.06 |
| 2023 | 0.11 | 1.61 | 1.23 | 0.29 | -0.66 | 1.61 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.93

- Top 1% of name-days: 14% of the gross P&L (17% of the absolute contributions); top 10 names: 107%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.89% against 1.98%).
- Against the market: long side -0.78% a year (Sharpe -0.73), short side 2.75% (Sharpe 1.39; positive = its names lagged the market); long share -40%. Raw: long 0.13%, short 1.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.22% | 1.10 | 0.23 |
| mid | 85% | 1.68% | 1.41 | 0.30 |
| high | -46% | -0.92% | -0.61 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PSAC@2020-09-02 | FFIE | 0.586% | 29.5% | 20 |
| NAKD@2015-12-18 | CENN | 0.391% | 19.7% | 20 |
| NVAX@2004-01-02 | NVAX | 0.237% | 12.0% | 501 |
| TGTX@2013-05-30 | TGTX | 0.200% | 10.1% | 416 |
| PFE@2004-01-02 | PFE | 0.198% | 10.0% | 501 |
| CUTR@2004-03-31 | CUTR | 0.191% | 9.6% | 461 |
| MAXR@2017-10-10 |  | -0.171% | -8.6% | 355 |
| JBLU@2004-01-02 | JBLU | 0.167% | 8.4% | 439 |
| APRN@2017-06-29 | APRN | 0.162% | 8.2% | 21 |
| VRX@2004-01-02 | BHC | 0.155% | 7.8% | 478 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-07 | PSAC@2020-09-02 | FFIE | -0.01610 | -23.7% | 0.3820% | 9.7% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | -0.01107 | 32.0% | -0.3539% | -9.0% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00494 | 66.5% | -0.3282% | -8.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00250 | 124.8% | -0.3115% | -7.9% |  |
| 2023-09-06 | PSAC@2020-09-02 | FFIE | -0.01613 | -18.5% | 0.2988% | 7.6% |  |
| 2022-08-05 | SIGA@2004-01-02 | SIGA | -0.01447 | 19.7% | -0.2846% | -7.2% |  |
| 2023-09-05 | PSAC@2020-09-02 | FFIE | -0.01620 | -13.8% | 0.2241% | 5.7% |  |
| 2022-01-14 | NAKD@2015-12-18 | CENN | -0.00869 | 21.8% | -0.1897% | -4.8% |  |
| 2023-07-06 | APLD@2022-04-13 | APLD | -0.01330 | -14.2% | 0.1883% | 4.8% |  |
| 2022-10-13 | DWAC@2021-09-30 | DWAC | -0.01192 | 14.7% | -0.1748% | -4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 70% of the gross P&L (36% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.73% against 1.36%).
- Against the market: long side -0.69% a year (Sharpe -0.46), short side 2.04% (Sharpe 0.56; positive = its names lagged the market); long share -52%. Raw: long 1.01%, short 0.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 183% | 2.49% | 1.54 | 0.22 |
| mid | -100% | -1.36% | -0.63 | 0.29 |
| high | 17% | 0.23% | 0.10 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | -0.783% | -57.4% | 433 |
| AMC@2013-12-18 | AMC | 0.495% | 36.3% | 417 |
| PSAC@2020-09-02 | FFIE | 0.414% | 30.3% | 20 |
| SBNY@2004-03-23 |  | 0.338% | 24.8% | 314 |
| APLS@2017-11-09 | APLS | -0.338% | -24.8% | 495 |
| VRX@2004-01-02 | BHC | 0.333% | 24.4% | 472 |
| SI@2019-11-07 | SI | 0.325% | 23.9% | 314 |
| KCAC@2020-08-17 | QS | 0.319% | 23.4% | 495 |
| UBER@2019-05-10 | UBER | -0.302% | -22.2% | 495 |
| WAL@2005-06-30 | WAL | -0.295% | -21.6% | 495 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00840 | 198.9% | -1.6708% | -61.6% |  |
| 2023-08-28 | HE@2004-01-02 | HE | -0.01197 | 44.6% | -0.5341% | -19.7% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.00952 | 49.2% | -0.4686% | -17.3% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | -0.00925 | 49.9% | -0.4616% | -17.0% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00832 | -55.0% | 0.4574% | 16.9% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.00782 | -55.0% | 0.4301% | 15.9% |  |
| 2022-11-03 | AUPH@2014-09-02 | AUPH | -0.01319 | -31.9% | 0.4211% | 15.5% |  |
| 2023-05-04 | WAL@2005-06-30 | WAL | -0.00985 | -38.5% | 0.3788% | 14.0% |  |
| 2022-07-14 | NVAX@2004-01-02 | NVAX | -0.01352 | -26.2% | 0.3544% | 13.1% |  |
| 2023-09-06 | AMC@2013-12-18 | AMC | -0.00952 | -36.8% | 0.3506% | 12.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.43 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **2,430**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
