# r2_fs90_fourteen_week_quarter__ant_vsrel

Anticipation leg alone, ranked only among names with an expected release in the same window (other expected releasers 0); names outside NaN.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.82 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.73 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 139% / 57% / 84% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -0.81 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0750 / 1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.63 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 4.44% |
| daily turnover | 7.4% |
| cost-model cost a year | 7.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 5.55% / 0.04% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.67 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.63 | 0.51 |
| residual Sharpe after momentum and reversal | 0.82 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.68 |
| rank IC x 100 | -0.12 | -0.20 |
| IC t-stat | -0.81 | -1.59 |
| P&L t-stat, gross, unsmoothed | 1.95 | 1.60 |
| Sharpe, gross, best-net half-life | 0.73 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.60 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.73 | **0.82** | -0.04 | -0.18 | 0.01 |
| unsmoothed (h0) | 0.63 | 0.62 | 0.04 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.04 | -0.02 | 0.04 | -0.01 | -0.01 | -0.02 | 0.09 | 0.01 | -0.02 | 0.02 | -0.04 | -0.01 | -0.05 | -0.04 | 0.02 | 0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 0.63 | 3.62% | 1.95% | 15.5% |
| 2 | 0.49 | 0.65 | 4.44% | 1.39% | 11.1% |
| 5 | 0.53 | 0.69 | 4.36% | 1.12% | 8.9% |
| 10 | 0.59 | 0.73 | 4.44% | 0.94% | 7.4% |
| 20 | 0.23 | 0.36 | 1.51% | 0.72% | 5.7% |
| 40 | -0.22 | -0.09 | -1.32% | 0.57% | 4.5% |
| 60 | -0.33 | -0.17 | -1.46% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.18 | -0.18 | -0.15 | -0.03 | -0.02 | -0.12 | -0.09 | -0.06 | 0.01 | -0.02 | -0.21 | -0.20 | -0.21 | -0.17 | -0.12 | -0.19 | -0.26 | -0.21 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | 0.85 | 0.62 | 1.04 | 0.64 | 0.85 | 0.62 |
| 2013 | -0.05 | -1.16 | -1.44 | -0.27 | -0.69 | -1.16 | -1.44 |
| 2014 | 0.26 | 1.28 | 1.09 | 1.22 | 0.94 | 1.28 | 1.09 |
| 2015 | 0.74 | 1.13 | 0.95 | 1.07 | 0.74 | 1.13 | 0.95 |
| 2016 | -0.95 | 1.71 | 1.56 | 0.85 | 0.65 | 1.71 | 1.56 |
| 2017 | -0.72 | 1.41 | 1.23 | 0.08 | -0.24 | 1.41 | 1.23 |
| 2018 | 0.46 | 0.04 | -0.08 | -0.55 | -0.79 | 0.04 | -0.08 |
| 2019 | -0.17 | -0.13 | -0.22 | 1.19 | 1.03 | -0.13 | -0.22 |
| 2020 | 0.85 | 1.71 | 1.59 | 1.57 | 1.43 | 1.71 | 1.59 |
| 2021 | -1.29 | 0.50 | 0.38 | -0.45 | -0.66 | 0.50 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.73

- Top 1% of name-days: 139% of the gross P&L (57% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 5.54% against 5.54%).
- Against the market: long side 5.55% a year (Sharpe 0.75), short side 0.04% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 12.06%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 4.23% | 0.76 | 0.21 |
| mid | -7% | -0.38% | -0.08 | 0.20 |
| high | 30% | 1.68% | 0.50 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SKY@2004-01-02 | SKY | 1.098% | 19.8% | 207 |
| DLTH@2015-11-20 | DLTH | -0.631% | -11.4% | 134 |
| SONO@2018-08-02 | SONO | 0.610% | 11.0% | 250 |
| DENN@2005-05-10 | DENN | 0.594% | 10.7% | 720 |
| DIS@2004-01-02 | DIS | 0.560% | 10.1% | 739 |
| WGO@2004-01-02 | WGO | 0.551% | 9.9% | 591 |
| KORS@2011-12-15 | CPRI | 0.498% | 9.0% | 687 |
| JJSF@2004-01-02 | JJSF | 0.469% | 8.5% | 907 |
| GMCR@2004-01-02 | GMCR | 0.465% | 8.4% | 502 |
| RECN@2004-01-02 | RGP | 0.452% | 8.2% | 893 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.41578 | 18.9% | 7.8446% | 14.2% |  |
| 2019-04-05 | DLTH@2015-11-20 | DLTH | 0.24827 | -25.2% | -6.2647% | -11.3% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.20584 | 25.7% | 5.2881% | 9.6% |  |
| 2016-08-11 | EAT@2004-01-02 | EAT | 0.36707 | 12.2% | 4.4936% | 8.1% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.14925 | 29.8% | 4.4539% | 8.1% |  |
| 2012-08-03 | SYNA@2004-01-02 | SYNA | 0.37092 | 10.2% | 3.7763% | 6.8% |  |
| 2014-07-18 | RECN@2004-01-02 | RECN | 0.20715 | 15.3% | 3.1723% | 5.7% |  |
| 2019-10-23 | WGO@2004-01-02 | WGO | 0.19731 | 15.2% | 3.0007% | 5.4% |  |
| 2021-08-19 | RRGB@2004-01-02 | RRGB | -0.17131 | -16.4% | 2.8098% | 5.1% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.08691 | -29.9% | -2.6010% | -4.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: 132% of the gross P&L (55% of the absolute contributions); top 10 names: 78%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 5.57% against 5.65%).
- Against the market: long side 6.83% a year (Sharpe 0.77), short side -1.19% (Sharpe -0.22; positive = its names lagged the market); long share 121%. Raw: long 10.11%, short -4.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 2.62% | 0.36 | 0.11 |
| mid | 32% | 1.82% | 0.26 | 0.10 |
| high | 21% | 1.21% | 0.31 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SONO@2018-08-02 | SONO | 1.063% | 18.8% | 38 |
| SKY@2004-01-02 | SKY | 1.017% | 18.0% | 32 |
| TFM@2010-11-05 | TFM | 0.734% | 13.0% | 94 |
| WGO@2004-01-02 | WGO | 0.701% | 12.4% | 110 |
| DBRN@2004-01-02 | ASNA | -0.678% | -12.0% | 169 |
| SCS@2004-01-02 | SCS | -0.626% | -11.1% | 138 |
| DRI@2004-01-02 | DRI | 0.610% | 10.8% | 135 |
| PPO@2007-06-28 | PPO | 0.529% | 9.4% | 79 |
| MLHR@2004-01-02 | MLKN | 0.528% | 9.3% | 160 |
| SMTC@2004-01-02 | SMTC | 0.528% | 9.3% | 211 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-18 | SCS@2004-01-02 | SCS | 0.43608 | -23.2% | -10.1021% | -17.9% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.30872 | 29.8% | 9.2129% | 16.3% |  |
| 2020-03-19 | SCS@2004-01-02 | SCS | 0.42492 | 19.5% | 8.2896% | 14.7% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.41183 | 18.9% | 7.7700% | 13.8% |  |
| 2016-03-14 | TFM@2010-11-05 | TFM | 0.29679 | 23.5% | 6.9870% | 12.4% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.22407 | -29.9% | -6.7055% | -11.9% |  |
| 2020-03-19 | MLHR@2004-01-02 | MLHR | -0.42492 | 15.7% | -6.6753% | -11.8% |  |
| 2020-03-17 | MLHR@2004-01-02 | MLHR | -0.38651 | -14.5% | 5.6123% | 9.9% |  |
| 2020-03-16 | SCS@2004-01-02 | SCS | 0.33574 | -16.0% | -5.3871% | -9.5% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.19500 | 25.7% | 5.0097% | 8.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.37 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **62,358**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
