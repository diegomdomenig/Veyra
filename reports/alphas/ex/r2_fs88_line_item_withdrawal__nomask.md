# r2_fs88_line_item_withdrawal__nomask

As the main score without the adoption mask.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.21** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.31 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.21 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -691% / 27% / -170% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.62 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / 0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | -0.09 |
| residual Sharpe after momentum and reversal | 0.31 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.23 |
| rank IC x 100 | 0.10 | -0.17 |
| IC t-stat | 0.62 | -1.11 |
| P&L t-stat, gross, unsmoothed | -0.20 | -0.28 |
| Sharpe, gross, best-net half-life | 0.21 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.21 | **0.31** | 0.02 | -0.08 | 0.02 |
| unsmoothed (h0) | -0.06 | 0.00 | 0.02 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | 0.01 | 0.02 | 0.03 | -0.08 | -0.01 | 0.04 | 0.17 | 0.09 | 0.04 | -0.03 | -0.08 | -0.09 | -0.04 | 0.01 | 0.06 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.06 | -0.91% | 0.54% | 4.3% |
| 2 | -0.36 | -0.07 | -0.83% | 0.43% | 3.4% |
| 5 | -0.33 | -0.06 | -0.74% | 0.39% | 3.1% |
| 10 | -0.30 | -0.03 | -0.66% | 0.36% | 2.8% |
| 20 | -0.21 | 0.06 | -0.44% | 0.33% | 2.6% |
| 40 | -0.11 | 0.15 | -0.23% | 0.30% | 2.3% |
| 60 | -0.06 | 0.21 | -0.11% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.14 | 0.14 | 0.13 | 0.15 | 0.12 | 0.12 | 0.15 | 0.13 | 0.12 | 0.12 | 0.13 | 0.13 | 0.12 | 0.12 | 0.09 | 0.08 | 0.06 | 0.09 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.96 | 0.13 | -0.04 | -0.02 | -0.23 | 0.13 | -0.04 |
| 2013 | 0.15 | 1.02 | 0.83 | 0.67 | 0.36 | 1.02 | 0.83 |
| 2014 | 0.65 | -1.03 | -1.28 | -1.02 | -1.42 | -1.03 | -1.28 |
| 2015 | -0.54 | 1.67 | 1.37 | 1.13 | 0.85 | 1.67 | 1.37 |
| 2016 | -0.56 | -0.95 | -1.22 | -1.23 | -1.56 | -0.95 | -1.22 |
| 2017 | 0.99 | 0.39 | 0.12 | -0.12 | -0.47 | 0.39 | 0.12 |
| 2018 | 0.39 | 0.48 | 0.13 | -0.90 | -1.28 | 0.48 | 0.13 |
| 2019 | 0.34 | -0.17 | -0.57 | 0.85 | 0.36 | -0.17 | -0.57 |
| 2020 | 0.70 | 0.26 | 0.00 | -0.71 | -1.04 | 0.26 | 0.00 |
| 2021 | -0.70 | -0.01 | -0.34 | 0.83 | 0.46 | -0.01 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.21

- Top 1% of name-days: -691% of the gross P&L (27% of the absolute contributions); top 10 names: -170%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.41% against 0.41%).
- Against the market: long side 0.02% a year (Sharpe 0.02), short side 0.39% (Sharpe 0.19; positive = its names lagged the market); long share 5%. Raw: long 7.68%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | -0.07% | -0.06 | 0.26 |
| mid | 131% | 0.53% | 0.39 | 0.30 |
| high | -13% | -0.05% | -0.05 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNXLD@2010-12-10 | UNXL | 0.257% | 63.3% | 381 |
| SGMS@2004-01-02 | SGMS | -0.190% | -46.8% | 2375 |
| GOOG@2004-08-19 | GOOG | -0.175% | -43.3% | 841 |
| YHOO@2004-01-02 | AABA | -0.166% | -41.1% | 1285 |
| ITT@2004-01-02 | ITT | -0.129% | -31.9% | 2375 |
| WFR@2004-01-02 | SUNE | 0.120% | 29.6% | 671 |
| ICUI@2004-01-02 | ICUI | -0.104% | -25.5% | 2375 |
| SWKS@2004-01-02 | SWKS | -0.102% | -25.2% | 2375 |
| OMI@2004-01-02 | OMI | -0.099% | -24.5% | 2225 |
| SKS@2004-01-02 |  | -0.098% | -24.2% | 340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.03303 | -26.0% | 0.8585% | 21.2% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.03134 | -23.1% | 0.7241% | 17.9% |  |
| 2013-07-08 | UNXLD@2010-12-10 | UNXL | -0.02975 | 16.1% | -0.4790% | -11.8% |  |
| 2012-08-03 | ITT@2004-01-02 | ITT | -0.04098 | 11.5% | -0.4711% | -11.6% |  |
| 2013-10-31 | CRR@2004-01-02 | CRR | -0.01645 | 28.3% | -0.4659% | -11.5% |  |
| 2013-01-31 | CBT@2004-01-02 | CBT | -0.03555 | -12.9% | 0.4576% | 11.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00520 | -87.3% | 0.4540% | 11.2% | yes |
| 2012-11-13 | AKS@2004-01-02 | AKS | -0.02449 | -17.6% | 0.4306% | 10.6% |  |
| 2013-05-08 | ICUI@2004-01-02 | ICUI | -0.03348 | 12.7% | -0.4236% | -10.5% |  |
| 2013-11-08 | UNXLD@2010-12-10 | UNXL | -0.02130 | -19.4% | 0.4130% | 10.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 3150% of the gross P&L (33% of the absolute contributions); top 10 names: 306%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.15% against -0.14%).
- Against the market: long side 0.23% a year (Sharpe 0.21), short side -0.36% (Sharpe -0.15; positive = its names lagged the market); long share -175%. Raw: long 7.71%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 366% | -0.52% | -0.34 | 0.25 |
| mid | -428% | 0.60% | 0.38 | 0.30 |
| high | 162% | -0.23% | -0.18 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | 0.182% | -129.3% | 671 |
| MRO@2004-01-02 | MRO | -0.158% | 112.2% | 2245 |
| SGMS@2004-01-02 | SGMS | -0.130% | 92.1% | 2308 |
| UNXLD@2010-12-10 | UNXL | 0.121% | -86.1% | 381 |
| GOOG@2004-08-19 | GOOG | -0.120% | 85.5% | 774 |
| INSP@2004-01-02 | BCOR | -0.118% | 84.0% | 2308 |
| FMI@2013-09-25 |  | -0.111% | 78.5% | 862 |
| FXCM@2010-12-02 | FXCM | 0.105% | -74.4% | 356 |
| SYNA@2004-01-02 | SYNA | -0.102% | 72.6% | 2308 |
| CBT@2004-01-02 | CBT | -0.100% | 71.0% | 2308 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01540 | -87.3% | 1.3451% | -95.6% | yes |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01536 | 45.6% | -0.7007% | 49.8% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.01578 | 41.7% | -0.6583% | 46.8% |  |
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.02364 | -26.0% | 0.6146% | -43.7% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.02370 | -23.1% | 0.5475% | -38.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00556 | 98.0% | -0.5449% | 38.7% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.01548 | 33.0% | -0.5114% | 36.4% |  |
| 2014-02-06 | AKAM@2004-01-02 | AKAM | -0.02386 | 20.6% | -0.4910% | 34.9% |  |
| 2012-08-03 | ITT@2004-01-02 | ITT | -0.04108 | 11.5% | -0.4722% | 33.6% |  |
| 2017-11-07 | KIND@2004-01-02 | KND | -0.01152 | 40.0% | -0.4607% | 32.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.19 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **48,386**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
