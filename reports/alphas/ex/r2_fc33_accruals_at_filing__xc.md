# r2_fc33_accruals_at_filing__xc

-acc_s minus its cross-sectional OLS fit on SUR(cfo_q / assets[1]) (FC31's cash-flow surprise), each session over names whose 10-Q became usable in the last 63 sessions (what accruals add to it); held 20 sessions; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 22% / -16% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.01 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.59 |
| residual Sharpe after momentum and reversal | 0.71 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.58 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 1.01 | 1.16 |
| P&L t-stat, gross, unsmoothed | 2.10 | 1.92 |
| Sharpe, gross, best-net half-life | 0.32 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | 0.06 |
| best-net half-life | 40 | 60 |
| style R² | 0.22 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.71** | -0.12 | 0.06 | 0.05 |
| unsmoothed (h0) | 0.68 | 0.71 | -0.12 | 0.06 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.20 | -0.08 | 0.00 | -0.01 | -0.01 | -0.40 | -0.03 | -0.21 | -0.10 | 0.20 | 0.20 | 0.11 | 0.14 | -0.24 | 0.22 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.68 | -2.02% | 3.59% | 28.5% |
| 2 | -0.61 | 0.38 | -1.46% | 2.12% | 16.8% |
| 5 | -0.47 | 0.36 | -0.89% | 1.33% | 10.6% |
| 10 | -0.32 | 0.43 | -0.47% | 0.85% | 6.7% |
| 20 | -0.22 | 0.38 | -0.31% | 0.59% | 4.7% |
| 40 | -0.17 | 0.32 | -0.25% | 0.48% | 3.8% |
| 60 | -0.18 | 0.27 | -0.28% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.01 | 0.01 | -0.00 | 0.01 | -0.02 | -0.01 | -0.00 | 0.04 | 0.02 | -0.00 | -0.03 | -0.01 | -0.02 | -0.01 | -0.01 | -0.02 | -0.01 | 0.00 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 1.59 | -0.06 | 1.59 | -0.06 | -0.05 | -0.54 |
| 2013 | 0.09 | 2.39 | 0.45 | 2.39 | 0.45 | 0.90 | 0.12 |
| 2014 | -0.08 | -0.65 | -2.56 | -0.65 | -2.56 | -0.93 | -1.51 |
| 2015 | -0.26 | -1.84 | -3.39 | -1.84 | -3.39 | -1.04 | -1.54 |
| 2016 | 0.12 | 0.07 | -1.28 | 0.07 | -1.28 | 1.62 | 1.15 |
| 2017 | 0.12 | 0.74 | -0.78 | 0.74 | -0.78 | -0.16 | -0.70 |
| 2018 | 0.16 | 1.54 | -0.01 | 1.54 | -0.01 | 1.90 | 1.35 |
| 2019 | 0.21 | 1.64 | -0.01 | 1.64 | -0.01 | 2.48 | 1.90 |
| 2020 | -0.05 | -0.09 | -1.11 | -0.09 | -1.11 | -0.87 | -1.21 |
| 2021 | 0.19 | 1.91 | 0.70 | 1.91 | 0.70 | 0.61 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 27% of the gross P&L (22% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.75% against 1.81%).
- Against the market: long side -0.13% a year (Sharpe -0.05), short side 1.93% (Sharpe 0.72; positive = its names lagged the market); long share -7%. Raw: long 6.86%, short -5.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.77% | 0.46 | 0.28 |
| mid | 53% | 0.96% | 0.54 | 0.30 |
| high | 5% | 0.08% | 0.05 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JOYG@2004-01-02 | JOY | -0.162% | -8.9% | 414 |
| GCO@2004-01-02 | GCO | -0.155% | -8.6% | 714 |
| PAY@2005-04-29 | PAY | 0.145% | 8.0% | 440 |
| CODX@2017-07-12 | CODX | -0.123% | -6.8% | 159 |
| PVH@2004-01-02 | PVH | 0.116% | 6.4% | 735 |
| ZUMZ@2005-05-06 | ZUMZ | -0.115% | -6.3% | 656 |
| SCHN@2004-01-02 | SCHN | -0.107% | -5.9% | 694 |
| SFIX@2017-11-17 | SFIX | 0.104% | 5.8% | 171 |
| CRUS@2004-01-02 | CRUS | 0.104% | 5.7% | 680 |
| CONN@2004-01-02 | CONN | -0.104% | -5.7% | 484 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-28 | PETS@2004-01-23 | PETS | -0.04881 | -26.4% | 1.2870% | 7.1% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | -0.03262 | -19.2% | 0.6278% | 3.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00742 | 81.1% | 0.6019% | 3.3% |  |
| 2020-07-15 | HRB@2004-01-02 | HRB | -0.04884 | 12.1% | -0.5921% | -3.3% |  |
| 2020-07-15 | SIG@2004-11-16 | SIG | -0.05593 | 9.9% | -0.5551% | -3.1% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.04209 | 12.2% | 0.5152% | 2.9% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | -0.02541 | 20.1% | -0.5095% | -2.8% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | 0.02008 | -22.8% | -0.4579% | -2.5% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.00883 | 50.7% | -0.4474% | -2.5% |  |
| 2016-01-08 | CONN@2004-01-02 | CONN | 0.02882 | -15.2% | -0.4375% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.04 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **80,796**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
