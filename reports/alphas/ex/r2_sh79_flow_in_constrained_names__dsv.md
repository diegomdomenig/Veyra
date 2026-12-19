# r2_sh79_flow_in_constrained_names__dsv

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; Z_63(dsv), SH26's directional short ratio net of retail facilitation, in place of a (catalogue variant).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -74% / 16% / -56% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -1.23 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 6.5% |
| cost-model cost a year | 2.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / -0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | 0.08 |
| residual Sharpe after momentum and reversal | 0.17 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.37 |
| rank IC x 100 | -0.07 | -0.07 |
| IC t-stat | -1.23 | -1.22 |
| P&L t-stat, gross, unsmoothed | 0.39 | 0.26 |
| Sharpe, gross, best-net half-life | 0.27 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.17** | 0.04 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.12 | 0.15 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.17 | -0.00 | 0.04 | -0.01 | 0.01 | 0.10 | -0.11 | 0.04 | 0.06 | -0.10 | -0.09 | -0.09 | -0.05 | 0.07 | 0.08 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.88 | 0.12 | -3.08% | 2.96% | 23.5% |
| 2 | -1.84 | 0.07 | -2.02% | 1.85% | 14.6% |
| 5 | -1.33 | 0.14 | -1.53% | 1.44% | 11.4% |
| 10 | -1.02 | 0.17 | -1.23% | 1.18% | 9.4% |
| 20 | -0.77 | 0.19 | -1.00% | 0.99% | 7.9% |
| 40 | -0.54 | 0.25 | -0.77% | 0.87% | 6.9% |
| 60 | -0.42 | 0.27 | -0.65% | 0.81% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.08 | -0.08 | -0.07 | -0.05 | -0.03 | -0.01 | 0.00 | 0.01 | 0.01 | -0.00 | -0.01 | 0.01 | 0.01 | 0.02 | 0.05 | 0.06 | 0.07 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.45 | -0.25 | -1.17 | -0.35 | -4.10 | -0.25 | -1.17 |
| 2013 | 0.22 | 0.50 | -0.35 | 0.95 | -3.31 | 0.50 | -0.35 |
| 2014 | 0.57 | 2.26 | 1.48 | 3.10 | -0.39 | 2.26 | 1.48 |
| 2015 | 0.28 | 0.27 | -0.58 | 1.19 | -1.91 | 0.27 | -0.58 |
| 2016 | -0.21 | -0.70 | -1.44 | -0.22 | -3.29 | -0.70 | -1.44 |
| 2017 | 0.07 | 0.22 | -0.64 | 0.67 | -2.75 | 0.22 | -0.64 |
| 2018 | -0.47 | 0.44 | -0.36 | -0.55 | -3.57 | 0.44 | -0.36 |
| 2019 | -0.33 | 0.21 | -0.50 | -2.04 | -4.85 | 0.21 | -0.50 |
| 2020 | -0.02 | 0.99 | 0.54 | 0.71 | -1.36 | 0.99 | 0.54 |
| 2021 | -0.35 | -1.13 | -1.67 | -1.67 | -4.22 | -1.13 | -1.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: -74% of the gross P&L (16% of the absolute contributions); top 10 names: -56%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.68% against 0.42%).
- Against the market: long side 0.77% a year (Sharpe 0.68), short side -0.34% (Sharpe -0.29; positive = its names lagged the market); long share 179%. Raw: long 8.62%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -64% | -0.27% | -0.28 | 0.33 |
| mid | 123% | 0.51% | 0.53 | 0.34 |
| high | 41% | 0.17% | 0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRTX@2013-07-15 | MRTX | -0.070% | -16.7% | 1034 |
| ZGNX@2010-11-23 | ZGNX | -0.063% | -15.0% | 1535 |
| AMC@2013-12-18 | AMC | -0.059% | -14.0% | 1379 |
| ACAD@2004-05-27 | ACAD | -0.054% | -12.9% | 2206 |
| NVAX@2004-01-02 | NVAX | 0.049% | 11.8% | 868 |
| NBR@2004-01-02 | NBR | 0.048% | 11.6% | 2039 |
| PBYI@2012-10-19 | PBYI | -0.045% | -10.8% | 1912 |
| CLR@2007-05-15 | CLR | -0.044% | -10.6% | 2517 |
| X@2004-01-02 | X | 0.041% | 9.9% | 2517 |
| MVIS@2004-01-02 | MVIS | -0.041% | -9.8% | 193 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00155 | 295.4% | -0.4579% | -11.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00393 | 95.2% | -0.3738% | -9.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00561 | 64.4% | -0.3614% | -8.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00314 | 95.9% | -0.3010% | -7.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00132 | 193.5% | -0.2560% | -6.1% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.00488 | 50.7% | -0.2476% | -5.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00136 | 171.6% | -0.2339% | -5.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00247 | 92.4% | -0.2282% | -5.5% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00248 | 86.9% | -0.2158% | -5.2% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.00439 | 47.1% | -0.2067% | -5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -59% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.34% against 0.13%).
- Against the market: long side 0.45% a year (Sharpe 0.64), short side -0.32% (Sharpe -0.41; positive = its names lagged the market); long share 356%. Raw: long 8.32%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -112% | -0.15% | -0.20 | 0.32 |
| mid | 134% | 0.18% | 0.25 | 0.34 |
| high | 77% | 0.10% | 0.17 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.052% | -39.3% | 1535 |
| YELL@2004-01-02 | YRCW | -0.043% | -32.4% | 1347 |
| HP@2004-01-02 | HP | 0.037% | 27.9% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.037% | 27.7% | 1975 |
| NVAX@2004-01-02 | NVAX | 0.033% | 24.8% | 861 |
| HEES@2006-01-31 | HEES | 0.031% | 23.1% | 2373 |
| SNTA@2007-02-06 | MDGL | -0.031% | -23.0% | 1195 |
| IPOA@2017-09-29 | SPCE | -0.030% | -22.3% | 506 |
| MGNX@2013-10-10 | MGNX | -0.029% | -21.5% | 1703 |
| AGIO@2013-07-24 | AGIO | 0.028% | 21.3% | 1829 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 230.9% | -0.2604% | -19.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00112 | 193.5% | -0.2176% | -16.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1592% | -12.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00105 | 146.0% | -0.1533% | -11.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00115 | 114.4% | 0.1317% | 9.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00104 | 119.6% | -0.1240% | -9.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00109 | 112.2% | -0.1219% | -9.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00085 | 130.0% | -0.1110% | -8.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00116 | 95.2% | -0.1104% | -8.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 130.4% | -0.1091% | -8.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | 0.05 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **81,601**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
