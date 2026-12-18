# r2_nw3_bad_news_drift_asymmetry__pos

Positive leg only: -z[k] of positive HARD non-earnings days with z >= 1 held 10 sessions, against every other name at 0 (a short of the good-news names).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.65 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.69 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -121% / 20% / -13% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / 0.92% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.68 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.20 | 0.17 |
| residual Sharpe after momentum and reversal | 0.65 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.61 |
| rank IC x 100 | 0.09 | -0.08 |
| IC t-stat | 0.61 | -0.58 |
| P&L t-stat, gross, unsmoothed | 0.60 | 0.51 |
| Sharpe, gross, best-net half-life | 0.64 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.12 |
| best-net half-life | 20 | 20 |
| style R² | 0.18 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.77 | **0.65** | -0.03 | 0.10 | 0.05 |
| unsmoothed (h0) | 0.20 | -0.02 | -0.01 | 0.18 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.31 | 0.06 | 0.05 | -0.14 | 0.02 | -0.08 | -0.17 | -0.02 | -0.19 | 0.04 | 0.11 | 0.09 | 0.07 | -0.03 | 0.18 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | 0.20 | -2.56% | 2.77% | 22.0% |
| 2 | -0.48 | 0.57 | -0.98% | 1.88% | 15.0% |
| 5 | -0.17 | 0.76 | -0.30% | 1.42% | 11.3% |
| 10 | -0.01 | 0.77 | -0.02% | 1.03% | 8.2% |
| 20 | 0.00 | 0.64 | 0.00% | 0.72% | 5.7% |
| 40 | -0.05 | 0.46 | -0.07% | 0.53% | 4.2% |
| 60 | -0.09 | 0.37 | -0.14% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.09 | 0.13 | 0.12 | 0.07 | 0.06 | 0.06 | 0.07 | 0.03 | -0.02 | 0.01 | 0.03 | 0.12 | 0.10 | 0.09 | 0.11 | 0.03 | 0.01 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.39 | -0.53 | -0.01 | -1.63 | 0.17 | -0.52 |
| 2013 | -0.37 | 0.29 | -0.74 | 0.80 | -1.08 | -0.48 | -1.30 |
| 2014 | 0.80 | 1.60 | 0.65 | 2.57 | 0.80 | 0.77 | 0.03 |
| 2015 | 0.03 | 0.91 | 0.07 | 0.39 | -1.03 | 0.70 | 0.01 |
| 2016 | -0.07 | 0.93 | 0.18 | 0.60 | -0.68 | 1.06 | 0.48 |
| 2017 | 0.34 | 1.22 | 0.26 | -0.10 | -1.64 | 1.38 | 0.59 |
| 2018 | 0.29 | 0.50 | -0.34 | 0.51 | -0.87 | 0.63 | -0.04 |
| 2019 | 0.07 | 0.11 | -0.67 | -1.87 | -3.17 | 0.07 | -0.56 |
| 2020 | 0.05 | 1.61 | 1.07 | -0.31 | -1.31 | 1.91 | 1.43 |
| 2021 | -0.35 | 0.02 | -0.66 | 0.46 | -0.59 | -0.30 | -0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.77

- Top 1% of name-days: -121% of the gross P&L (20% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.11% against 1.26%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side 1.21% (Sharpe 0.68; positive = its names lagged the market); long share 1%. Raw: long 7.89%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -43% | -0.54% | -0.65 | 0.23 |
| mid | 89% | 1.12% | 1.08 | 0.31 |
| high | 54% | 0.68% | 0.61 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.110% | -8.7% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.071% | -5.6% | 525 |
| LCC@2005-09-27 | AAL | 0.053% | 4.2% | 2516 |
| ITCI@2014-01-31 | ITCI | 0.053% | 4.2% | 1595 |
| PFE@2004-01-02 | PFE | -0.047% | -3.7% | 2517 |
| SSYS@2004-01-02 | SSYS | -0.047% | -3.7% | 2517 |
| AKS@2004-01-02 | AKS | 0.044% | 3.5% | 881 |
| LGND@2004-01-02 | LGND | 0.044% | 3.5% | 2120 |
| FB@2012-05-18 | FB | -0.043% | -3.4% | 2162 |
| RCII@2004-01-02 | RCII | -0.043% | -3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00390 | 103.9% | -0.4048% | -3.2% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | -0.00691 | -42.8% | 0.2955% | 2.3% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | -0.00421 | -60.4% | 0.2541% | 2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00084 | 295.4% | 0.2481% | 2.0% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00426 | 54.5% | -0.2321% | -1.8% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.00400 | -57.2% | 0.2287% | 1.8% |  |
| 2020-01-28 | XLRN@2013-09-19 | XLRN | -0.00452 | 50.2% | -0.2267% | -1.8% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.00859 | 26.0% | -0.2233% | -1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00234 | 95.2% | -0.2232% | -1.8% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00465 | -44.4% | 0.2068% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: -904% of the gross P&L (30% of the absolute contributions); top 10 names: -114%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.50% against 0.46%).
- Against the market: long side -0.10% a year (Sharpe -0.08), short side 0.53% (Sharpe 0.21; positive = its names lagged the market); long share -23%. Raw: long 7.62%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -168% | -0.77% | -0.61 | 0.23 |
| mid | 169% | 0.77% | 0.53 | 0.30 |
| high | 99% | 0.45% | 0.30 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.150% | -32.9% | 2514 |
| CIR@2004-01-02 | CIR | -0.129% | -28.3% | 2451 |
| RETA@2016-05-26 | RETA | -0.111% | -24.3% | 835 |
| AMC@2013-12-18 | AMC | -0.103% | -22.5% | 1491 |
| MRNA@2018-12-07 | MRNA | -0.088% | -19.3% | 522 |
| ARQL@2004-01-02 |  | -0.087% | -19.1% | 169 |
| NKTR@2004-01-02 | NKTR | 0.077% | 16.9% | 2514 |
| ITCI@2014-01-31 | ITCI | 0.074% | 16.2% | 1592 |
| PLUG@2004-01-02 | PLUG | -0.068% | -14.9% | 441 |
| CODX@2017-07-12 | CODX | 0.066% | 14.5% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00772 | 103.9% | -0.8021% | -17.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00717 | 95.2% | -0.6832% | -15.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00498 | 121.7% | -0.6060% | -13.3% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00957 | 57.0% | -0.5456% | -12.0% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.01391 | 36.0% | -0.5003% | -11.0% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00576 | 83.4% | -0.4803% | -10.5% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00870 | 54.5% | -0.4736% | -10.4% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | -0.00781 | -60.4% | 0.4713% | 10.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00599 | 77.5% | -0.4643% | -10.2% |  |
| 2020-06-01 | CIR@2004-01-02 | CIR | -0.01501 | 30.2% | -0.4526% | -9.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.09 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **33,182**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
