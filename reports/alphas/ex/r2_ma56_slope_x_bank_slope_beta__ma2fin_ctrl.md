# r2_ma56_slope_x_bank_slope_beta__ma2fin_ctrl

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): control: MA2's main within SIC2 60-67 only (orthogonalised within the set).

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.05 / -0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.07 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -157% / 11% / -140% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.60 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -1.06% |
| daily turnover | 5.4% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.65% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | -0.21 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | -0.24 | -0.25 |
| residual Sharpe after momentum and reversal | -0.05 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | -0.20 |
| rank IC x 100 | -0.03 | -0.05 |
| IC t-stat | -0.60 | -0.80 |
| P&L t-stat, gross, unsmoothed | -0.68 | -0.71 |
| Sharpe, gross, best-net half-life | -0.07 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.07 | **-0.05** | -0.06 | 0.03 | 0.02 |
| unsmoothed (h0) | -0.24 | -0.26 | 0.02 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.07 | 0.01 | -0.02 | 0.02 | -0.05 | -0.11 | -0.10 | -0.04 | -0.06 | 0.05 | 0.06 | 0.04 | 0.05 | -0.08 | 0.05 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.51 | -0.24 | -5.22% | 4.49% | 35.7% |
| 2 | -1.81 | -0.22 | -3.92% | 3.20% | 25.4% |
| 5 | -1.67 | -0.45 | -3.55% | 2.35% | 18.7% |
| 10 | -1.44 | -0.44 | -3.07% | 1.89% | 15.0% |
| 20 | -1.00 | -0.28 | -2.11% | 1.26% | 10.0% |
| 40 | -0.66 | -0.13 | -1.36% | 0.83% | 6.6% |
| 60 | -0.52 | -0.07 | -1.06% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | 0.00 | 0.01 | -0.00 | -0.03 | -0.02 | -0.02 | -0.02 | 0.06 | 0.07 | 0.01 | 0.07 | 0.03 | 0.01 | -0.03 | 0.01 | 0.07 | 0.07 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.11 | -0.44 | 0.01 | -2.23 | -0.11 | -0.44 |
| 2013 | 0.16 | -1.10 | -1.79 | 0.10 | -2.76 | -1.10 | -1.79 |
| 2014 | -0.03 | -0.17 | -0.81 | -0.08 | -2.56 | -0.17 | -0.81 |
| 2015 | -0.18 | -0.97 | -1.49 | -0.37 | -3.00 | -0.97 | -1.49 |
| 2016 | -0.14 | -0.17 | -0.54 | -1.47 | -4.14 | -0.17 | -0.54 |
| 2017 | 0.07 | 1.94 | 1.37 | 1.84 | -1.21 | 1.94 | 1.37 |
| 2018 | 0.00 | 0.20 | -0.17 | 0.10 | -1.75 | 0.20 | -0.17 |
| 2019 | -0.15 | -0.85 | -1.64 | -1.05 | -4.10 | -0.85 | -1.64 |
| 2020 | -0.14 | 0.18 | -0.19 | -1.34 | -3.04 | 0.18 | -0.19 |
| 2021 | 0.26 | 0.35 | -0.16 | 1.77 | -1.00 | 0.35 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.07

- Top 1% of name-days: -157% of the gross P&L (11% of the absolute contributions); top 10 names: -140%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.15% against -0.13%).
- Against the market: long side 0.53% a year (Sharpe 0.11), short side -0.65% (Sharpe -0.14; positive = its names lagged the market); long share -407%. Raw: long 8.39%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | -0.10% | -0.06 | 0.40 |
| mid | 241% | -0.32% | -0.23 | 0.34 |
| high | -213% | 0.28% | 0.21 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIG@2004-01-02 | AIG | 0.148% | -111.0% | 2517 |
| TCB@2004-01-02 |  | 0.121% | -90.9% | 2390 |
| WBS@2004-01-02 | WBS | -0.120% | 89.8% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.113% | 84.9% | 1824 |
| HMN@2004-01-02 | HMN | -0.112% | 84.3% | 2517 |
| BPOP@2004-01-02 | BPOP | -0.099% | 74.0% | 2412 |
| AMG@2004-01-02 | AMG | 0.093% | -69.7% | 2517 |
| EWBC@2004-01-02 | EWBC | 0.091% | -68.5% | 2517 |
| RLGY@2012-10-11 | RLGY | 0.088% | -66.2% | 1384 |
| BANF@2004-01-05 | BANF | 0.088% | -66.2% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00732 | 92.6% | 0.6780% | -50.9% |  |
| 2020-04-09 | BANF@2004-01-05 | BANF | 0.05323 | 10.4% | 0.5546% | -41.7% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.01092 | 47.8% | -0.5222% | 39.2% |  |
| 2020-04-02 | BANF@2004-01-05 | BANF | 0.04164 | 9.6% | 0.3979% | -29.9% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | -0.00728 | -53.9% | 0.3925% | -29.5% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00769 | 50.4% | 0.3877% | -29.1% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00602 | 57.0% | 0.3430% | -25.8% |  |
| 2020-04-17 | BANF@2004-01-05 | BANF | 0.03222 | 10.5% | 0.3395% | -25.5% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00536 | -62.8% | -0.3364% | 25.3% |  |
| 2012-01-18 | UEPS@2005-08-03 | UEPS | -0.01015 | 32.7% | -0.3322% | 24.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.24

- Top 1% of name-days: 154% of the gross P&L (10% of the absolute contributions); top 10 names: -48%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.43% against -0.48%).
- Against the market: long side 0.36% a year (Sharpe 0.08), short side -0.84% (Sharpe -0.18; positive = its names lagged the market); long share -74%. Raw: long 8.24%, short -8.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | -0.45% | -0.32 | 0.40 |
| mid | 69% | -0.33% | -0.24 | 0.34 |
| high | -64% | 0.30% | 0.26 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | -0.150% | 31.4% | 1824 |
| CI@2004-01-02 | CI | 0.103% | -21.7% | 2517 |
| NITE@2004-01-02 | KCG | -0.082% | 17.2% | 170 |
| BOKF@2004-01-02 | BOKF | 0.079% | -16.5% | 2517 |
| COF@2004-01-02 | COF | 0.077% | -16.1% | 2517 |
| MOH@2004-01-02 | MOH | 0.067% | -14.1% | 2517 |
| WLP@2004-01-02 | ANTM | 0.067% | -14.0% | 2517 |
| WSH@2004-01-02 | WLTW | 0.067% | -14.0% | 2517 |
| PFS@2004-01-02 | PFS | -0.065% | 13.7% | 2517 |
| AMG@2004-01-02 | AMG | 0.065% | -13.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00675 | 92.6% | 0.6254% | -13.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00484 | -87.3% | -0.4227% | 8.9% | yes |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00713 | 50.4% | 0.3596% | -7.5% |  |
| 2012-01-18 | UEPS@2005-08-03 | UEPS | 0.01006 | 32.7% | 0.3294% | -6.9% |  |
| 2016-11-08 | LEAF@2013-10-16 | OMF | 0.00839 | -38.7% | -0.3249% | 6.8% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.00897 | -34.7% | -0.3112% | 6.5% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.00510 | 57.0% | -0.2903% | 6.1% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00460 | -62.8% | -0.2889% | 6.1% |  |
| 2016-10-04 | ENH@2004-01-02 | ENH | 0.00804 | 35.3% | 0.2834% | -5.9% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | -0.00494 | -53.9% | 0.2660% | -5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.02 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **74,517**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
