# r2_fc63_asset_growth_by_funding__ret

+ret alone (retained funds over AX[4]); growers only (SD4(AX) / AX[4] > 0.05); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.18** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.06 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 385% / 17% / -35% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.81 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.98% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / -0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.18 | -0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.26 | -0.30 |
| residual Sharpe after momentum and reversal | -0.07 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.12 |
| rank IC x 100 | 0.23 | 0.26 |
| IC t-stat | 2.81 | 2.64 |
| P&L t-stat, gross, unsmoothed | -0.75 | -0.85 |
| Sharpe, gross, best-net half-life | -0.18 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.18 | **-0.07** | -0.09 | -0.04 | 0.03 |
| unsmoothed (h0) | -0.26 | -0.21 | -0.04 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | -0.42 | 0.07 | 0.04 | -0.25 | -0.18 | 0.06 | -0.14 | 0.18 | 0.16 | 0.17 | 0.54 | 0.18 | -0.17 | 0.39 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.26 | -1.38% | 0.47% | 3.7% |
| 2 | -0.52 | -0.27 | -1.32% | 0.40% | 3.2% |
| 5 | -0.51 | -0.27 | -1.29% | 0.37% | 3.0% |
| 10 | -0.51 | -0.27 | -1.27% | 0.35% | 2.8% |
| 20 | -0.49 | -0.26 | -1.21% | 0.33% | 2.6% |
| 40 | -0.44 | -0.21 | -1.06% | 0.30% | 2.4% |
| 60 | -0.40 | -0.18 | -0.98% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.23 | 0.22 | 0.23 | 0.23 | 0.23 | 0.22 | 0.22 | 0.21 | 0.22 | 0.21 | 0.21 | 0.21 | 0.20 | 0.20 | 0.19 | 0.20 | 0.19 | 0.19 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -1.24 | -1.58 | -0.38 | -0.84 | -1.24 | -1.58 |
| 2013 | 0.01 | -0.46 | -0.76 | -0.94 | -1.34 | -0.46 | -0.76 |
| 2014 | -0.07 | -1.43 | -1.66 | -1.69 | -1.98 | -1.43 | -1.66 |
| 2015 | 0.37 | 0.65 | 0.43 | 0.94 | 0.67 | 0.65 | 0.43 |
| 2016 | 0.37 | 0.77 | 0.55 | 0.66 | 0.38 | 0.77 | 0.55 |
| 2017 | 0.35 | -0.73 | -1.02 | -0.34 | -0.71 | -0.73 | -1.02 |
| 2018 | -0.08 | -1.07 | -1.29 | -0.94 | -1.23 | -1.07 | -1.29 |
| 2019 | -0.07 | -1.31 | -1.56 | -1.60 | -1.95 | -1.31 | -1.56 |
| 2020 | 0.17 | -0.82 | -1.01 | -1.31 | -1.53 | -0.82 | -1.01 |
| 2021 | 1.20 | 2.30 | 2.12 | 2.00 | 1.78 | 2.30 | 2.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.18

- Top 1% of name-days: 385% of the gross P&L (17% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.13% against -0.43%).
- Against the market: long side 0.03% a year (Sharpe 0.01), short side -0.48% (Sharpe -0.16; positive = its names lagged the market); long share -6%. Raw: long 7.90%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -171% | 0.74% | 0.61 | 0.30 |
| mid | 125% | -0.54% | -0.39 | 0.35 |
| high | 146% | -0.63% | -0.67 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.110% | 25.6% | 2478 |
| TTD@2016-09-21 | TTD | 0.110% | -25.5% | 1039 |
| EPAM@2012-02-08 | EPAM | 0.089% | -20.8% | 2098 |
| VEEV@2013-10-16 | VEEV | 0.077% | -18.0% | 1775 |
| SEDG@2015-03-26 | SEDG | 0.075% | -17.4% | 1421 |
| ADPT@2014-06-25 | ADPT | -0.074% | 17.2% | 420 |
| W@2014-10-02 | W | -0.072% | 16.7% | 1543 |
| PANW@2012-07-20 | PANW | -0.063% | 14.7% | 2081 |
| ABMD@2004-01-02 | ABMD | 0.061% | -14.2% | 2410 |
| ALGN@2004-01-02 | ALGN | 0.059% | -13.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00192 | 281.1% | -0.5383% | 12.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00099 | 295.4% | -0.2920% | 6.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00258 | -81.2% | 0.2094% | -4.9% | yes |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00322 | 58.5% | 0.1880% | -4.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00109 | 171.6% | -0.1870% | 4.4% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00320 | -57.4% | -0.1839% | 4.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00179 | 101.1% | -0.1813% | 4.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00194 | 91.1% | 0.1764% | -4.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00120 | 145.0% | -0.1741% | 4.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00148 | 112.2% | -0.1664% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.26

- Top 1% of name-days: 329% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.33% against -0.66%).
- Against the market: long side 0.12% a year (Sharpe 0.05), short side -0.81% (Sharpe -0.26; positive = its names lagged the market); long share -18%. Raw: long 8.00%, short -8.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -103% | 0.68% | 0.53 | 0.30 |
| mid | 92% | -0.60% | -0.43 | 0.36 |
| high | 111% | -0.73% | -0.69 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.118% | 17.9% | 2238 |
| TTD@2016-09-21 | TTD | 0.106% | -16.1% | 1039 |
| EPAM@2012-02-08 | EPAM | 0.084% | -12.7% | 2098 |
| ADPT@2014-06-25 | ADPT | -0.079% | 12.0% | 420 |
| VEEV@2013-10-16 | VEEV | 0.072% | -11.0% | 1775 |
| W@2014-10-02 | W | -0.072% | 10.9% | 1505 |
| PANW@2012-07-20 | PANW | -0.065% | 9.8% | 2008 |
| SEDG@2015-03-26 | SEDG | 0.065% | -9.8% | 1421 |
| ENPH@2012-03-30 | ENPH | 0.063% | -9.5% | 989 |
| ACAD@2004-05-27 | ACAD | -0.061% | 9.2% | 1287 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00190 | 281.1% | -0.5336% | 8.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00138 | 295.4% | -0.4067% | 6.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00224 | 146.0% | 0.3273% | -5.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00151 | 171.6% | -0.2585% | 3.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00240 | 97.6% | -0.2347% | 3.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00223 | 91.1% | 0.2029% | -3.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00174 | 114.4% | -0.1990% | 3.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00194 | 101.1% | -0.1958% | 3.0% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.00410 | 46.8% | 0.1920% | -2.9% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00327 | 58.5% | 0.1909% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.20 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **87,817**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
