# r2_pm10_jump_mom__on

Overnight residual jumps only (the paper's strongest leg).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.21** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.03 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.18 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -191% / 14% / 27% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.68 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.52 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.12 | 0.06 |
| residual Sharpe after momentum and reversal | -0.03 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.50 |
| rank IC x 100 | 0.13 | 0.14 |
| IC t-stat | 1.68 | 1.77 |
| P&L t-stat, gross, unsmoothed | -0.35 | 0.18 |
| Sharpe, gross, best-net half-life | 0.21 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.21 | **-0.03** | 0.27 | -0.00 | 0.42 |
| unsmoothed (h0) | -0.12 | -0.19 | 0.15 | -0.06 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | 0.15 | -0.01 | 0.01 | 0.03 | 0.62 | -0.04 | 0.17 | 0.18 | -0.20 | -0.22 | -0.20 | -0.18 | 0.15 | 0.43 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | -0.12 | -1.39% | 0.96% | 7.6% |
| 2 | -0.77 | -0.17 | -1.22% | 0.70% | 5.6% |
| 5 | -0.68 | -0.15 | -1.09% | 0.60% | 4.7% |
| 10 | -0.53 | -0.06 | -0.87% | 0.52% | 4.2% |
| 20 | -0.35 | 0.07 | -0.59% | 0.46% | 3.6% |
| 40 | -0.18 | 0.18 | -0.32% | 0.40% | 3.1% |
| 60 | -0.11 | 0.21 | -0.22% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.12 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 | 0.09 | 0.09 | 0.10 | 0.11 | 0.12 | 0.11 | 0.12 | 0.12 | 0.12 | 0.13 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | -0.08 | -0.42 | 0.21 | -0.61 | -0.08 | -0.42 |
| 2013 | 0.26 | 1.22 | 0.82 | 1.19 | 0.27 | 1.22 | 0.82 |
| 2014 | 0.28 | -0.79 | -1.16 | 0.45 | -0.43 | -0.79 | -1.16 |
| 2015 | 0.51 | 0.48 | 0.19 | 0.59 | -0.19 | 0.48 | 0.19 |
| 2016 | -0.11 | -2.37 | -2.71 | -1.55 | -2.35 | -2.37 | -2.71 |
| 2017 | 0.30 | 0.94 | 0.63 | 0.91 | -0.01 | 0.94 | 0.63 |
| 2018 | -0.02 | 0.50 | 0.15 | -0.55 | -1.40 | 0.50 | 0.15 |
| 2019 | -0.37 | -0.73 | -1.05 | -1.27 | -2.02 | -0.73 | -1.05 |
| 2020 | -0.23 | -0.18 | -0.48 | -1.42 | -2.03 | -0.18 | -0.48 |
| 2021 | 0.48 | 2.99 | 2.68 | 1.14 | 0.45 | 2.99 | 2.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.21

- Top 1% of name-days: -191% of the gross P&L (14% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.32% against 0.40%).
- Against the market: long side 0.52% a year (Sharpe 0.45), short side -0.07% (Sharpe -0.07; positive = its names lagged the market); long share 117%. Raw: long 8.36%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.04% | 0.05 | 0.33 |
| mid | 30% | 0.12% | 0.11 | 0.34 |
| high | 60% | 0.24% | 0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.085% | 21.3% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.064% | -16.0% | 2014 |
| MRNA@2018-12-07 | MRNA | 0.049% | 12.2% | 525 |
| NVAX@2004-01-02 | NVAX | 0.046% | 11.5% | 985 |
| DFNS@2020-03-23 | IRNT | -0.036% | -9.1% | 42 |
| CRC@2014-12-01 | CRC | -0.034% | -8.5% | 943 |
| PBYI@2012-10-19 | PBYI | -0.034% | -8.4% | 1951 |
| FLGT@2016-09-29 | FLGT | 0.033% | 8.2% | 442 |
| OMI@2004-01-02 | OMI | 0.033% | 8.1% | 2367 |
| INHX@2004-06-04 |  | 0.032% | 7.9% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00210 | 281.1% | -0.5895% | -14.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00236 | 199.7% | 0.4720% | 11.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00214 | 140.1% | 0.3000% | 7.5% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00340 | 61.9% | 0.2106% | 5.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00250 | 76.3% | 0.1909% | 4.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00178 | 103.9% | 0.1851% | 4.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00134 | 130.0% | -0.1739% | -4.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00176 | 95.2% | 0.1680% | 4.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00108 | 151.2% | 0.1627% | 4.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00110 | 145.0% | 0.1596% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 435% of the gross P&L (13% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.25% against -0.19%).
- Against the market: long side 0.24% a year (Sharpe 0.27), short side -0.41% (Sharpe -0.42; positive = its names lagged the market); long share -138%. Raw: long 8.10%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -93% | 0.17% | 0.23 | 0.33 |
| mid | 113% | -0.21% | -0.25 | 0.34 |
| high | 80% | -0.15% | -0.18 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.065% | -34.6% | 2285 |
| PBYI@2012-10-19 | PBYI | -0.050% | 26.5% | 1951 |
| TDSC@2004-01-02 | DDD | 0.042% | -22.1% | 2434 |
| ICPT@2012-10-11 | ICPT | -0.036% | 19.2% | 2014 |
| NCLH@2013-01-18 | NCLH | 0.036% | -19.1% | 2014 |
| APA@2004-01-02 | APA | -0.035% | 18.5% | 2496 |
| VSTO@2015-02-10 | VSTO | -0.030% | 15.8% | 1491 |
| BWS@2004-01-02 | CAL | 0.029% | -15.4% | 2517 |
| IHP@2004-01-02 | DIN | 0.028% | -15.0% | 2517 |
| SSYS@2004-01-02 | SSYS | 0.027% | -14.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00118 | 281.1% | -0.3327% | 17.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00295 | 103.9% | 0.3069% | -16.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00140 | 199.7% | 0.2806% | -15.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00085 | 295.4% | -0.2520% | 13.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00147 | 151.2% | 0.2218% | -11.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00120 | 140.1% | 0.1680% | -9.0% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00259 | -60.0% | -0.1556% | 8.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1542% | -8.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00104 | 146.0% | 0.1524% | -8.1% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00268 | 52.7% | 0.1411% | -7.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.21 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **6,540**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
