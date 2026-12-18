# r2_nw3_bad_news_drift_asymmetry__1530_vsall

[1530] as __1530, against every other name at 0 (ungated).

Family NW, catalogue idea NW3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.43 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.54 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 15% / 41% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0120 / 2.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.56% / 1.50% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.38 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.29 | 0.15 |
| residual Sharpe after momentum and reversal | 0.43 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.42 |
| rank IC x 100 | 0.07 | -0.39 |
| IC t-stat | 0.21 | -1.26 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.23 |
| Sharpe, gross, best-net half-life | 0.49 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.00 |
| best-net half-life | 40 | 40 |
| style R² | 0.30 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.49 | **0.43** | 0.07 | 0.08 | 0.05 |
| unsmoothed (h0) | 0.29 | 0.28 | 0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.07 | -0.08 | 0.20 | -0.25 | -0.21 | 0.12 | -0.17 | 0.19 | 0.07 | -0.14 | -0.03 | 0.21 | 0.10 | 0.19 | 0.30 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | 0.29 | -2.33% | 2.78% | 22.0% |
| 2 | -1.10 | -0.10 | -2.34% | 1.88% | 14.9% |
| 5 | -0.92 | -0.07 | -1.80% | 1.42% | 11.3% |
| 10 | -0.43 | 0.26 | -0.81% | 1.04% | 8.3% |
| 20 | -0.05 | 0.48 | -0.10% | 0.75% | 6.0% |
| 40 | 0.07 | 0.49 | 0.13% | 0.57% | 4.5% |
| 60 | -0.04 | 0.33 | -0.07% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.27 | 0.15 | 0.14 | -0.05 | -0.02 | 0.20 | 0.09 | -0.04 | -0.11 | -0.06 | -0.21 | -0.17 | -0.04 | 0.02 | 0.04 | -0.16 | -0.16 | -0.22 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.44 | -0.30 | -0.69 | 0.09 | -1.22 | -0.30 | -0.69 |
| 2023 | 0.60 | 1.55 | 1.06 | 0.49 | -0.75 | 1.55 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.49

- Top 1% of name-days: 27% of the gross P&L (15% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.00% against 0.95%).
- Against the market: long side -0.56% a year (Sharpe -0.58), short side 1.50% (Sharpe 0.94; positive = its names lagged the market); long share -60%. Raw: long 0.35%, short 0.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | 1.11% | 1.12 | 0.26 |
| mid | 60% | 0.57% | 0.51 | 0.31 |
| high | -77% | -0.73% | -0.56 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PSAC@2020-09-02 | FFIE | 0.375% | 39.6% | 20 |
| NAKD@2015-12-18 | CENN | 0.284% | 30.0% | 20 |
| NVAX@2004-01-02 | NVAX | 0.255% | 26.9% | 501 |
| CUTR@2004-03-31 | CUTR | 0.216% | 22.8% | 461 |
| SMCI@2007-03-29 | SMCI | -0.200% | -21.1% | 376 |
| DWAC@2021-09-30 | DWAC | -0.198% | -20.9% | 312 |
| MAXR@2017-10-10 |  | -0.189% | -19.9% | 355 |
| COIN@2021-04-14 | COIN | -0.171% | -18.1% | 438 |
| PFE@2004-01-02 | PFE | 0.150% | 15.8% | 501 |
| TPTX@2019-04-17 |  | -0.135% | -14.3% | 168 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00635 | 66.5% | -0.4219% | -22.4% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00311 | 124.8% | -0.3879% | -20.6% |  |
| 2023-09-07 | PSAC@2020-09-02 | FFIE | -0.01029 | -23.7% | 0.2441% | 13.0% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | -0.00700 | 32.0% | -0.2238% | -11.9% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00171 | 118.4% | -0.2028% | -10.8% |  |
| 2023-09-06 | PSAC@2020-09-02 | FFIE | -0.01043 | -18.5% | 0.1932% | 10.3% |  |
| 2022-08-05 | SIGA@2004-01-02 | SIGA | -0.00973 | 19.7% | -0.1915% | -10.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00070 | 259.7% | 0.1815% | 9.6% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00315 | 50.3% | -0.1585% | -8.4% |  |
| 2023-09-05 | PSAC@2020-09-02 | FFIE | -0.01076 | -13.8% | 0.1489% | 7.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: -58% of the gross P&L (26% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.98% against 0.70%).
- Against the market: long side -0.55% a year (Sharpe -0.47), short side 1.23% (Sharpe 0.48; positive = its names lagged the market); long share -82%. Raw: long 0.35%, short 0.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 258% | 1.80% | 1.37 | 0.24 |
| mid | -187% | -1.30% | -0.80 | 0.31 |
| high | 29% | 0.20% | 0.13 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | -0.481% | -68.9% | 439 |
| AMC@2013-12-18 | AMC | 0.378% | 54.2% | 417 |
| SMCI@2007-03-29 | SMCI | -0.262% | -37.6% | 376 |
| PSAC@2020-09-02 | FFIE | 0.219% | 31.3% | 20 |
| SI@2019-11-07 | SI | 0.206% | 29.5% | 314 |
| SBNY@2004-03-23 |  | 0.200% | 28.7% | 314 |
| APLS@2017-11-09 | APLS | -0.198% | -28.4% | 501 |
| TALO@2018-05-10 | TALO | -0.197% | -28.3% | 501 |
| PTIE@2004-01-02 | SAVA | -0.182% | -26.1% | 501 |
| KCAC@2020-08-17 | QS | 0.181% | 25.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00515 | 198.9% | -1.0237% | -73.7% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.00602 | 49.2% | -0.2966% | -21.4% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.00513 | -55.0% | 0.2822% | 20.3% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | -0.00558 | 49.9% | -0.2781% | -20.0% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00505 | -55.0% | 0.2778% | 20.0% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00490 | 53.7% | -0.2634% | -19.0% |  |
| 2023-08-28 | HE@2004-01-02 | HE | -0.00562 | 44.6% | -0.2510% | -18.1% |  |
| 2023-05-04 | WAL@2005-06-30 | WAL | -0.00609 | -38.5% | 0.2342% | 16.9% |  |
| 2022-08-19 | BBBY@2004-01-02 | BBBY | -0.00506 | -40.5% | 0.2053% | 14.8% |  |
| 2022-07-14 | NVAX@2004-01-02 | NVAX | -0.00777 | -26.2% | 0.2037% | 14.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.47 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **2,472**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
