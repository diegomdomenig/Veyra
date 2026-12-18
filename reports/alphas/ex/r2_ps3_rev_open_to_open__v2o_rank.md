# r2_ps3_rev_open_to_open__v2o_rank

Rank blend of the two legs of __v2o: R(-cvx(t-1)/sigma) + R(-z_on(t)); equal weight for yesterday's late pressure and today's gap, whatever their scales.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.79 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.08 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 2.73 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.68 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.41 |
| annual return, net of 5 bps | -1.72% |
| daily turnover | 13.6% |
| cost-model cost a year | 5.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / 0.20% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.73 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.89 | 0.35 |
| residual Sharpe after momentum and reversal | 0.79 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.79 |
| rank IC x 100 | 0.28 | 0.33 |
| IC t-stat | 2.73 | 2.15 |
| P&L t-stat, gross, unsmoothed | 2.65 | 1.24 |
| Sharpe, gross, best-net half-life | 0.07 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.02 | **0.79** | -0.10 | 0.55 | 0.61 |
| unsmoothed (h0) | 0.89 | 0.63 | -0.02 | 0.25 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.24 | -0.08 | -0.07 | 0.04 | 0.12 | -0.73 | -0.26 | -0.38 | -0.26 | 0.35 | 0.40 | 0.30 | 0.30 | -0.27 | 0.73 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.79 | 0.89 | -15.21% | 16.95% | 134.5% |
| 2 | -2.68 | 1.02 | -7.28% | 9.80% | 77.8% |
| 5 | -1.48 | 0.86 | -4.23% | 6.42% | 50.9% |
| 10 | -0.91 | 0.67 | -2.71% | 4.47% | 35.4% |
| 20 | -0.62 | 0.42 | -1.98% | 3.05% | 24.2% |
| 40 | -0.50 | 0.18 | -1.73% | 2.10% | 16.7% |
| 60 | -0.48 | 0.07 | -1.72% | 1.72% | 13.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.05 | 0.06 | -0.04 | -0.15 | 0.05 | -0.20 | -0.03 | -0.14 | -0.09 | 0.05 | -0.01 | 0.10 | 0.03 | -0.15 | -0.08 | -0.14 | 0.06 | -0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.02 | -5.44 | 0.62 | -11.95 | 1.22 | 0.43 |
| 2013 | 0.24 | 1.29 | -6.39 | 1.06 | -13.98 | 0.42 | -0.61 |
| 2014 | 0.31 | -0.03 | -5.25 | -0.32 | -11.05 | 0.03 | -0.91 |
| 2015 | 0.86 | 1.30 | -3.16 | 1.64 | -7.22 | -1.22 | -1.66 |
| 2016 | 0.36 | 1.36 | -3.84 | 1.75 | -7.17 | 1.69 | 0.96 |
| 2017 | 0.67 | 0.58 | -5.04 | 1.55 | -9.95 | -0.12 | -0.83 |
| 2018 | 0.34 | 1.14 | -4.76 | 1.47 | -9.74 | 0.25 | -0.53 |
| 2019 | -0.59 | -0.56 | -5.96 | -1.17 | -11.23 | 1.05 | 0.35 |
| 2020 | 0.71 | 2.55 | 0.85 | 1.75 | -2.08 | -0.41 | -0.71 |
| 2021 | -0.23 | 0.51 | -2.62 | 0.43 | -5.35 | -0.34 | -0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.02

- Top 1% of name-days: 52% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 2.86% against 2.77%).
- Against the market: long side 1.34% a year (Sharpe 0.92), short side 1.43% (Sharpe 1.03; positive = its names lagged the market); long share 48%. Raw: long 9.22%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.53% | 0.49 | 0.35 |
| mid | 44% | 1.21% | 0.96 | 0.34 |
| high | 37% | 1.03% | 0.82 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.048% | -1.7% | 2328 |
| GME@2004-01-02 | GME | -0.032% | -1.1% | 2285 |
| THC@2004-01-02 | THC | 0.031% | 1.1% | 2472 |
| IPOA@2017-09-29 | SPCE | -0.030% | -1.1% | 545 |
| GIII@2004-01-02 | GIII | 0.030% | 1.1% | 2517 |
| LCI@2004-01-02 | LCI | 0.029% | 1.0% | 1639 |
| AIMT@2015-08-06 |  | 0.028% | 1.0% | 936 |
| ALNY@2004-05-28 | ALNY | -0.027% | -1.0% | 2517 |
| MUR@2004-01-02 | MUR | 0.027% | 1.0% | 2517 |
| CRZO@2004-01-02 |  | 0.027% | 1.0% | 2012 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00182 | 199.7% | -0.3631% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00211 | 171.6% | 0.3617% | 1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00216 | 95.2% | -0.2057% | -0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00102 | 172.2% | 0.1764% | 0.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00177 | 84.4% | 0.1496% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00124 | 119.6% | 0.1484% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00129 | 103.9% | -0.1339% | -0.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00153 | -84.5% | 0.1293% | 0.5% | yes |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00178 | -72.0% | -0.1281% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00091 | 134.8% | -0.1220% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.89

- Top 1% of name-days: 36% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.02% against 1.98%).
- Against the market: long side 0.75% a year (Sharpe 0.63), short side 1.23% (Sharpe 1.07; positive = its names lagged the market); long share 38%. Raw: long 8.63%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.28% | 0.28 | 0.34 |
| mid | 51% | 1.01% | 0.86 | 0.34 |
| high | 35% | 0.69% | 0.64 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.034% | 1.7% | 669 |
| GIII@2004-01-02 | GIII | 0.031% | 1.6% | 2517 |
| CVM@2004-01-02 | CVM | 0.031% | 1.6% | 588 |
| SKX@2004-01-02 | SKX | -0.026% | -1.3% | 2517 |
| MRO@2004-01-02 | MRO | 0.024% | 1.2% | 2454 |
| IRBT@2005-11-09 | IRBT | 0.024% | 1.2% | 2517 |
| TRUP@2014-07-18 | TRUP | -0.023% | -1.2% | 946 |
| DLPH@2017-12-05 |  | -0.023% | -1.2% | 462 |
| LCI@2004-01-02 | LCI | 0.023% | 1.2% | 1639 |
| GBX@2004-01-02 | GBX | 0.023% | 1.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00100 | 281.1% | -0.2823% | -1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00141 | 124.5% | 0.1755% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00104 | 168.1% | 0.1749% | 0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00164 | 103.9% | -0.1709% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1558% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1298% | -0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00065 | 199.7% | -0.1290% | -0.7% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.00215 | 59.8% | -0.1287% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00072 | 170.8% | -0.1230% | -0.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00176 | 68.6% | -0.1207% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.30 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **7,758**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
