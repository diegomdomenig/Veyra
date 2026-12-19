# r2_ps2_rev_three_leg__id5_1530_ctrl

Control: the old rev_id_5d at 15:30, minus ln(last_1530/open) of t plus the open-to-close log returns of t-1 .. t-4.

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.58 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.96 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 13% / -3% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.60 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.38 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 17.7% |
| cost-model cost a year | 6.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.73% / 1.47% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.70 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.90 | 0.60 |
| residual Sharpe after momentum and reversal | 0.58 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.70 |
| rank IC x 100 | 0.26 | 0.30 |
| IC t-stat | 1.60 | 1.56 |
| P&L t-stat, gross, unsmoothed | 2.38 | 1.77 |
| Sharpe, gross, best-net half-life | 0.88 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.12 |
| best-net half-life | 10 | 10 |
| style R² | 0.61 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.95 | **0.58** | 0.01 | 0.93 | 0.87 |
| unsmoothed (h0) | 0.90 | 0.42 | 0.03 | 0.85 | 0.74 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.36 | 0.08 | -0.11 | 0.07 | 0.27 | -0.15 | -0.69 | -0.01 | -0.26 | 0.10 | 0.22 | 0.12 | 0.15 | 0.02 | 0.61 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.23 | 0.90 | -4.52% | 7.59% | 60.2% |
| 2 | -0.25 | 0.95 | -0.91% | 4.17% | 33.1% |
| 5 | 0.06 | 0.94 | 0.24% | 2.97% | 23.6% |
| 10 | 0.20 | 0.88 | 0.72% | 2.23% | 17.7% |
| 20 | 0.13 | 0.64 | 0.47% | 1.66% | 13.2% |
| 40 | -0.04 | 0.34 | -0.17% | 1.26% | 10.0% |
| 60 | -0.13 | 0.20 | -0.54% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | -0.04 | 0.07 | 0.03 | 0.02 | -0.08 | -0.12 | -0.08 | -0.04 | 0.04 | 0.14 | 0.10 | 0.08 | -0.01 | -0.04 | -0.05 | 0.02 | -0.12 | -0.14 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 1.52 | -0.89 | 2.06 | -2.41 | 1.87 | 0.80 |
| 2013 | 0.57 | 2.86 | -0.10 | 2.81 | -2.49 | 1.07 | -0.38 |
| 2014 | 0.09 | 0.12 | -1.55 | 0.11 | -3.09 | -0.51 | -1.32 |
| 2015 | 0.52 | 0.87 | -0.80 | 1.50 | -1.60 | 0.00 | -0.85 |
| 2016 | -0.12 | -0.00 | -1.65 | 0.31 | -2.68 | 0.90 | 0.02 |
| 2017 | 0.43 | 1.45 | -0.81 | 0.81 | -3.20 | 1.46 | 0.26 |
| 2018 | 0.32 | 0.91 | -1.18 | 1.50 | -2.35 | -0.25 | -1.29 |
| 2019 | -0.33 | -0.24 | -2.01 | -0.97 | -4.22 | 1.45 | 0.46 |
| 2020 | 0.79 | 1.85 | 1.32 | 1.84 | 0.90 | 1.47 | 1.15 |
| 2021 | 0.15 | 1.16 | 0.22 | 0.52 | -1.17 | 1.58 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.95

- Top 1% of name-days: 68% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 3.46% against 3.51%).
- Against the market: long side 1.75% a year (Sharpe 0.82), short side 1.76% (Sharpe 0.94; positive = its names lagged the market); long share 50%. Raw: long 9.62%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.04% | 0.72 | 0.34 |
| mid | 44% | 1.53% | 1.03 | 0.34 |
| high | 27% | 0.94% | 0.63 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.050% | -1.4% | 1340 |
| ICPT@2012-10-11 | ICPT | -0.048% | -1.4% | 2014 |
| INSM@2004-01-02 | INSM | 0.040% | 1.1% | 2055 |
| STRP@2013-08-01 |  | -0.040% | -1.1% | 565 |
| X@2004-01-02 | X | -0.035% | -1.0% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.035% | -1.0% | 2517 |
| INHX@2004-06-04 |  | 0.034% | 1.0% | 33 |
| SGMS@2004-01-02 | SGMS | -0.033% | -0.9% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.032% | 0.9% | 1491 |
| GLUU@2007-03-22 |  | 0.031% | 0.9% | 880 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00140 | 281.1% | -0.3928% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00236 | 140.1% | 0.3302% | 0.9% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00303 | 78.6% | -0.2381% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00133 | 170.8% | 0.2269% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00182 | 109.7% | 0.1998% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00162 | 119.6% | 0.1943% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00131 | 145.0% | 0.1895% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00061 | 295.4% | 0.1812% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00070 | 230.9% | 0.1616% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00158 | 95.1% | -0.1503% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: 55% of the gross P&L (13% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.26% against 3.32%).
- Against the market: long side 1.51% a year (Sharpe 0.70), short side 1.81% (Sharpe 0.96; positive = its names lagged the market); long share 45%. Raw: long 9.39%, short -6.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.59% | 1.09 | 0.35 |
| mid | 36% | 1.21% | 0.80 | 0.34 |
| high | 16% | 0.53% | 0.38 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.047% | -1.4% | 2013 |
| CWEI@2004-01-02 |  | -0.046% | -1.4% | 1336 |
| GME@2004-01-02 | GME | -0.043% | -1.3% | 2285 |
| STRP@2013-08-01 |  | -0.040% | -1.2% | 564 |
| INSM@2004-01-02 | INSM | 0.037% | 1.1% | 2054 |
| AVAN@2008-04-07 | CLDX | -0.037% | -1.1% | 921 |
| X@2004-01-02 | X | -0.035% | -1.1% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.035% | -1.1% | 985 |
| ZAGG@2009-11-10 | ZAGG | 0.035% | 1.0% | 1087 |
| RAD@2004-01-02 | RAD | -0.034% | -1.0% | 1488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00101 | 295.4% | 0.2985% | 0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00095 | 281.1% | -0.2669% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00166 | 140.1% | 0.2328% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00177 | 119.6% | 0.2117% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00108 | 193.5% | 0.2099% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00179 | 109.7% | 0.1964% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00120 | 145.0% | 0.1735% | 0.5% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00215 | 78.6% | -0.1695% | -0.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00160 | -85.4% | 0.1369% | 0.4% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00139 | 96.0% | -0.1331% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.19 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **77,576**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
