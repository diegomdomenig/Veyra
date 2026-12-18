# r2_lc11_passenger_rev__rank

Main [D] score with the rank transform.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.27 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.14 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 244% / 32% / 310% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.14 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0254 / -1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | -1.59% |
| daily turnover | 6.2% |
| cost-model cost a year | 2.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.47% / -0.11% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | -0.10 |
| best-gross half-life | 20 | 2 |
| Sharpe, gross, unsmoothed | -0.30 | -0.33 |
| residual Sharpe after momentum and reversal | -0.27 | -0.25 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | -0.06 |
| rank IC x 100 | 0.03 | 0.05 |
| IC t-stat | 0.14 | 0.28 |
| P&L t-stat, gross, unsmoothed | -0.91 | -1.02 |
| Sharpe, gross, best-net half-life | -0.23 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.48 |
| best-net half-life | 60 | 40 |
| style R² | 0.05 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.15 | **-0.27** | -0.04 | 0.13 | 0.03 |
| unsmoothed (h0) | -0.30 | -0.32 | -0.01 | 0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.08 | -0.07 | 0.05 | -0.01 | -0.03 | -0.14 | -0.10 | 0.04 | -0.06 | 0.01 | 0.07 | 0.09 | 0.08 | -0.00 | 0.05 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.95 | -0.30 | -22.48% | 19.99% | 158.7% |
| 2 | -1.75 | -0.17 | -8.36% | 7.29% | 57.8% |
| 5 | -1.24 | -0.17 | -4.69% | 3.78% | 30.0% |
| 10 | -0.93 | -0.17 | -3.08% | 2.26% | 18.0% |
| 20 | -0.74 | -0.15 | -2.08% | 1.40% | 11.1% |
| 40 | -0.64 | -0.17 | -1.62% | 0.93% | 7.4% |
| 60 | -0.64 | -0.23 | -1.59% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.24 | -0.25 | -0.12 | 0.15 | -0.16 | -0.03 | 0.09 | 0.44 | 0.25 | -0.18 | 0.01 | -0.09 | 0.19 | -0.03 | 0.22 | 0.18 | -0.06 | 0.25 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 0.73 | -0.08 | -1.29 | -3.99 | 1.01 | 0.43 |
| 2013 | -0.26 | 0.06 | -0.69 | -1.94 | -5.54 | 0.13 | -0.40 |
| 2014 | -0.45 | 0.95 | 0.01 | 0.32 | -3.24 | 0.88 | 0.23 |
| 2015 | 0.50 | -0.90 | -1.55 | -1.03 | -3.68 | -1.40 | -1.84 |
| 2016 | 0.87 | 0.56 | -0.24 | -0.18 | -3.78 | 0.60 | 0.06 |
| 2017 | 1.77 | 2.25 | 1.44 | 1.82 | -1.05 | 0.93 | 0.39 |
| 2018 | -0.08 | 0.61 | -0.21 | 1.11 | -2.16 | 0.70 | 0.06 |
| 2019 | -0.69 | -0.69 | -1.42 | -1.33 | -4.02 | 0.65 | 0.11 |
| 2020 | -1.62 | -0.76 | -1.19 | -0.49 | -2.18 | -0.52 | -0.89 |
| 2021 | -0.58 | -1.43 | -1.74 | 0.03 | -1.87 | -1.85 | -2.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.15

- Top 1% of name-days: 244% of the gross P&L (32% of the absolute contributions); top 10 names: 310%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.37% against -0.43%).
- Against the market: long side -0.60% a year (Sharpe -0.30), short side 0.14% (Sharpe 0.05; positive = its names lagged the market); long share 130%. Raw: long 7.25%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | -0.23% | -0.18 | 0.18 |
| mid | 13% | -0.05% | -0.03 | 0.25 |
| high | 33% | -0.14% | -0.06 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APHA@2018-11-02 |  | -0.454% | 105.0% | 143 |
| KOSS@2004-01-02 | KOSS | -0.170% | 39.5% | 169 |
| MRNA@2018-12-07 | MRNA | -0.140% | 32.5% | 525 |
| FDX@2004-01-02 | FDX | -0.132% | 30.5% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.125% | 29.0% | 2517 |
| MGG@2004-01-02 | MGM | -0.124% | 28.8% | 2517 |
| GPRO@2014-06-26 | GPRO | -0.122% | 28.2% | 1244 |
| RCL@2004-01-02 | RCL | 0.114% | -26.4% | 2517 |
| AMC@2013-12-18 | AMC | -0.098% | 22.6% | 1491 |
| GOOGL@2014-04-03 | GOOGL | -0.089% | 20.5% | 1534 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.04237 | 68.6% | -2.9073% | 67.4% |  |
| 2021-01-06 | APHA@2018-11-02 | APHA | -0.10490 | 11.9% | -1.2448% | 28.8% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.05477 | 21.1% | -1.1556% | 26.8% |  |
| 2021-06-03 | KOSS@2004-01-02 | KOSS | -0.03873 | -24.3% | 0.9406% | -21.8% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.02379 | -35.8% | 0.8520% | -19.7% |  |
| 2015-09-02 | SCMP@2007-08-02 | SCMP | 0.12126 | 7.0% | 0.8487% | -19.7% |  |
| 2015-09-03 | SCMP@2007-08-02 | SCMP | 0.07077 | -11.3% | -0.7977% | 18.5% |  |
| 2014-12-02 | LAKE@2004-01-02 | LAKE | 0.08028 | 9.2% | 0.7421% | -17.2% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.01352 | -46.5% | 0.6286% | -14.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00750 | 83.0% | 0.6220% | -14.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.30

- Top 1% of name-days: 111% of the gross P&L (54% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -2.06% against -2.26%).
- Against the market: long side -0.43% a year (Sharpe -0.08), short side -1.76% (Sharpe -0.27; positive = its names lagged the market); long share 20%. Raw: long 6.38%, short -8.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | -0.76% | -0.20 | 0.22 |
| mid | 54% | -1.22% | -0.27 | 0.24 |
| high | 12% | -0.28% | -0.05 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAS@2004-01-02 | CAS | -0.476% | 21.0% | 744 |
| AA@2016-11-01 | AA | 0.475% | -21.0% | 870 |
| FL@2004-01-02 | FL | -0.405% | 17.9% | 2266 |
| MLNX@2007-02-08 |  | -0.393% | 17.4% | 1923 |
| FCEL@2004-01-02 | FCEL | 0.380% | -16.8% | 229 |
| NVAX@2004-01-02 | NVAX | -0.348% | 15.4% | 892 |
| AMC@2013-12-18 | AMC | -0.347% | 15.3% | 1333 |
| CRON@2018-02-27 | CRON | 0.343% | -15.1% | 569 |
| IHP@2004-01-02 | DIN | -0.328% | 14.5% | 2266 |
| QPSA@2011-01-21 |  | 0.317% | -14.0% | 200 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-02-27 | CAS@2004-01-02 | CAS | 0.13149 | -36.0% | -4.7317% | 20.9% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.08240 | 52.1% | -4.2938% | 19.0% |  |
| 2020-01-16 | AA@2016-11-01 | AA | -0.34914 | -11.9% | 4.1523% | -18.4% |  |
| 2017-05-09 | QPSA@2011-01-21 | MEET | -0.17690 | -17.9% | 3.1680% | -14.0% |  |
| 2017-11-17 | FL@2004-01-02 | FL | -0.10927 | 28.2% | -3.0774% | 13.6% |  |
| 2020-11-30 | NVAX@2004-01-02 | NVAX | -0.26527 | 11.0% | -2.9146% | 12.9% |  |
| 2021-04-26 | AMC@2013-12-18 | AMC | -0.21356 | 13.2% | -2.8166% | 12.5% |  |
| 2020-04-27 | WYNN@2004-01-02 | WYNN | -0.34913 | 8.0% | -2.8072% | 12.4% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.07759 | -35.8% | 2.7791% | -12.3% |  |
| 2020-10-09 | NTLA@2016-05-06 | NTLA | -0.18233 | 14.7% | -2.6785% | 11.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.08 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **14,254**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
