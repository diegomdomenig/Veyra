# r2_al62_tech_peer_momentum__l1_1530

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; the partial day only (close of t-1 to 15:30 of t), all peers, not residualised.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 12% / 22% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.58 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.92 |
| Sharpe, net, traded one session later | -0.75 |
| Sharpe, net of the cost model ($100M) | -2.73 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 18.4% |
| cost-model cost a year | 9.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.26% / -1.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.89 |
| residual Sharpe after momentum and reversal | 0.82 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.83 |
| rank IC x 100 | 0.20 | 0.21 |
| IC t-stat | 1.58 | 1.51 |
| P&L t-stat, gross, unsmoothed | 2.66 | 2.90 |
| Sharpe, gross, best-net half-life | 0.40 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.82** | 0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.82 | 0.82 | 0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.09 | 0.02 | 0.01 | 0.02 | -0.03 | 0.22 | 0.10 | 0.10 | 0.10 | -0.11 | -0.12 | -0.11 | -0.11 | 0.11 | 0.08 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.92 | 0.82 | -15.07% | 16.91% | 134.2% |
| 2 | -3.15 | 0.70 | -8.38% | 9.98% | 79.2% |
| 5 | -2.20 | 0.46 | -5.82% | 6.79% | 53.9% |
| 10 | -1.62 | 0.33 | -4.32% | 4.96% | 39.4% |
| 20 | -1.08 | 0.34 | -2.95% | 3.63% | 28.8% |
| 40 | -0.62 | 0.41 | -1.79% | 2.71% | 21.5% |
| 60 | -0.47 | 0.40 | -1.39% | 2.32% | 18.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.04 | -0.06 | -0.06 | 0.20 | -0.14 | 0.03 | -0.03 | -0.10 | 0.10 | -0.12 | -0.01 | -0.11 | -0.15 | -0.02 | -0.08 | 0.08 | 0.08 | 0.04 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.95 | 1.60 | -5.99 | 1.60 | -5.99 | -0.58 | -1.58 |
| 2013 | 0.68 | 2.72 | -6.23 | 2.72 | -6.23 | 1.79 | 0.76 |
| 2014 | 0.50 | 1.79 | -5.98 | 1.79 | -5.98 | 0.95 | 0.19 |
| 2015 | -0.42 | -0.67 | -7.68 | -0.67 | -7.68 | 0.11 | -0.72 |
| 2016 | -0.08 | 0.52 | -6.90 | 0.52 | -6.90 | -1.48 | -2.50 |
| 2017 | 0.22 | 1.81 | -5.56 | 1.81 | -5.56 | 0.23 | -0.73 |
| 2018 | 0.13 | -0.09 | -7.49 | -0.09 | -7.49 | -0.13 | -1.02 |
| 2019 | 0.42 | 1.73 | -5.55 | 1.73 | -5.55 | 1.89 | 0.94 |
| 2020 | -0.16 | 0.81 | -3.70 | 0.81 | -3.70 | 0.08 | -0.59 |
| 2021 | -0.21 | -0.83 | -6.56 | -0.83 | -6.56 | 1.15 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: 33% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.92% against 2.09%).
- Against the market: long side 2.30% a year (Sharpe 0.85), short side -0.19% (Sharpe -0.07; positive = its names lagged the market); long share 109%. Raw: long 10.14%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.69% | 0.56 | 0.25 |
| mid | 39% | 0.82% | 0.61 | 0.30 |
| high | 28% | 0.59% | 0.47 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALGN@2004-01-02 | ALGN | 0.088% | 4.2% | 2266 |
| FARO@2004-01-02 | FARO | 0.086% | 4.1% | 2517 |
| AERI@2013-10-25 | AERI | 0.082% | 3.9% | 1723 |
| SSYS@2004-01-02 | SSYS | -0.081% | -3.9% | 2517 |
| IPGP@2006-12-13 | IPGP | 0.074% | 3.5% | 2517 |
| IRWD@2010-02-03 | IRWD | 0.073% | 3.5% | 2517 |
| MLNX@2007-02-08 |  | 0.071% | 3.4% | 2096 |
| VRX@2004-01-02 | BHC | 0.068% | 3.3% | 2348 |
| OSTK@2004-01-02 | OSTK | -0.065% | -3.1% | 1804 |
| VSTO@2015-02-10 | VSTO | 0.064% | 3.1% | 1363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00195 | 295.4% | 0.5769% | 2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00265 | 170.8% | 0.4530% | 2.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00289 | 121.7% | 0.3512% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00168 | 193.5% | 0.3243% | 1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00178 | 172.2% | 0.3066% | 1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00334 | -84.5% | 0.2824% | 1.3% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00160 | 171.6% | 0.2752% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00118 | 230.9% | -0.2721% | -1.3% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00327 | -81.4% | 0.2664% | 1.3% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00196 | 130.0% | 0.2550% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.38 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **56,072**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
