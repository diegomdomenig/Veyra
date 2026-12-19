# r2_fc32_cash_confirmation__fade_h20

__fade (e x conf = |e| c) held 20 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.84 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 22% / 34% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 2.57 |
| IC t-stat (Newey-West, 10 lags) | 6.91 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0085 / 5.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.59 |
| residual Sharpe after momentum and reversal | 0.84 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.63 |
| rank IC x 100 | 0.38 | 0.36 |
| IC t-stat | 6.91 | 6.44 |
| P&L t-stat, gross, unsmoothed | 2.66 | 1.79 |
| Sharpe, gross, best-net half-life | 0.46 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.84** | 0.13 | -0.05 | 0.06 |
| unsmoothed (h0) | 0.85 | 0.84 | 0.13 | -0.05 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.01 | -0.01 | -0.01 | -0.12 | 0.51 | -0.00 | 0.16 | 0.09 | -0.17 | -0.21 | -0.02 | -0.12 | 0.27 | 0.35 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.85 | -1.53% | 3.51% | 27.8% |
| 2 | -0.59 | 0.50 | -1.28% | 2.12% | 16.8% |
| 5 | -0.68 | 0.23 | -1.15% | 1.29% | 10.2% |
| 10 | -0.45 | 0.31 | -0.62% | 0.81% | 6.4% |
| 20 | -0.26 | 0.32 | -0.36% | 0.56% | 4.5% |
| 40 | -0.05 | 0.43 | -0.07% | 0.46% | 3.7% |
| 60 | 0.03 | 0.46 | 0.04% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.27 | 0.25 | 0.20 | 0.21 | 0.18 | 0.16 | 0.19 | 0.16 | 0.18 | 0.16 | 0.14 | 0.13 | 0.14 | 0.16 | 0.16 | 0.15 | 0.14 | 0.19 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 2.67 | 1.08 | 2.67 | 1.08 | 2.11 | 1.68 |
| 2013 | 0.22 | -0.17 | -1.90 | -0.17 | -1.90 | 0.10 | -0.53 |
| 2014 | 0.46 | 0.83 | -0.90 | 0.83 | -0.90 | 0.82 | 0.22 |
| 2015 | 0.66 | 2.76 | 1.06 | 2.76 | 1.06 | 1.54 | 1.05 |
| 2016 | 0.34 | 0.44 | -1.24 | 0.44 | -1.24 | -0.66 | -1.11 |
| 2017 | 0.58 | 2.45 | 0.80 | 2.45 | 0.80 | 0.16 | -0.29 |
| 2018 | 0.29 | 0.41 | -1.01 | 0.41 | -1.01 | 2.15 | 1.67 |
| 2019 | 0.15 | -0.14 | -1.79 | -0.14 | -1.79 | -1.21 | -1.72 |
| 2020 | 0.11 | -0.10 | -1.04 | -0.10 | -1.04 | -1.47 | -1.77 |
| 2021 | 0.44 | 0.89 | -0.42 | 0.89 | -0.42 | 2.50 | 2.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 5% of the gross P&L (22% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 2.29% against 2.22%).
- Against the market: long side 0.89% a year (Sharpe 0.35), short side 1.29% (Sharpe 0.50; positive = its names lagged the market); long share 41%. Raw: long 8.45%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.01% | 0.60 | 0.27 |
| mid | -9% | -0.19% | -0.12 | 0.29 |
| high | 63% | 1.40% | 0.81 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PVH@2004-01-02 | PVH | -0.180% | -8.1% | 753 |
| FRED@2004-01-02 | FRED | 0.165% | 7.5% | 271 |
| EXPR@2010-05-13 | EXPR | -0.161% | -7.2% | 463 |
| ADBE@2004-01-02 | ADBE | 0.157% | 7.1% | 701 |
| HPQ@2004-01-02 | HPQ | 0.148% | 6.7% | 777 |
| RH@2012-11-02 | RH | 0.134% | 6.1% | 552 |
| RAD@2004-01-02 | RAD | 0.130% | 5.8% | 325 |
| JCP@2004-01-02 | JCP | 0.128% | 5.8% | 404 |
| SGH@2017-05-24 | SGH | 0.124% | 5.6% | 139 |
| WGO@2004-01-02 | WGO | 0.114% | 5.1% | 641 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | MW@2004-01-02 | MW | -0.03640 | 27.8% | -1.0111% | -4.6% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.03622 | -20.7% | 0.7486% | 3.4% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.02655 | 24.8% | 0.6589% | 3.0% |  |
| 2021-07-19 | SCHN@2004-01-02 | SCHN | 0.06331 | -10.0% | -0.6331% | -2.9% |  |
| 2012-10-03 | HPQ@2004-01-02 | HPQ | -0.04574 | -13.0% | 0.5928% | 2.7% |  |
| 2018-10-22 | UNFI@2004-01-02 | UNFI | 0.06941 | -8.4% | -0.5862% | -2.6% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.04742 | 12.2% | 0.5805% | 2.6% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | -0.02523 | -22.8% | 0.5754% | 2.6% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.01975 | 28.6% | -0.5649% | -2.6% |  |
| 2016-01-29 | MU@2004-01-02 | MU | -0.04438 | 11.6% | -0.5141% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.26 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **78,584**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
