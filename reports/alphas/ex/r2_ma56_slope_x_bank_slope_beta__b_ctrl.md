# r2_ma56_slope_x_bank_slope_beta__b_ctrl

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): control: B(SLP3) alone within SIC2 60-67, always long.

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.00** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.00 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3600% / 11% / 3785% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.60 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.69% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.00 | -0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | -0.43 |
| residual Sharpe after momentum and reversal | -0.07 | -0.27 |
| Sharpe, gross, returns clipped at ±30% | -0.00 | -0.12 |
| rank IC x 100 | -0.03 | -0.05 |
| IC t-stat | -0.60 | -0.79 |
| P&L t-stat, gross, unsmoothed | -0.72 | -1.38 |
| Sharpe, gross, best-net half-life | 0.00 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.00 | **-0.07** | -0.06 | 0.09 | 0.04 |
| unsmoothed (h0) | -0.22 | -0.28 | -0.07 | 0.08 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.14 | -0.05 | -0.03 | 0.02 | 0.04 | -0.12 | -0.18 | -0.09 | -0.03 | 0.04 | 0.15 | 0.11 | 0.12 | -0.04 | 0.08 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.22 | -1.12% | 0.38% | 3.0% |
| 2 | -0.46 | -0.20 | -1.01% | 0.32% | 2.5% |
| 5 | -0.43 | -0.19 | -0.95% | 0.29% | 2.3% |
| 10 | -0.39 | -0.15 | -0.85% | 0.27% | 2.1% |
| 20 | -0.34 | -0.10 | -0.72% | 0.25% | 2.0% |
| 40 | -0.27 | -0.04 | -0.57% | 0.23% | 1.9% |
| 60 | -0.23 | 0.00 | -0.47% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.02 | -0.02 | -0.01 | -0.01 | -0.01 | -0.01 | -0.02 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.32 | 0.06 | 0.16 | -0.28 | 0.32 | 0.06 |
| 2013 | 0.11 | 1.25 | 0.96 | 0.69 | 0.31 | 1.25 | 0.96 |
| 2014 | 0.01 | 0.20 | -0.08 | -0.06 | -0.42 | 0.20 | -0.08 |
| 2015 | 0.00 | 0.50 | 0.30 | 0.39 | 0.14 | 0.50 | 0.30 |
| 2016 | 0.18 | 1.04 | 0.83 | 1.44 | 1.14 | 1.04 | 0.83 |
| 2017 | -0.27 | -0.64 | -0.94 | -0.78 | -1.16 | -0.64 | -0.94 |
| 2018 | -0.15 | 0.05 | -0.24 | -0.26 | -0.61 | 0.05 | -0.24 |
| 2019 | -0.02 | -0.24 | -0.50 | -0.97 | -1.34 | -0.24 | -0.50 |
| 2020 | -0.09 | -1.09 | -1.27 | -1.42 | -1.60 | -1.09 | -1.27 |
| 2021 | -0.26 | -0.48 | -0.71 | -0.56 | -0.82 | -0.48 | -0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.00

- Top 1% of name-days: -3600% of the gross P&L (11% of the absolute contributions); top 10 names: 3785%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.01% against 0.01%).
- Against the market: long side 0.71% a year (Sharpe 0.14), short side -0.69% (Sharpe -0.14; positive = its names lagged the market); long share 3493%. Raw: long 8.57%, short -8.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -164% | -0.01% | -0.01 | 0.40 |
| mid | 1852% | 0.17% | 0.09 | 0.33 |
| high | -1588% | -0.14% | -0.09 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SFG@2004-01-02 |  | 0.170% | 1887.2% | 1068 |
| OZRK@2004-01-02 | OZK | 0.163% | 1811.0% | 2517 |
| FNF@2006-10-25 | FNF | -0.135% | -1504.8% | 2517 |
| COWN@2006-07-13 | COWN | -0.127% | -1419.0% | 442 |
| CI@2004-01-02 | CI | 0.126% | 1408.1% | 2517 |
| SCH@2004-01-02 | SCHW | 0.122% | 1358.3% | 2517 |
| RJF@2004-01-02 | RJF | 0.119% | 1324.3% | 2517 |
| HOMB@2006-06-23 | HOMB | 0.118% | 1314.7% | 2517 |
| PFS@2004-01-02 | PFS | -0.108% | -1204.6% | 2517 |
| CME@2004-01-02 | CME | -0.107% | -1189.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00719 | 92.6% | -0.6658% | -742.1% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01240 | 47.9% | 0.5943% | 662.5% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01011 | 47.8% | 0.4833% | 538.8% |  |
| 2018-01-22 | VR@2007-07-25 | VR | 0.00791 | 44.0% | 0.3484% | 388.4% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00645 | 50.4% | 0.3253% | 362.5% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00460 | -62.8% | 0.2888% | 321.9% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.00814 | -34.7% | -0.2822% | -314.5% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00428 | 65.8% | -0.2815% | -313.8% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00705 | 37.3% | 0.2631% | 293.3% |  |
| 2020-03-16 | STC@2004-01-02 | STC | 0.01187 | -21.4% | -0.2542% | -283.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 89% of the gross P&L (11% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.51% against -0.49%).
- Against the market: long side 0.38% a year (Sharpe 0.08), short side -0.86% (Sharpe -0.19; positive = its names lagged the market); long share -78%. Raw: long 8.24%, short -8.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | -0.23% | -0.15 | 0.39 |
| mid | -13% | 0.06% | 0.04 | 0.33 |
| high | 66% | -0.33% | -0.21 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OZRK@2004-01-02 | OZK | 0.172% | -34.7% | 2517 |
| SFG@2004-01-02 |  | 0.168% | -33.9% | 1068 |
| MORN@2005-05-03 | MORN | -0.148% | 29.9% | 2517 |
| SCH@2004-01-02 | SCHW | 0.138% | -27.9% | 2517 |
| GLRE@2007-05-24 | GLRE | -0.128% | 25.9% | 2181 |
| FNF@2006-10-25 | FNF | -0.128% | 25.9% | 2517 |
| FFIN@2004-01-02 | FFIN | 0.122% | -24.7% | 2517 |
| RJF@2004-01-02 | RJF | 0.121% | -24.4% | 2517 |
| STC@2004-01-02 | STC | -0.118% | 23.9% | 2517 |
| CME@2004-01-02 | CME | -0.118% | 23.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00687 | 92.6% | -0.6366% | 12.9% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01175 | 47.9% | 0.5635% | -11.4% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01035 | 47.8% | 0.4950% | -10.0% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00625 | 50.4% | 0.3150% | -6.4% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00793 | 37.3% | 0.2959% | -6.0% |  |
| 2018-01-22 | VR@2007-07-25 | VR | 0.00657 | 44.0% | 0.2892% | -5.9% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | 0.00744 | -38.7% | -0.2880% | 5.8% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | -0.00526 | -54.7% | 0.2880% | -5.8% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00643 | -42.9% | -0.2757% | 5.6% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.00732 | -34.7% | -0.2538% | 5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.10 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **73,425**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
