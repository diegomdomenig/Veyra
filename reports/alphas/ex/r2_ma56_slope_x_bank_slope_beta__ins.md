# r2_ma56_slope_x_bank_slope_beta__ins

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): insurers only (SIC2 63): B(LVL) from the same joint fit x the 126-session change of DGS10 over the deviation of such changes (reinvestment yields).

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.03 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.03 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -219% / 12% / -254% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0022 / -0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.02 |
| best-gross half-life | 20 | 2 |
| Sharpe, gross, unsmoothed | -0.03 | -0.01 |
| residual Sharpe after momentum and reversal | -0.03 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.02 |
| rank IC x 100 | 0.00 | -0.04 |
| IC t-stat | 0.04 | -0.76 |
| P&L t-stat, gross, unsmoothed | -0.12 | -0.03 |
| Sharpe, gross, best-net half-life | 0.04 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.12 |
| best-net half-life | 20 | 20 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.04 | **-0.03** | 0.01 | 0.10 | 0.01 |
| unsmoothed (h0) | -0.03 | -0.09 | 0.00 | 0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.04 | 0.01 | -0.07 | 0.04 | -0.02 | -0.01 | -0.14 | 0.02 | 0.04 | -0.03 | 0.01 | 0.00 | -0.01 | 0.03 | 0.04 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | -0.03 | -1.58% | 1.18% | 9.4% |
| 2 | -0.29 | -0.05 | -1.29% | 0.83% | 6.5% |
| 5 | -0.27 | -0.07 | -1.19% | 0.65% | 5.1% |
| 10 | -0.22 | -0.04 | -0.98% | 0.55% | 4.4% |
| 20 | -0.13 | 0.04 | -0.55% | 0.48% | 3.8% |
| 40 | -0.29 | -0.14 | -1.26% | 0.41% | 3.3% |
| 60 | -0.40 | -0.26 | -1.77% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.00 | 0.01 | 0.02 | -0.00 | 0.01 | 0.02 | 0.02 | 0.02 | 0.01 | 0.02 | 0.03 | 0.03 | 0.02 | 0.00 | 0.01 | 0.03 | 0.04 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -1.74 | -2.00 | -2.02 | -2.47 | -1.74 | -2.00 |
| 2013 | 0.18 | -1.34 | -1.57 | -0.72 | -1.13 | -1.34 | -1.57 |
| 2014 | -0.26 | -1.63 | -1.98 | -2.19 | -2.77 | -1.63 | -1.98 |
| 2015 | 0.11 | 0.40 | 0.21 | 0.87 | 0.29 | 0.40 | 0.21 |
| 2016 | -0.04 | 0.01 | -0.18 | 0.04 | -0.41 | 0.01 | -0.18 |
| 2017 | -0.02 | 0.79 | 0.49 | 0.33 | -0.22 | 0.79 | 0.49 |
| 2018 | -0.17 | -0.37 | -0.53 | -0.42 | -0.81 | -0.37 | -0.53 |
| 2019 | 0.17 | 0.83 | 0.66 | 0.44 | 0.26 | 0.83 | 0.66 |
| 2020 | 0.07 | 0.76 | 0.67 | 0.56 | 0.41 | 0.76 | 0.67 |
| 2021 | 0.01 | 0.40 | 0.27 | 0.56 | 0.22 | 0.40 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.04

- Top 1% of name-days: -219% of the gross P&L (12% of the absolute contributions); top 10 names: -254%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.13% against 0.17%).
- Against the market: long side 0.62% a year (Sharpe 0.11), short side -0.48% (Sharpe -0.09; positive = its names lagged the market); long share 446%. Raw: long 8.48%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 351% | 0.61% | 0.27 | 0.33 |
| mid | 384% | 0.67% | 0.26 | 0.38 |
| high | -635% | -1.11% | -0.48 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWGP@2004-10-21 | TWGP | -0.346% | -197.9% | 462 |
| PRA@2004-01-02 | PRA | 0.264% | 151.1% | 2517 |
| AGII@2007-09-05 | ARGO | 0.251% | 143.8% | 2517 |
| ESGR@2004-01-02 | ESGR | -0.224% | -128.4% | 2517 |
| AFG@2004-01-02 | AFG | -0.196% | -112.5% | 2517 |
| HMN@2004-01-02 | HMN | -0.188% | -107.7% | 2517 |
| PGR@2004-01-02 | PGR | -0.181% | -103.9% | 2517 |
| FAF@2010-06-02 | FAF | 0.171% | 98.2% | 2202 |
| HCI@2012-10-25 | HCI | 0.160% | 91.6% | 1256 |
| GTS@2007-12-07 | GTS | -0.154% | -88.1% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.03068 | 47.9% | 1.4706% | 84.3% |  |
| 2015-12-23 | GNW@2004-05-25 | GNW | 0.11274 | 12.4% | 1.3970% | 80.1% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.02735 | 37.3% | 1.0206% | 58.5% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.02355 | -42.9% | -1.0098% | -57.9% |  |
| 2013-10-08 | TWGP@2004-10-21 | TWGP | 0.02336 | -40.8% | -0.9519% | -54.6% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.02346 | 38.8% | 0.9100% | 52.2% |  |
| 2020-03-24 | AFG@2004-01-02 | AFG | -0.04040 | 21.3% | -0.8602% | -49.3% |  |
| 2020-03-16 | AFG@2004-01-02 | AFG | -0.03264 | -26.3% | 0.8580% | 49.2% |  |
| 2013-09-18 | TWGP@2004-10-21 | TWGP | 0.02886 | -28.0% | -0.8069% | -46.3% |  |
| 2020-03-18 | AFG@2004-01-02 | AFG | -0.03540 | -22.7% | 0.8037% | 46.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: -184% of the gross P&L (12% of the absolute contributions); top 10 names: -220%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.19% against -0.15%).
- Against the market: long side 0.67% a year (Sharpe 0.12), short side -0.87% (Sharpe -0.17; positive = its names lagged the market); long share -326%. Raw: long 8.16%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -202% | 0.29% | 0.13 | 0.33 |
| mid | -276% | 0.40% | 0.16 | 0.38 |
| high | 578% | -0.84% | -0.34 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWGP@2004-10-21 | TWGP | -0.363% | 249.5% | 461 |
| RDN@2004-01-02 | RDN | -0.279% | 191.8% | 2253 |
| AGII@2007-09-05 | ARGO | 0.268% | -184.5% | 2504 |
| HCI@2012-10-25 | HCI | 0.245% | -168.3% | 1249 |
| MOH@2004-01-02 | MOH | 0.227% | -156.1% | 2504 |
| ANAT@2004-01-02 | ANAT | 0.223% | -153.3% | 2294 |
| WCG@2004-07-01 |  | 0.195% | -134.2% | 2025 |
| AFG@2004-01-02 | AFG | -0.192% | 131.8% | 2504 |
| GTS@2007-12-07 | GTS | -0.191% | 131.5% | 2275 |
| PRA@2004-01-02 | PRA | 0.187% | -128.3% | 2504 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.02933 | 47.9% | 1.4059% | -96.8% |  |
| 2021-12-07 | TRUP@2014-07-18 | TRUP | 0.02743 | 39.0% | 1.0708% | -73.7% |  |
| 2013-10-08 | TWGP@2004-10-21 | TWGP | 0.02610 | -40.8% | -1.0638% | 73.2% |  |
| 2020-03-16 | AFG@2004-01-02 | AFG | -0.03246 | -26.3% | 0.8532% | -58.7% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.02275 | 37.3% | 0.8487% | -58.4% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.01868 | -42.9% | -0.8009% | 55.1% |  |
| 2020-05-08 | PRA@2004-01-02 | PRA | -0.03609 | -21.5% | 0.7776% | -53.5% |  |
| 2020-03-18 | AFG@2004-01-02 | AFG | -0.03388 | -22.7% | 0.7692% | -52.9% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.01949 | 38.8% | 0.7561% | -52.0% |  |
| 2013-09-18 | TWGP@2004-10-21 | TWGP | 0.02658 | -28.0% | -0.7433% | 51.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.08 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **73,733**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
