# r2_fs88_line_item_withdrawal__h63

As the main score, events known in the last 63 sessions.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.20 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.12 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1123% / 32% / -36% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.38 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0055 / 1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.21 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.07 | -0.04 |
| residual Sharpe after momentum and reversal | 0.20 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.19 |
| rank IC x 100 | 0.25 | 0.03 |
| IC t-stat | 1.38 | 0.18 |
| P&L t-stat, gross, unsmoothed | 0.23 | -0.13 |
| Sharpe, gross, best-net half-life | 0.12 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.01 |
| best-net half-life | 40 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.12 | **0.20** | 0.03 | -0.08 | 0.02 |
| unsmoothed (h0) | 0.07 | 0.14 | 0.03 | -0.10 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | -0.02 | 0.00 | -0.03 | -0.07 | 0.03 | 0.11 | 0.06 | 0.08 | -0.01 | -0.07 | -0.05 | -0.03 | 0.00 | 0.03 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.07 | -0.83% | 0.83% | 6.6% |
| 2 | -0.25 | 0.01 | -0.76% | 0.59% | 4.7% |
| 5 | -0.20 | 0.04 | -0.62% | 0.51% | 4.1% |
| 10 | -0.20 | 0.02 | -0.60% | 0.45% | 3.6% |
| 20 | -0.17 | 0.05 | -0.47% | 0.39% | 3.1% |
| 40 | -0.11 | 0.12 | -0.27% | 0.33% | 2.7% |
| 60 | -0.12 | 0.12 | -0.28% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.31 | 0.31 | 0.28 | 0.30 | 0.26 | 0.25 | 0.23 | 0.21 | 0.22 | 0.26 | 0.31 | 0.25 | 0.21 | 0.14 | 0.18 | 0.18 | 0.18 | 0.26 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.56 | 1.12 | 0.97 | -1.11 | -1.66 | 1.12 | 0.97 |
| 2013 | 0.07 | 0.92 | 0.76 | 1.00 | 0.59 | 0.92 | 0.76 |
| 2014 | 1.14 | -0.81 | -1.07 | 0.16 | -0.30 | -0.81 | -1.07 |
| 2015 | -0.45 | 1.22 | 1.02 | 0.46 | 0.17 | 1.22 | 1.02 |
| 2016 | -0.16 | -1.07 | -1.32 | -1.11 | -1.52 | -1.07 | -1.32 |
| 2017 | 0.52 | 0.14 | -0.11 | 0.29 | -0.12 | 0.14 | -0.11 |
| 2018 | 0.36 | -0.18 | -0.47 | -0.60 | -0.97 | -0.18 | -0.47 |
| 2019 | 0.23 | 0.51 | 0.20 | 0.27 | -0.11 | 0.51 | 0.20 |
| 2020 | 0.85 | -1.15 | -1.39 | -0.55 | -0.83 | -1.15 | -1.39 |
| 2021 | -0.42 | 0.49 | 0.26 | 1.01 | 0.69 | 0.49 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.12

- Top 1% of name-days: -1123% of the gross P&L (32% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.27% against 0.29%).
- Against the market: long side 0.17% a year (Sharpe 0.16), short side 0.13% (Sharpe 0.05; positive = its names lagged the market); long share 57%. Raw: long 6.99%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.00% | -0.00 | 0.25 |
| mid | 173% | 0.51% | 0.31 | 0.29 |
| high | -72% | -0.21% | -0.15 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | 0.258% | 88.1% | 669 |
| UNXLD@2010-12-10 | UNXL | 0.252% | 86.1% | 379 |
| SGMS@2004-01-02 | SGMS | -0.188% | -64.0% | 2265 |
| CRR@2004-01-02 | CRR | -0.160% | -54.5% | 1469 |
| NTN@2004-01-02 | BTX | 0.160% | 54.5% | 127 |
| OMI@2004-01-02 | OMI | -0.146% | -49.8% | 2115 |
| LXU@2004-01-02 | LXU | -0.144% | -49.1% | 1340 |
| INSP@2004-01-02 | BCOR | -0.138% | -46.9% | 2265 |
| XEC@2004-01-02 |  | -0.127% | -43.3% | 2223 |
| MVIS@2004-01-02 | MVIS | 0.126% | 43.1% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01591 | -87.3% | 1.3894% | 47.5% | yes |
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.03071 | -26.0% | 0.7984% | 27.3% |  |
| 2012-11-13 | AKS@2004-01-02 | AKS | -0.04193 | -17.6% | 0.7373% | 25.2% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01606 | 45.6% | -0.7328% | -25.1% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.02621 | 25.9% | -0.6781% | -23.2% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.02899 | -23.1% | 0.6697% | 22.9% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00821 | 81.4% | -0.6680% | -22.8% |  |
| 2013-09-05 | KDN@2004-01-02 | KDN | -0.02920 | 22.9% | -0.6674% | -22.8% |  |
| 2013-10-31 | CRR@2004-01-02 | CRR | -0.02103 | 28.3% | -0.5954% | -20.4% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.01459 | 37.7% | -0.5494% | -18.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -1551% of the gross P&L (43% of the absolute contributions); top 10 names: 198%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.16% against 0.21%).
- Against the market: long side 0.76% a year (Sharpe 0.56), short side -0.54% (Sharpe -0.17; positive = its names lagged the market); long share 350%. Raw: long 5.87%, short -5.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.05% | 0.03 | 0.24 |
| mid | 313% | 0.66% | 0.31 | 0.28 |
| high | -239% | -0.50% | -0.30 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNXLD@2010-12-10 | UNXL | 0.241% | 114.0% | 316 |
| SYNA@2004-01-02 | SYNA | -0.221% | -104.7% | 2111 |
| LCI@2004-01-02 | LCI | 0.219% | 103.7% | 1628 |
| WFR@2004-01-02 | SUNE | 0.196% | 92.7% | 606 |
| CMTL@2004-01-02 | CMTL | -0.176% | -83.2% | 2111 |
| BBBY@2004-01-02 | BBBY | -0.167% | -79.2% | 2090 |
| LXU@2004-01-02 | LXU | 0.164% | 77.9% | 1190 |
| FXCM@2010-12-02 | FXCM | 0.162% | 76.5% | 305 |
| LITE@2015-08-04 | LITE | 0.144% | 68.2% | 1354 |
| NTRA@2015-07-02 | NTRA | -0.144% | -68.1% | 834 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.02343 | -87.3% | 2.0462% | 97.0% | yes |
| 2017-11-07 | KIND@2004-01-02 | KND | -0.02957 | 40.0% | -1.1830% | -56.1% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.02316 | 45.6% | -1.0568% | -50.1% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.02572 | 37.7% | -0.9686% | -45.9% |  |
| 2016-11-03 | LCI@2004-01-02 | LCI | -0.03634 | -26.6% | 0.9664% | 45.8% |  |
| 2021-09-28 | GOGO@2013-06-21 | GOGO | -0.02266 | 37.6% | -0.8531% | -40.4% |  |
| 2018-11-12 | LITE@2015-08-04 | LITE | -0.02487 | -33.0% | 0.8201% | 38.9% |  |
| 2020-02-04 | PBYI@2012-10-19 | PBYI | -0.02505 | 31.6% | -0.7914% | -37.5% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.02315 | 33.0% | -0.7652% | -36.3% |  |
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.02733 | -26.0% | 0.7105% | 33.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.20 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **48,946**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
