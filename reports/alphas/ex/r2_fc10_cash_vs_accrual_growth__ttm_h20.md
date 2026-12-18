# r2_fc10_cash_vs_accrual_growth__ttm_h20

__ttm held 20 sessions from the 10-Q (short hold).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.23** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.19 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.35 / 1.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 22% / 18% |
| rank IC (1 session ahead), mean | 0.0095 |
| IC information ratio, annualised | 2.06 |
| IC t-stat (Newey-West, 10 lags) | 6.32 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0092 / 6.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.47 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -3.83 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 23.6% |
| cost-model cost a year | 14.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.71% / 1.62% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.32.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 1.07 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.13 | 1.00 |
| residual Sharpe after momentum and reversal | 1.19 | 1.08 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 1.18 |
| rank IC x 100 | 0.95 | 0.90 |
| IC t-stat | 6.32 | 5.72 |
| P&L t-stat, gross, unsmoothed | 3.47 | 3.13 |
| Sharpe, gross, best-net half-life | 1.23 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.06 |
| best-net half-life | 2 | 60 |
| style R² | 0.06 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.23 | **1.19** | 0.12 | -0.01 | 0.04 |
| unsmoothed (h0) | 1.13 | 1.09 | 0.13 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.09 | -0.05 | -0.01 | -0.01 | 0.18 | 0.04 | 0.06 | 0.05 | -0.10 | -0.14 | -0.10 | -0.07 | 0.14 | 0.06 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 1.13 | -0.44% | 3.55% | 28.2% |
| 2 | 0.04 | 1.23 | 0.11% | 2.97% | 23.6% |
| 5 | -0.18 | 1.07 | -0.41% | 2.59% | 20.6% |
| 10 | -0.57 | 0.60 | -1.07% | 1.94% | 15.4% |
| 20 | 0.03 | 0.84 | 0.04% | 0.95% | 7.6% |
| 40 | -0.07 | 0.30 | -0.11% | 0.34% | 2.7% |
| 60 | 0.01 | 0.35 | 0.02% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.95 | 0.75 | 0.61 | 0.60 | 0.68 | 0.68 | 0.67 | 0.68 | 0.70 | 0.57 | 0.60 | 0.56 | 0.52 | 0.52 | 0.47 | 0.45 | 0.54 | 0.51 | 0.44 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.08 | 1.70 | 0.36 | 1.86 | 0.36 | 1.70 | 0.36 |
| 2013 | 1.02 | 1.61 | 0.02 | 1.93 | 0.39 | 1.61 | 0.02 |
| 2014 | 0.74 | 1.01 | -0.46 | 0.17 | -1.31 | 1.01 | -0.46 |
| 2015 | 0.55 | -0.28 | -1.64 | 0.13 | -1.31 | -0.28 | -1.64 |
| 2016 | 0.40 | 0.50 | -0.85 | -0.46 | -1.80 | 0.50 | -0.85 |
| 2017 | 1.74 | 2.79 | 1.41 | 3.13 | 1.72 | 2.79 | 1.41 |
| 2018 | 1.49 | 2.19 | 0.96 | 2.17 | 0.85 | 2.19 | 0.96 |
| 2019 | 0.85 | 0.12 | -1.30 | 0.59 | -0.88 | 0.12 | -1.30 |
| 2020 | 0.18 | -0.27 | -1.17 | -0.60 | -1.58 | -0.27 | -1.17 |
| 2021 | 1.42 | 3.02 | 2.17 | 2.73 | 1.76 | 3.02 | 2.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.23

- Top 1% of name-days: 18% of the gross P&L (22% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 3.46% against 3.33%).
- Against the market: long side 1.71% a year (Sharpe 0.62), short side 1.62% (Sharpe 0.64; positive = its names lagged the market); long share 51%. Raw: long 9.59%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.17% | 0.62 | 0.32 |
| mid | 33% | 1.12% | 0.70 | 0.33 |
| high | 31% | 1.05% | 0.66 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DOMO@2018-06-29 | DOMO | 0.159% | 4.8% | 229 |
| JCP@2004-01-02 | JCP | 0.155% | 4.7% | 514 |
| NAV@2004-01-02 |  | 0.139% | 4.2% | 930 |
| ATU@2004-01-02 | EPAC | 0.129% | 3.9% | 964 |
| THO@2004-01-02 | THO | 0.122% | 3.7% | 953 |
| APOL@2004-01-02 |  | 0.119% | 3.6% | 502 |
| PLUG@2004-01-02 | PLUG | -0.108% | -3.3% | 165 |
| RAD@2004-01-02 | RAD | -0.108% | -3.2% | 504 |
| BLNK@2018-02-14 | BLNK | 0.105% | 3.1% | 132 |
| RECN@2004-01-02 | RGP | -0.100% | -3.0% | 888 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.02924 | 72.5% | 2.1210% | 6.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01216 | 81.1% | -0.9856% | -3.0% |  |
| 2017-07-20 | SHLM@2004-01-02 | SHLM | 0.05058 | -16.7% | -0.8458% | -2.5% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.05046 | 14.1% | -0.7095% | -2.1% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | 0.01932 | 30.3% | 0.5849% | 1.8% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.01336 | 42.9% | 0.5734% | 1.7% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | -0.02410 | 22.9% | -0.5528% | -1.7% |  |
| 2021-01-28 | CVM@2004-01-02 | CVM | 0.02386 | -22.4% | -0.5345% | -1.6% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00897 | 57.4% | -0.5146% | -1.5% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.01789 | 27.1% | 0.4846% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.13

- Top 1% of name-days: 17% of the gross P&L (23% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 3.50% against 3.36%).
- Against the market: long side 1.94% a year (Sharpe 0.64), short side 1.40% (Sharpe 0.50; positive = its names lagged the market); long share 58%. Raw: long 9.82%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.24% | 0.61 | 0.32 |
| mid | 31% | 1.04% | 0.57 | 0.32 |
| high | 32% | 1.08% | 0.62 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RAD@2004-01-02 | RAD | -0.194% | -5.8% | 401 |
| CAMP@2004-01-02 | CAMP | -0.191% | -5.7% | 500 |
| CMC@2004-01-02 | CMC | -0.172% | -5.1% | 649 |
| APOL@2004-01-02 |  | 0.170% | 5.1% | 404 |
| THO@2004-01-02 | THO | 0.167% | 5.0% | 794 |
| CVM@2004-01-02 | CVM | 0.159% | 4.7% | 172 |
| DOMO@2018-06-29 | DOMO | 0.155% | 4.6% | 193 |
| JOYG@2004-01-02 | JOY | -0.150% | -4.5% | 436 |
| ADXS@2013-10-17 | ADXS | -0.146% | -4.4% | 214 |
| PLUG@2004-01-02 | PLUG | -0.134% | -4.0% | 140 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.03120 | 72.5% | 2.2627% | 6.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01535 | 81.1% | -1.2444% | -3.7% |  |
| 2017-07-20 | SHLM@2004-01-02 | SHLM | 0.05871 | -16.7% | -0.9816% | -2.9% |  |
| 2015-10-09 | SMCI@2007-03-29 | SMCI | -0.05771 | -15.5% | 0.8923% | 2.7% |  |
| 2013-10-09 | MW@2004-01-02 | MW | 0.02880 | 27.8% | 0.8000% | 2.4% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.05062 | 14.1% | -0.7117% | -2.1% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.02517 | 27.1% | 0.6819% | 2.0% |  |
| 2021-01-28 | PETS@2004-01-23 | PETS | -0.02448 | -26.4% | 0.6455% | 1.9% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.01460 | 42.6% | -0.6221% | -1.9% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.02347 | 24.8% | 0.5824% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.14 | 0.86 | 0.80 |

## Trials

Trials in this window, every evaluation counted: **49,786**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
