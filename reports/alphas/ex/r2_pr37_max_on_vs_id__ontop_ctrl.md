# r2_pr37_max_on_vs_id__ontop_ctrl

Control: minus the mean of the 5 largest overnight returns, unscaled.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.18 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.17 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 165% / 13% / -107% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.43 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / 0.15% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.34.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | -0.16 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | -0.16 |
| residual Sharpe after momentum and reversal | 0.18 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | -0.09 |
| rank IC x 100 | 0.13 | 0.55 |
| IC t-stat | 1.43 | 2.49 |
| P&L t-stat, gross, unsmoothed | 0.40 | -0.54 |
| Sharpe, gross, best-net half-life | -0.05 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.90 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.13 | **0.18** | -0.05 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.12 | 0.13 | -0.04 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.16 | -0.13 | -0.02 | 0.04 | -0.03 | -0.31 | 0.09 | -0.00 | -0.03 | 0.09 | -0.07 | -0.03 | -0.03 | -0.02 | 0.20 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | 0.12 | -2.36% | 2.32% | 18.4% |
| 2 | -0.78 | 0.13 | -1.40% | 1.38% | 11.0% |
| 5 | -0.60 | 0.12 | -1.11% | 1.08% | 8.6% |
| 10 | -0.53 | 0.05 | -1.01% | 0.87% | 6.9% |
| 20 | -0.50 | -0.04 | -1.00% | 0.67% | 5.3% |
| 40 | -0.43 | -0.06 | -0.91% | 0.52% | 4.2% |
| 60 | -0.39 | -0.05 | -0.83% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.10 | 0.11 | 0.11 | 0.12 | 0.12 | 0.15 | 0.14 | 0.10 | 0.11 | 0.10 | 0.09 | 0.06 | 0.05 | 0.05 | 0.06 | 0.02 | 0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 0.76 | -0.44 | 0.65 | -1.26 | 0.95 | 0.54 |
| 2013 | 0.03 | -1.01 | -2.57 | -1.08 | -3.55 | 0.52 | -0.00 |
| 2014 | 0.43 | 1.37 | -0.07 | 1.23 | -1.12 | 1.53 | 1.12 |
| 2015 | 0.05 | -0.09 | -1.28 | -0.23 | -2.17 | -0.36 | -0.73 |
| 2016 | -0.06 | 0.48 | -0.74 | 0.39 | -1.59 | 1.12 | 0.71 |
| 2017 | -0.00 | -0.51 | -1.81 | -0.56 | -2.67 | -0.80 | -1.19 |
| 2018 | 0.37 | 2.20 | 1.07 | 2.07 | 0.22 | 2.06 | 1.71 |
| 2019 | -0.28 | -0.86 | -1.96 | -1.16 | -2.90 | -0.76 | -1.14 |
| 2020 | 0.72 | 0.47 | -0.00 | 0.84 | 0.10 | -0.95 | -1.18 |
| 2021 | -0.36 | -1.06 | -1.71 | -1.07 | -2.13 | -1.86 | -2.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.13

- Top 1% of name-days: 165% of the gross P&L (13% of the absolute contributions); top 10 names: -107%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.30% against 0.24%).
- Against the market: long side 0.15% a year (Sharpe 0.11), short side 0.14% (Sharpe 0.14; positive = its names lagged the market); long share 52%. Raw: long 7.98%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.04% | -0.04 | 0.34 |
| mid | 51% | 0.12% | 0.13 | 0.34 |
| high | 66% | 0.16% | 0.15 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.050% | 21.1% | 2473 |
| MRNA@2018-12-07 | MRNA | -0.046% | -19.5% | 525 |
| NVAX@2004-01-02 | NVAX | -0.037% | -15.7% | 985 |
| LOGI@2004-01-02 | LOGI | -0.036% | -15.2% | 2517 |
| PTLA@2013-05-22 |  | -0.033% | -14.1% | 1442 |
| IPOA@2017-09-29 | SPCE | -0.031% | -13.2% | 545 |
| PCG@2004-01-02 | PCG | -0.031% | -13.0% | 2517 |
| WATT@2014-03-28 | WATT | -0.031% | -13.0% | 669 |
| ANGI@2011-11-17 | ANGI | -0.029% | -12.4% | 2034 |
| GNRC@2010-02-11 | GNRC | -0.028% | -12.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00077 | 295.4% | 0.2272% | 9.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1967% | -8.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00119 | 130.0% | -0.1550% | -6.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00080 | 171.6% | -0.1366% | -5.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00150 | 87.0% | 0.1307% | 5.5% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00163 | 72.9% | 0.1186% | 5.0% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.00294 | 39.7% | 0.1169% | 4.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1158% | 4.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00116 | 98.0% | 0.1141% | 4.8% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00154 | -73.5% | -0.1133% | -4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: 118% of the gross P&L (12% of the absolute contributions); top 10 names: -117%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.30% against 0.22%).
- Against the market: long side 0.18% a year (Sharpe 0.14), short side 0.08% (Sharpe 0.08; positive = its names lagged the market); long share 70%. Raw: long 8.02%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.06% | -0.06 | 0.34 |
| mid | 44% | 0.09% | 0.10 | 0.34 |
| high | 84% | 0.18% | 0.18 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.047% | 21.6% | 2469 |
| MRNA@2018-12-07 | MRNA | -0.044% | -20.3% | 525 |
| PCG@2004-01-02 | PCG | -0.043% | -19.6% | 2517 |
| LOGI@2004-01-02 | LOGI | -0.037% | -16.8% | 2517 |
| ANGI@2011-11-17 | ANGI | -0.033% | -15.0% | 2034 |
| PTLA@2013-05-22 |  | -0.032% | -14.6% | 1438 |
| IPOA@2017-09-29 | SPCE | -0.031% | -14.3% | 545 |
| GNRC@2010-02-11 | GNRC | -0.028% | -12.9% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.028% | -12.8% | 1471 |
| CTMX@2015-10-08 | CTMX | -0.028% | -12.8% | 946 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1883% | -8.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00063 | 295.4% | 0.1870% | 8.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00120 | 130.0% | -0.1565% | -7.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00164 | 87.0% | 0.1431% | 6.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00112 | 112.4% | -0.1264% | -5.8% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.00210 | 60.2% | 0.1262% | 5.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00144 | -87.3% | -0.1258% | -5.8% | yes |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.00308 | 39.7% | 0.1226% | 5.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00071 | 171.6% | -0.1210% | -5.6% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.00228 | 52.8% | 0.1205% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.02 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **19,728**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
