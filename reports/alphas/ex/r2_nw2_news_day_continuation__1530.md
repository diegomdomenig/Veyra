# r2_nw2_news_day_continuation__1530

[1530] a focused hard corporate article known by 15:30 of t (not earnings) and |z1530[t]| >= 0.5: z1530[t] at row t, then the full-day z[t] decayed over t+1 .. t+4 (H = 5 counted from t).

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.65 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.37 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 142% / 52% / 27% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.72 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 0.58% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.38 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.25 | 0.35 |
| residual Sharpe after momentum and reversal | 0.65 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.38 |
| rank IC x 100 | -0.03 | 0.01 |
| IC t-stat | -0.72 | 0.30 |
| P&L t-stat, gross, unsmoothed | 0.76 | 1.09 |
| Sharpe, gross, best-net half-life | 0.30 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.35 | **0.65** | 0.05 | -0.50 | 0.13 |
| unsmoothed (h0) | 0.25 | 0.45 | 0.06 | -0.58 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.20 | -0.02 | 0.10 | -0.07 | -0.04 | 0.34 | 0.14 | 0.12 | 0.16 | -0.12 | -0.13 | -0.08 | -0.06 | 0.11 | 0.18 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 0.25 | -8.41% | 10.21% | 81.0% |
| 2 | -0.61 | 0.35 | -3.22% | 4.80% | 38.1% |
| 5 | -0.44 | 0.33 | -1.72% | 2.77% | 22.0% |
| 10 | -0.40 | 0.24 | -1.22% | 1.72% | 13.6% |
| 20 | -0.31 | 0.21 | -0.80% | 1.07% | 8.5% |
| 40 | -0.14 | 0.29 | -0.32% | 0.73% | 5.8% |
| 60 | -0.10 | 0.30 | -0.22% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.03 | 0.00 | -0.03 | 0.02 | 0.01 | 0.00 | 0.04 | 0.05 | -0.03 | -0.04 | 0.03 | 0.02 | 0.06 | -0.02 | 0.04 | -0.01 | 0.03 | -0.02 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | -0.79 | -1.92 | -0.89 | -2.32 | 0.53 | 0.03 |
| 2013 | -0.11 | 0.14 | -1.33 | 0.94 | -0.90 | 0.96 | 0.46 |
| 2014 | -0.19 | -1.20 | -2.60 | -1.07 | -2.93 | -0.32 | -0.74 |
| 2015 | 0.00 | 0.12 | -0.95 | 0.73 | -0.51 | -0.62 | -1.02 |
| 2016 | -0.21 | -0.53 | -1.52 | -0.96 | -2.18 | -0.65 | -1.11 |
| 2017 | -0.02 | 1.86 | 0.81 | 2.26 | 0.76 | 1.94 | 1.55 |
| 2018 | 0.05 | -0.81 | -1.88 | -0.72 | -2.25 | 1.33 | 0.95 |
| 2019 | -0.09 | 1.11 | 0.18 | 1.39 | 0.12 | 0.76 | 0.37 |
| 2020 | 0.16 | 1.04 | 0.41 | -0.20 | -1.05 | -0.47 | -0.80 |
| 2021 | 0.08 | 1.16 | 0.43 | 0.91 | -0.06 | 0.02 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.35

- Top 1% of name-days: 142% of the gross P&L (52% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.83% against 1.83%).
- Against the market: long side -1.12% a year (Sharpe -0.26), short side 2.95% (Sharpe 0.66; positive = its names lagged the market); long share -62%. Raw: long 6.75%, short -4.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 125% | 2.29% | 0.76 | 0.23 |
| mid | 68% | 1.24% | 0.34 | 0.32 |
| high | -93% | -1.70% | -0.61 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.529% | 28.9% | 754 |
| TSLA@2010-06-29 | TSLA | 0.261% | 14.3% | 2517 |
| MNK@2013-07-01 | MNK | 0.257% | 14.0% | 1258 |
| CCXI@2012-02-08 | CCXI | 0.236% | 12.9% | 393 |
| AVII@2004-01-02 | SRPT | -0.236% | -12.9% | 2202 |
| VVUS@2004-01-02 | VVUS | -0.219% | -12.0% | 606 |
| FSLR@2006-11-17 | FSLR | -0.175% | -9.6% | 2365 |
| INSY@2013-05-02 | INSY | 0.173% | 9.4% | 1165 |
| SLDB@2018-01-26 | SLDB | -0.171% | -9.3% | 63 |
| HRTX@2014-01-23 | HRTX | -0.163% | -8.9% | 1583 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.03963 | -61.9% | 2.4553% | 13.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02740 | 77.5% | -2.1248% | -11.6% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.02945 | 68.1% | 2.0045% | 11.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.03491 | 57.0% | 1.9895% | 10.9% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.02167 | 72.0% | 1.5612% | 8.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01152 | 121.7% | 1.4016% | 7.7% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.03725 | 37.5% | -1.3985% | -7.7% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.02325 | 57.0% | -1.3249% | -7.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01141 | 99.8% | -1.1389% | -6.2% |  |
| 2018-11-15 | PCG@2004-01-02 | PCG | -0.03517 | -30.7% | 1.0788% | 5.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 6% of the gross P&L (18% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 2.09% against 2.05%).
- Against the market: long side -0.56% a year (Sharpe -0.09), short side 2.59% (Sharpe 0.40; positive = its names lagged the market); long share -27%. Raw: long 7.33%, short -5.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 153% | 3.14% | 0.65 | 0.23 |
| mid | 80% | 1.65% | 0.30 | 0.31 |
| high | -133% | -2.73% | -0.66 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.693% | 33.8% | 51 |
| AVII@2004-01-02 | SRPT | -0.463% | -22.5% | 386 |
| EBS@2006-11-15 | EBS | 0.453% | 22.1% | 277 |
| ARCT@2017-11-16 | ARCT | 0.416% | 20.3% | 30 |
| TCDA@2018-06-28 | TCDA | -0.351% | -17.1% | 31 |
| OMER@2009-10-08 | OMER | 0.348% | 17.0% | 205 |
| IMMU@2004-01-02 | IMMU | -0.344% | -16.8% | 85 |
| BBIO@2019-06-27 | BBIO | -0.328% | -16.0% | 63 |
| INSY@2013-05-02 | INSY | 0.313% | 15.2% | 213 |
| CCXI@2012-02-08 | CCXI | 0.303% | 14.8% | 33 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.06947 | 68.1% | 4.7281% | 23.1% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.06454 | 72.0% | 4.6486% | 22.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.04061 | 99.8% | -4.0523% | -19.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.05176 | -61.9% | 3.2068% | 15.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.03874 | 77.5% | -3.0038% | -14.6% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.04011 | -62.8% | 2.5196% | 12.3% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.06996 | 35.7% | -2.4949% | -12.2% |  |
| 2019-09-04 | EBS@2006-11-15 | EBS | 0.20363 | 11.7% | 2.3799% | 11.6% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.03953 | 57.0% | 2.2527% | 11.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03017 | 73.9% | -2.2282% | -10.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.02 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **24,292**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
