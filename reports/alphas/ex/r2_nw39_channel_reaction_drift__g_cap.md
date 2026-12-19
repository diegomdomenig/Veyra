# r2_nw39_channel_reaction_drift__g_cap

Single group CAP (offerings, financing): +z[k] of a FOC article in the group with |z[k]| >= 0.5, decayed over rows k+1 .. k+10 (variant a; the sign is the drift); sessions with fewer than 10 live names empty.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.31 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.17 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 156% / 46% / -63% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.27 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 7.6% |
| cost-model cost a year | 5.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.74% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | -0.00 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | -0.48 |
| residual Sharpe after momentum and reversal | 0.31 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | -0.08 |
| rank IC x 100 | 0.02 | -0.09 |
| IC t-stat | 0.30 | -1.95 |
| P&L t-stat, gross, unsmoothed | -0.27 | -1.61 |
| Sharpe, gross, best-net half-life | 0.26 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.17 |
| best-net half-life | 20 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.26 | **0.31** | -0.03 | -0.09 | 0.00 |
| unsmoothed (h0) | -0.08 | -0.08 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | -0.01 | 0.02 | 0.00 | -0.02 | -0.04 | 0.05 | -0.04 | 0.01 | 0.01 | 0.02 | 0.00 | 0.04 | -0.02 | 0.01 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | -0.08 | -4.69% | 4.01% | 31.8% |
| 2 | -0.21 | 0.11 | -2.22% | 3.21% | 25.4% |
| 5 | -0.26 | -0.01 | -2.43% | 2.09% | 16.6% |
| 10 | -0.03 | 0.18 | -0.22% | 1.42% | 11.3% |
| 20 | 0.06 | 0.26 | 0.40% | 0.96% | 7.6% |
| 40 | -0.06 | 0.13 | -0.30% | 0.71% | 5.6% |
| 60 | -0.09 | 0.10 | -0.41% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.00 | -0.01 | -0.02 | 0.05 | 0.05 | -0.02 | -0.07 | 0.03 | -0.02 | -0.07 | 0.03 | 0.04 | -0.00 | -0.09 | -0.04 | -0.04 | -0.05 | 0.04 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | -1.61 | -2.02 | 0.25 | -1.09 | -1.61 | -2.02 |
| 2013 | 0.11 | 1.03 | 0.61 | 0.57 | -0.64 | 1.03 | 0.61 |
| 2014 | 0.11 | -0.51 | -0.81 | -0.59 | -1.63 | -0.51 | -0.81 |
| 2015 | 0.16 | -0.25 | -0.50 | 0.79 | 0.18 | -0.25 | -0.50 |
| 2016 | -0.08 | -1.66 | -1.89 | -0.70 | -1.19 | -1.66 | -1.89 |
| 2017 | 0.32 | 0.33 | 0.14 | 0.26 | -0.06 | 0.33 | 0.14 |
| 2018 | -0.27 | 1.15 | 0.98 | -1.78 | -2.12 | 1.15 | 0.98 |
| 2019 | -0.12 | 2.18 | 2.05 | 0.72 | 0.45 | 2.18 | 2.05 |
| 2020 | 0.22 | 0.22 | 0.08 | 0.38 | -0.05 | 0.22 | 0.08 |
| 2021 | -0.22 | -0.24 | -0.39 | -0.55 | -0.86 | -0.24 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.26

- Top 1% of name-days: 156% of the gross P&L (46% of the absolute contributions); top 10 names: -63%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 1.03% against 1.60%).
- Against the market: long side 0.88% a year (Sharpe 0.15), short side 0.74% (Sharpe 0.13; positive = its names lagged the market); long share 54%. Raw: long 8.77%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 140% | 2.25% | 0.52 | 0.25 |
| mid | 7% | 0.12% | 0.03 | 0.36 |
| high | -48% | -0.76% | -0.22 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNTA@2004-06-22 |  | 0.630% | 39.3% | 1433 |
| CPRX@2006-11-08 | CPRX | 0.473% | 29.5% | 35 |
| DEPO@2004-01-02 | DEPO | -0.384% | -23.9% | 146 |
| TLRY@2018-07-19 | TLRY | -0.376% | -23.5% | 559 |
| MRNA@2018-12-07 | MRNA | -0.368% | -23.0% | 476 |
| HRTX@2014-01-23 | HRTX | -0.340% | -21.2% | 1209 |
| PTCT@2013-06-20 | PTCT | -0.336% | -20.9% | 1677 |
| EOLS@2018-02-08 | EOLS | -0.321% | -20.0% | 261 |
| GTHX@2017-05-17 | GTHX | 0.314% | 19.6% | 109 |
| ECA@2004-01-02 | ECA | -0.302% | -18.9% | 1087 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.18479 | -16.8% | 3.0984% | 19.3% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.03517 | 83.4% | 2.9328% | 18.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.01368 | 193.5% | 2.6469% | 16.5% |  |
| 2017-08-08 | DEPO@2004-01-02 | DEPO | 0.07201 | -33.4% | -2.4068% | -15.0% |  |
| 2020-03-16 | TBPH@2014-06-03 | TBPH | -0.07858 | -28.2% | 2.2143% | 13.8% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.03837 | -54.2% | 2.0782% | 13.0% |  |
| 2019-10-30 | CPRX@2006-11-08 | CPRX | -0.15866 | -13.0% | 2.0598% | 12.9% |  |
| 2021-06-28 | CVM@2004-01-02 | CVM | 0.04028 | -45.4% | -1.8295% | -11.4% |  |
| 2015-11-20 | AVII@2004-01-02 | SRPT | -0.06448 | 28.0% | -1.8030% | -11.3% |  |
| 2020-02-25 | MRNA@2018-12-07 | MRNA | -0.06345 | 27.8% | -1.7646% | -11.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 140% of the gross P&L (14% of the absolute contributions); top 10 names: -186%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.58% against -0.57%).
- Against the market: long side -1.71% a year (Sharpe -0.29), short side 1.16% (Sharpe 0.21; positive = its names lagged the market); long share 312%. Raw: long 2.95%, short -3.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 142% | -0.81% | -0.19 | 0.11 |
| mid | 267% | -1.53% | -0.34 | 0.14 |
| high | -309% | 1.77% | 0.39 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VIA.B@2004-01-02 | VIAC | 0.468% | -81.7% | 28 |
| CSIQ@2006-11-09 | CSIQ | 0.436% | -76.0% | 101 |
| AVII@2004-01-02 | SRPT | 0.429% | -74.8% | 40 |
| TLRY@2018-07-19 | TLRY | 0.395% | -68.9% | 20 |
| SEAS@2013-04-19 | SEAS | 0.380% | -66.3% | 3 |
| TSLA@2010-06-29 | TSLA | -0.348% | 60.6% | 92 |
| YMAB@2018-09-21 | YMAB | -0.343% | 59.9% | 11 |
| COTY@2013-06-13 | COTY | -0.338% | 59.0% | 10 |
| PRTA@2012-12-21 | PRTA | -0.281% | 48.9% | 34 |
| DLPH@2011-11-17 | APTV | 0.270% | -47.1% | 32 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-30 | TLRY@2018-07-19 | TLRY | -0.12072 | -27.4% | 3.3032% | -57.7% |  |
| 2021-03-26 | VIA.B@2004-01-02 | VIAC | -0.10512 | -27.3% | 2.8708% | -50.1% |  |
| 2016-09-20 | AERI@2013-10-25 | AERI | 0.21730 | 13.1% | 2.8405% | -49.6% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.15781 | -16.8% | 2.6460% | -46.2% |  |
| 2021-02-01 | GEB@2004-01-02 | INO | 0.07862 | 33.0% | 2.5959% | -45.3% |  |
| 2016-06-03 | GOGO@2013-06-21 | GOGO | 0.15822 | -16.1% | -2.5440% | 44.4% |  |
| 2020-03-30 | COTY@2013-06-13 | COTY | 0.17610 | -14.3% | -2.5118% | 43.9% |  |
| 2018-12-11 | MNTA@2004-06-22 | MNTA | 0.23315 | -10.4% | -2.4219% | 42.3% |  |
| 2018-06-06 | TSLA@2010-06-29 | TSLA | -0.24223 | 9.7% | -2.3605% | 41.2% |  |
| 2021-02-01 | SGRY@2015-10-01 | SGRY | 0.22459 | 10.3% | 2.3134% | -40.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.07 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **75,994**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
