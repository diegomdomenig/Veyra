# r2_ea4_rev_surp_z__ed30

EA4 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): main score on records last edited within 30 days of the release.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.18 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -123% / 14% / -13% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 4.07 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / -0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.03 | 0.01 |
| residual Sharpe after momentum and reversal | 0.18 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.40 |
| rank IC x 100 | 0.31 | 0.32 |
| IC t-stat | 4.07 | 4.05 |
| P&L t-stat, gross, unsmoothed | 0.08 | 0.04 |
| Sharpe, gross, best-net half-life | 0.40 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.18** | 0.35 | 0.01 | 0.50 |
| unsmoothed (h0) | 0.03 | -0.16 | 0.24 | -0.02 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.18 | 0.04 | -0.05 | 0.08 | 0.65 | -0.02 | 0.38 | 0.10 | -0.36 | -0.33 | -0.26 | -0.26 | 0.39 | 0.54 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | 0.03 | -2.06% | 1.88% | 14.9% |
| 2 | -0.57 | 0.17 | -1.12% | 1.22% | 9.7% |
| 5 | -0.29 | 0.28 | -0.54% | 0.84% | 6.6% |
| 10 | -0.14 | 0.30 | -0.26% | 0.60% | 4.8% |
| 20 | -0.03 | 0.31 | -0.06% | 0.47% | 3.7% |
| 40 | 0.08 | 0.37 | 0.17% | 0.39% | 3.1% |
| 60 | 0.13 | 0.40 | 0.30% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.31 | 0.32 | 0.31 | 0.32 | 0.35 | 0.35 | 0.35 | 0.36 | 0.36 | 0.36 | 0.33 | 0.34 | 0.32 | 0.29 | 0.31 | 0.28 | 0.31 | 0.31 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -1.94 | -2.21 | -2.16 | -2.71 | -1.94 | -2.21 |
| 2013 | 0.15 | 0.62 | 0.27 | 0.48 | -0.47 | 0.62 | 0.27 |
| 2014 | 0.22 | 2.82 | 2.49 | 1.89 | 0.66 | 2.82 | 2.49 |
| 2015 | 0.47 | 1.05 | 0.76 | 0.50 | -0.56 | 1.05 | 0.76 |
| 2016 | 0.13 | -3.01 | -3.31 | -2.29 | -3.50 | -3.01 | -3.31 |
| 2017 | 0.41 | 2.06 | 1.74 | 0.37 | -0.91 | 2.06 | 1.74 |
| 2018 | 0.35 | 1.56 | 1.26 | -0.63 | -1.87 | 1.56 | 1.26 |
| 2019 | 0.32 | -0.82 | -1.11 | -0.30 | -1.35 | -0.82 | -1.11 |
| 2020 | 0.52 | 0.55 | 0.38 | 0.85 | 0.15 | 0.55 | 0.38 |
| 2021 | 0.46 | 1.05 | 0.79 | 0.54 | -0.63 | 1.05 | 0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -123% of the gross P&L (14% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.95% against 0.90%).
- Against the market: long side 0.96% a year (Sharpe 0.68), short side -0.08% (Sharpe -0.06; positive = its names lagged the market); long share 109%. Raw: long 8.42%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.14% | -0.13 | 0.35 |
| mid | 64% | 0.57% | 0.49 | 0.33 |
| high | 52% | 0.47% | 0.46 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.078% | -8.6% | 2218 |
| CY@2004-01-02 |  | 0.076% | 8.4% | 1958 |
| DOLE@2009-10-23 |  | -0.064% | -7.1% | 343 |
| NITE@2004-01-02 | KCG | 0.060% | 6.6% | 32 |
| BCRX@2004-01-02 | BCRX | -0.058% | -6.4% | 945 |
| BLNK@2018-02-14 | BLNK | -0.053% | -5.8% | 336 |
| EBIX@2004-01-02 | EBIX | -0.046% | -5.1% | 2365 |
| ARGN@2004-01-02 | THRM | 0.046% | 5.1% | 2368 |
| HUBS@2014-10-09 | HUBS | 0.044% | 4.9% | 1574 |
| ENDP@2004-01-02 | ENDP | -0.044% | -4.9% | 1797 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-20 | CNS@2004-08-13 | CNS | 0.17565 | -4.0% | -0.7079% | -7.8% |  |
| 2012-07-20 | CY@2004-01-02 | CY | -0.09103 | -6.7% | 0.6126% | 6.8% |  |
| 2012-07-20 | MLNX@2007-02-08 | MLNX | 0.09103 | -5.0% | -0.4517% | -5.0% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00678 | -62.8% | 0.4257% | 4.7% |  |
| 2012-07-25 | DOLE@2009-10-23 | DOLE | -0.04564 | 8.3% | -0.3807% | -4.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00374 | -92.8% | 0.3468% | 3.8% | yes |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.00578 | 57.0% | -0.3294% | -3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00192 | 170.8% | 0.3282% | 3.6% |  |
| 2012-07-26 | MLNX@2007-02-08 | MLNX | 0.03310 | 9.0% | 0.2969% | 3.3% |  |
| 2012-08-01 | NITE@2004-01-02 | KCG | -0.00897 | -32.8% | 0.2942% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: -1095% of the gross P&L (15% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.08% against 0.05%).
- Against the market: long side 0.92% a year (Sharpe 0.54), short side -0.88% (Sharpe -0.49; positive = its names lagged the market); long share 2480%. Raw: long 8.39%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 0.05% | 0.04 | 0.34 |
| mid | -616% | -0.34% | -0.26 | 0.33 |
| high | 616% | 0.34% | 0.31 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FINL@2004-01-02 | FINL | -0.089% | -162.9% | 763 |
| AMBA@2012-10-10 | AMBA | 0.082% | 149.8% | 1390 |
| AZZ@2004-01-02 | AZZ | -0.081% | -148.9% | 1308 |
| OXM@2004-01-02 | OXM | -0.070% | -128.0% | 1260 |
| RIMM@2004-01-02 | BB | 0.069% | 126.5% | 336 |
| BBBY@2004-01-02 | BBBY | -0.068% | -124.6% | 1001 |
| LE@2014-04-07 | LE | 0.067% | 122.2% | 1150 |
| KMX@2004-01-02 | KMX | 0.065% | 118.7% | 1139 |
| HOLI@2008-08-01 | HOLI | 0.062% | 114.1% | 1209 |
| CAE@2004-01-02 |  | -0.062% | -113.5% | 109 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-20 | CNS@2004-08-13 | CNS | 0.17565 | -4.0% | -0.7079% | -129.7% |  |
| 2012-07-20 | CY@2004-01-02 | CY | -0.09103 | -6.7% | 0.6126% | 112.2% |  |
| 2012-10-19 | PCYC@2004-01-02 | PCYC | -0.06445 | -9.0% | 0.5779% | 105.8% |  |
| 2012-10-22 | CAE@2004-01-02 | CASC | -0.02900 | 18.0% | -0.5206% | -95.4% |  |
| 2012-07-20 | MLNX@2007-02-08 | MLNX | 0.09103 | -5.0% | -0.4517% | -82.7% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.01081 | 40.2% | 0.4344% | 79.6% |  |
| 2012-07-25 | DOLE@2009-10-23 | DOLE | -0.04636 | 8.3% | -0.3867% | -70.8% |  |
| 2012-10-17 | PCYC@2004-01-02 | PCYC | -0.08106 | 4.8% | -0.3851% | -70.5% |  |
| 2013-07-16 | SHFL@2004-01-02 | SHFL | 0.01645 | 22.0% | 0.3614% | 66.2% |  |
| 2013-07-17 | AVAV@2007-01-23 | AVAV | 0.02438 | 14.1% | 0.3447% | 63.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.31 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **30,732**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
