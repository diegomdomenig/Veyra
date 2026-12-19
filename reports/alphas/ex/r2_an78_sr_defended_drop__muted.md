# r2_an78_sr_defended_drop__muted

As main started at d+2 (items known by 15:30 of d+2) on the verdicts the price has not followed: sign(def) * (ar[d+1] + the 15:30 move of d+2) / sigma[d+2] < 0, DECAY 21.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.30 / -0.56 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.12 / -0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -31% / 28% / 106% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.71 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0061 / -1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -1.11% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -1.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | -0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.44 | -0.35 |
| residual Sharpe after momentum and reversal | -0.30 | -0.21 |
| Sharpe, gross, returns clipped at ±30% | -0.12 | -0.12 |
| rank IC x 100 | -0.03 | 0.03 |
| IC t-stat | -0.71 | 0.63 |
| P&L t-stat, gross, unsmoothed | -1.41 | -1.10 |
| Sharpe, gross, best-net half-life | -0.13 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.13 | **-0.30** | 0.20 | 0.06 | 0.08 |
| unsmoothed (h0) | -0.44 | -0.56 | 0.14 | 0.21 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.02 | 0.16 | 0.01 | 0.03 | 0.07 | 0.27 | -0.08 | 0.16 | -0.04 | -0.18 | -0.13 | -0.19 | -0.16 | 0.13 | 0.12 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.44 | -7.22% | 3.68% | 29.2% |
| 2 | -0.97 | -0.64 | -7.37% | 2.31% | 18.3% |
| 5 | -0.76 | -0.49 | -5.21% | 1.59% | 12.6% |
| 10 | -0.64 | -0.41 | -3.69% | 1.08% | 8.6% |
| 20 | -0.50 | -0.30 | -2.39% | 0.73% | 5.8% |
| 40 | -0.40 | -0.19 | -1.46% | 0.51% | 4.1% |
| 60 | -0.34 | -0.13 | -1.11% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.02 | -0.05 | -0.03 | -0.00 | 0.02 | 0.02 | 0.02 | 0.10 | 0.03 | 0.02 | 0.10 | 0.09 | 0.04 | 0.05 | 0.03 | 0.01 | 0.01 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -1.06 | -1.29 | -0.19 | -0.71 | -1.06 | -1.29 |
| 2013 | 0.11 | -0.90 | -1.20 | -0.14 | -0.79 | -0.90 | -1.20 |
| 2014 | 0.04 | -0.13 | -0.37 | 0.58 | -0.01 | -0.13 | -0.37 |
| 2015 | -0.09 | -0.45 | -0.66 | -1.52 | -2.00 | -0.45 | -0.66 |
| 2016 | -0.45 | -1.17 | -1.34 | -2.57 | -3.09 | -1.17 | -1.34 |
| 2017 | 0.15 | 0.63 | 0.43 | 1.85 | 1.32 | 0.63 | 0.43 |
| 2018 | -0.18 | 1.16 | 0.96 | -1.16 | -1.70 | 1.16 | 0.96 |
| 2019 | 0.18 | 0.29 | 0.09 | 0.40 | -0.27 | 0.29 | 0.09 |
| 2020 | 0.15 | 0.08 | -0.16 | 0.55 | 0.21 | 0.08 | -0.16 |
| 2021 | -0.04 | 0.17 | -0.03 | -1.43 | -1.82 | 0.17 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.13

- Top 1% of name-days: -31% of the gross P&L (28% of the absolute contributions); top 10 names: 106%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.35% against -0.42%).
- Against the market: long side 0.62% a year (Sharpe 0.22), short side -1.04% (Sharpe -0.43; positive = its names lagged the market); long share -145%. Raw: long 8.49%, short -8.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | -0.01% | -0.01 | 0.22 |
| mid | -142% | 0.59% | 0.28 | 0.33 |
| high | 240% | -1.00% | -0.46 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | -0.202% | 48.4% | 1651 |
| WFR@2004-01-02 | SUNE | -0.195% | 46.8% | 98 |
| PTCT@2013-06-20 | PTCT | -0.183% | 43.9% | 1474 |
| ARIA@2004-01-02 |  | -0.166% | 39.9% | 803 |
| ITCI@2014-01-31 | ITCI | 0.164% | -39.4% | 615 |
| ESPR@2013-06-26 | ESPR | -0.154% | 37.0% | 1620 |
| AMD@2004-01-02 | AMD | 0.150% | -35.9% | 1188 |
| RLYP@2013-11-15 |  | 0.145% | -34.8% | 151 |
| ZS@2018-03-16 | ZS | 0.144% | -34.6% | 596 |
| VVUS@2004-01-02 | VVUS | -0.143% | 34.2% | 628 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00808 | 193.5% | 1.5640% | -37.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.01243 | 114.4% | -1.4215% | 34.2% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | -0.02393 | 43.2% | -1.0334% | 24.8% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01455 | 67.6% | 0.9835% | -23.7% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.01344 | 72.9% | -0.9792% | 23.5% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.01740 | 49.0% | 0.8520% | -20.5% |  |
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.02491 | 31.7% | -0.7887% | 19.0% |  |
| 2021-11-05 | BIGC@2020-08-05 | BIGC | 0.02649 | 28.3% | 0.7487% | -18.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00962 | 77.5% | -0.7458% | 17.9% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | 0.01849 | -39.4% | -0.7283% | 17.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.44

- Top 1% of name-days: 59% of the gross P&L (14% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe -0.48 (return a year -3.55% against -3.35%).
- Against the market: long side -0.96% a year (Sharpe -0.15), short side -2.33% (Sharpe -0.42; positive = its names lagged the market); long share 29%. Raw: long 5.74%, short -9.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | 0.36% | 0.09 | 0.15 |
| mid | 50% | -1.68% | -0.32 | 0.23 |
| high | 61% | -2.03% | -0.40 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EB@2018-09-20 | EB | 0.888% | -26.5% | 17 |
| PTIE@2004-01-02 | SAVA | -0.500% | 14.9% | 28 |
| LDRH@2013-10-09 | LDRH | -0.497% | 14.8% | 16 |
| MRVL@2004-01-02 | MRVL | 0.430% | -12.8% | 126 |
| VVUS@2004-01-02 | VVUS | -0.429% | 12.8% | 60 |
| MU@2004-01-02 | MU | 0.418% | -12.5% | 92 |
| AVII@2004-01-02 | SRPT | -0.387% | 11.5% | 81 |
| MOLX@2004-01-02 | MOLX | -0.352% | 10.5% | 42 |
| LBIO@2015-02-26 | IOVA | -0.338% | 10.1% | 43 |
| LRW@2004-01-02 | TBI | -0.335% | 10.0% | 41 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-18 | EB@2018-09-20 | EB | 0.15776 | 24.6% | 3.8765% | -11.6% |  |
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.10962 | 31.7% | -3.4709% | 10.4% |  |
| 2018-07-24 | NVRO@2014-11-06 | NVRO | -0.13146 | -26.3% | 3.4573% | -10.3% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.06442 | -50.7% | -3.2671% | 9.8% |  |
| 2015-10-22 | LRW@2004-01-02 | TBI | -0.13831 | 20.9% | -2.8888% | 8.6% |  |
| 2021-12-10 | EVBG@2016-09-16 | EVBG | 0.06033 | -45.4% | -2.7386% | 8.2% |  |
| 2015-10-09 | LDRH@2013-10-09 | LDRH | 0.10273 | -26.3% | -2.7067% | 8.1% |  |
| 2013-10-24 | ACAD@2004-05-27 | ACAD | 0.20950 | 12.3% | 2.5783% | -7.7% |  |
| 2015-07-24 | BIIB@2004-01-02 | BIIB | 0.11534 | -22.1% | -2.5467% | 7.6% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.04928 | -44.4% | 2.1903% | -6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.03 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **94,201**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
