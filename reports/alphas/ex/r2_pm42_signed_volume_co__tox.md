# r2_pm42_signed_volume_co__tox

Main with each month's turnover over the universe median turnover of that month.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.08 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -95% / 13% / 27% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.84 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 3.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.28 | 0.14 |
| residual Sharpe after momentum and reversal | -0.08 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.21 |
| rank IC x 100 | 0.60 | 0.68 |
| IC t-stat | 3.84 | 3.35 |
| P&L t-stat, gross, unsmoothed | 0.90 | 0.45 |
| Sharpe, gross, best-net half-life | 0.35 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.87 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **-0.08** | 0.82 | 0.02 | 0.91 |
| unsmoothed (h0) | 0.28 | -0.17 | 0.70 | -0.02 | 0.88 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.15 | 0.16 | 0.02 | -0.03 | -0.01 | 0.90 | -0.04 | 0.41 | 0.16 | -0.36 | -0.39 | -0.26 | -0.29 | 0.32 | 0.87 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.71 | 0.28 | -5.81% | 6.51% | 51.6% |
| 2 | -0.42 | 0.24 | -1.59% | 2.24% | 17.8% |
| 5 | -0.12 | 0.24 | -0.47% | 1.17% | 9.3% |
| 10 | 0.02 | 0.26 | 0.06% | 0.71% | 5.7% |
| 20 | 0.10 | 0.28 | 0.39% | 0.48% | 3.8% |
| 40 | 0.15 | 0.31 | 0.61% | 0.38% | 3.0% |
| 60 | 0.20 | 0.35 | 0.77% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.54 | 0.58 | 0.58 | 0.55 | 0.56 | 0.57 | 0.56 | 0.62 | 0.59 | 0.61 | 0.62 | 0.58 | 0.57 | 0.58 | 0.57 | 0.64 | 0.66 | 0.63 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.32 | 0.11 | -0.68 | -3.48 | 0.32 | 0.11 |
| 2013 | 0.22 | 0.46 | 0.20 | 0.04 | -3.52 | 0.46 | 0.20 |
| 2014 | 0.44 | -0.17 | -0.42 | 0.49 | -2.76 | -0.17 | -0.42 |
| 2015 | 1.51 | 1.42 | 1.29 | 1.13 | -0.53 | 1.42 | 1.29 |
| 2016 | -0.05 | -1.34 | -1.51 | -1.11 | -3.64 | -1.34 | -1.51 |
| 2017 | 0.88 | 0.99 | 0.81 | 1.37 | -0.95 | 0.99 | 0.81 |
| 2018 | 0.89 | 0.84 | 0.67 | 1.04 | -1.17 | 0.84 | 0.67 |
| 2019 | 0.20 | -0.75 | -0.90 | -0.67 | -2.78 | -0.75 | -0.90 |
| 2020 | 0.73 | 0.30 | 0.20 | -0.08 | -1.22 | 0.30 | 0.20 |
| 2021 | 1.07 | 1.36 | 1.21 | 1.28 | -0.70 | 1.36 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: -95% of the gross P&L (13% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.34% against 1.37%).
- Against the market: long side 1.23% a year (Sharpe 0.61), short side 0.15% (Sharpe 0.07; positive = its names lagged the market); long share 89%. Raw: long 9.09%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.22% | -0.17 | 0.31 |
| mid | 68% | 0.93% | 0.56 | 0.34 |
| high | 48% | 0.66% | 0.36 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.071% | 5.2% | 985 |
| ENPH@2012-03-30 | ENPH | 0.049% | 3.6% | 762 |
| NVDA@2004-01-02 | NVDA | 0.048% | 3.5% | 2517 |
| AMC@2013-12-18 | AMC | -0.047% | -3.4% | 1264 |
| GME@2004-01-02 | GME | 0.046% | 3.4% | 2285 |
| HZNP@2011-07-28 | HZNP | 0.043% | 3.1% | 1993 |
| EHTH@2006-10-13 | EHTH | 0.040% | 2.9% | 1824 |
| RNG@2013-09-27 | RNG | 0.039% | 2.8% | 1389 |
| LSCC@2004-01-02 | LSCC | 0.038% | 2.8% | 1933 |
| AMD@2004-01-02 | AMD | 0.037% | 2.7% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00172 | 145.0% | 0.2496% | 1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00134 | 170.8% | -0.2294% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00112 | 193.5% | -0.2167% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00122 | 146.0% | -0.1780% | -1.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00193 | -85.4% | -0.1648% | -1.2% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00090 | 172.2% | 0.1550% | 1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00112 | 124.5% | 0.1399% | 1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00141 | 95.2% | -0.1343% | -1.0% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00192 | 69.2% | 0.1329% | 1.0% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00188 | 69.6% | 0.1306% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -145% of the gross P&L (13% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.81% against 0.94%).
- Against the market: long side 1.04% a year (Sharpe 0.62), short side -0.08% (Sharpe -0.04; positive = its names lagged the market); long share 109%. Raw: long 8.90%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.23% | -0.21 | 0.31 |
| mid | 73% | 0.68% | 0.48 | 0.33 |
| high | 51% | 0.49% | 0.31 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.058% | 6.1% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.045% | 4.8% | 985 |
| CLVS@2011-11-16 | CLVS | 0.039% | 4.1% | 1686 |
| NVDA@2004-01-02 | NVDA | 0.038% | 4.0% | 2517 |
| LL@2007-11-09 | LL | 0.037% | 4.0% | 2075 |
| SPWRA@2008-09-30 | SPWR | 0.033% | 3.5% | 2331 |
| ADPT@2014-06-25 | ADPT | 0.033% | 3.5% | 215 |
| PENN@2004-01-02 | PENN | 0.032% | 3.4% | 2517 |
| SAM@2004-01-02 | SAM | 0.032% | 3.4% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.032% | 3.3% | 1684 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00123 | 172.2% | 0.2111% | 2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00140 | 130.0% | -0.1821% | -1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00116 | 145.0% | 0.1684% | 1.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00210 | 77.5% | 0.1629% | 1.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00124 | 124.5% | 0.1538% | 1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00150 | 95.2% | 0.1429% | 1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00085 | 151.2% | -0.1281% | -1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00105 | 114.4% | -0.1202% | -1.3% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00148 | 81.1% | -0.1198% | -1.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00137 | -86.4% | 0.1182% | 1.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.62 | 0.80 |

## Trials

Trials in this window, every evaluation counted: **37,298**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
