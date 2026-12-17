# r2_ps3_rev_open_to_open__v2o_rank

Rank blend of the two legs of __v2o: R(-cvx(t-1)/sigma) + R(-z_on(t)); equal weight for yesterday's late pressure and today's gap, whatever their scales.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.04** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.86 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.11 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 2.85 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.64 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -1.61% |
| daily turnover | 13.6% |
| cost-model cost a year | 5.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / 0.36% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.74 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.90 | 0.35 |
| residual Sharpe after momentum and reversal | 0.86 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.79 |
| rank IC x 100 | 0.30 | 0.34 |
| IC t-stat | 2.85 | 2.20 |
| P&L t-stat, gross, unsmoothed | 2.68 | 1.22 |
| Sharpe, gross, best-net half-life | 0.10 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.04 | **0.86** | -0.10 | 0.55 | 0.61 |
| unsmoothed (h0) | 0.90 | 0.66 | -0.02 | 0.25 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.24 | -0.07 | -0.07 | 0.04 | 0.09 | -0.74 | -0.26 | -0.40 | -0.24 | 0.29 | 0.38 | 0.30 | 0.18 | -0.29 | 0.73 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.68 | 0.90 | -15.16% | 16.94% | 134.4% |
| 2 | -2.64 | 1.04 | -7.19% | 9.79% | 77.7% |
| 5 | -1.45 | 0.88 | -4.14% | 6.41% | 50.9% |
| 10 | -0.88 | 0.70 | -2.63% | 4.46% | 35.4% |
| 20 | -0.59 | 0.44 | -1.90% | 3.05% | 24.2% |
| 40 | -0.47 | 0.21 | -1.63% | 2.10% | 16.6% |
| 60 | -0.45 | 0.10 | -1.61% | 1.72% | 13.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.07 | 0.07 | -0.06 | -0.16 | 0.06 | -0.19 | -0.02 | -0.15 | -0.07 | 0.04 | -0.01 | 0.11 | 0.03 | -0.16 | -0.07 | -0.15 | 0.05 | -0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.31 | -5.23 | 0.94 | -11.55 | 1.22 | 0.44 |
| 2013 | 0.25 | 1.15 | -6.41 | 1.10 | -13.75 | 0.44 | -0.58 |
| 2014 | 0.36 | 0.16 | -5.04 | -0.27 | -10.81 | 0.25 | -0.67 |
| 2015 | 0.81 | 1.33 | -3.10 | 1.57 | -7.25 | -1.05 | -1.49 |
| 2016 | 0.38 | 1.44 | -3.71 | 1.82 | -7.03 | 1.65 | 0.91 |
| 2017 | 0.68 | 0.51 | -5.18 | 1.47 | -10.00 | -0.02 | -0.74 |
| 2018 | 0.36 | 1.06 | -4.75 | 1.41 | -9.76 | 0.22 | -0.55 |
| 2019 | -0.55 | -0.50 | -5.91 | -1.17 | -11.25 | 0.94 | 0.26 |
| 2020 | 0.68 | 2.52 | 0.83 | 1.72 | -2.04 | -0.44 | -0.74 |
| 2021 | -0.24 | 0.54 | -2.56 | 0.46 | -5.25 | -0.27 | -0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.04

- Top 1% of name-days: 52% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 2.93% against 2.85%).
- Against the market: long side 1.38% a year (Sharpe 0.94), short side 1.47% (Sharpe 1.06; positive = its names lagged the market); long share 48%. Raw: long 9.23%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.61% | 0.56 | 0.35 |
| mid | 41% | 1.17% | 0.93 | 0.34 |
| high | 38% | 1.08% | 0.85 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.049% | -1.7% | 2328 |
| GME@2004-01-02 | GME | -0.032% | -1.1% | 2285 |
| THC@2004-01-02 | THC | 0.030% | 1.1% | 2472 |
| GIII@2004-01-02 | GIII | 0.030% | 1.0% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.030% | -1.0% | 545 |
| LCI@2004-01-02 | LCI | 0.030% | 1.0% | 1639 |
| ALNY@2004-05-28 | ALNY | -0.028% | -1.0% | 2517 |
| MUR@2004-01-02 | MUR | 0.027% | 1.0% | 2517 |
| AIMT@2015-08-06 |  | 0.027% | 0.9% | 936 |
| INSM@2004-01-02 | INSM | 0.026% | 0.9% | 2055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00185 | 199.7% | -0.3690% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00211 | 171.6% | 0.3624% | 1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00219 | 95.2% | -0.2081% | -0.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00180 | 84.4% | 0.1522% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00125 | 119.6% | 0.1497% | 0.5% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00178 | -72.0% | -0.1284% | -0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00123 | 103.9% | -0.1275% | -0.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00147 | -84.5% | 0.1242% | 0.4% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00090 | 134.8% | -0.1215% | -0.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00174 | 68.6% | -0.1191% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: 35% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.07% against 2.03%).
- Against the market: long side 0.78% a year (Sharpe 0.65), short side 1.25% (Sharpe 1.07; positive = its names lagged the market); long share 39%. Raw: long 8.64%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.32% | 0.32 | 0.34 |
| mid | 48% | 0.97% | 0.84 | 0.34 |
| high | 37% | 0.75% | 0.68 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.036% | 1.8% | 669 |
| GIII@2004-01-02 | GIII | 0.030% | 1.5% | 2517 |
| CVM@2004-01-02 | CVM | 0.025% | 1.2% | 464 |
| SKX@2004-01-02 | SKX | -0.025% | -1.2% | 2517 |
| IRBT@2005-11-09 | IRBT | 0.024% | 1.2% | 2517 |
| DLPH@2011-11-17 |  | -0.024% | -1.2% | 1955 |
| INSP@2004-01-02 | BCOR | 0.024% | 1.2% | 2517 |
| TRUP@2014-07-18 | TRUP | -0.024% | -1.2% | 946 |
| MRO@2004-01-02 | MRO | 0.023% | 1.2% | 2454 |
| KNDI@2008-03-18 | KNDI | 0.023% | 1.2% | 1007 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00101 | 281.1% | -0.2840% | -1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00141 | 124.5% | 0.1760% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00104 | 168.1% | 0.1747% | 0.9% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00089 | 188.8% | 0.1678% | 0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00156 | 103.9% | -0.1624% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1569% | 0.8% |  |
| 2020-01-28 | DLPH@2011-11-17 | DLPH | -0.00213 | 59.8% | -0.1273% | -0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00063 | 199.7% | -0.1262% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00071 | 170.8% | -0.1220% | -0.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00177 | 68.6% | -0.1212% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.30 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **1,388**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
