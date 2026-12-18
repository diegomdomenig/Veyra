# r2_pa3_voltime_resid_s__vclock

Minus an exponential memory of the daily PCA residual whose clock runs in volume: each session decays it by 0.5^(r / 10), r = dv / Vbar10 clipped to [1/3, 3] (heavy trading absorbs the pressure faster); over the residual sd.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.35** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.09 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.40 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.39 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.80 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.60 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 7.1% |
| cost-model cost a year | 2.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 1.22% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.35 | 1.30 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 1.18 | 1.04 |
| residual Sharpe after momentum and reversal | 1.09 | 1.19 |
| Sharpe, gross, returns clipped at ±30% | 1.40 | 1.32 |
| rank IC x 100 | 0.14 | 0.14 |
| IC t-stat | 1.39 | 1.38 |
| P&L t-stat, gross, unsmoothed | 2.80 | 2.65 |
| Sharpe, gross, best-net half-life | 1.32 | 1.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 | 0.75 |
| best-net half-life | 20 | 20 |
| style R² | 0.30 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.35 | **1.09** | 0.00 | 0.25 | 0.28 |
| unsmoothed (h0) | 1.18 | 0.86 | 0.05 | 0.49 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.31 | 0.08 | -0.10 | 0.04 | 0.25 | -0.01 | -0.44 | 0.07 | -0.22 | 0.07 | 0.15 | 0.09 | 0.08 | 0.05 | 0.30 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 1.18 | -1.76% | 4.25% | 33.7% |
| 2 | 0.20 | 1.28 | 0.42% | 1.95% | 15.5% |
| 5 | 0.48 | 1.34 | 0.90% | 1.37% | 10.9% |
| 10 | 0.60 | 1.35 | 1.07% | 1.09% | 8.7% |
| 20 | 0.67 | 1.32 | 1.19% | 0.90% | 7.1% |
| 40 | 0.67 | 1.23 | 1.19% | 0.77% | 6.1% |
| 60 | 0.63 | 1.16 | 1.14% | 0.70% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.16 | 0.17 | 0.13 | 0.13 | 0.16 | 0.15 | 0.16 | 0.14 | 0.16 | 0.17 | 0.15 | 0.16 | 0.09 | 0.10 | 0.09 | 0.07 | 0.05 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 1.86 | 0.83 | 2.52 | -1.47 | 2.11 | 1.28 |
| 2013 | 0.19 | 0.84 | -0.56 | 0.87 | -3.77 | 0.76 | -0.40 |
| 2014 | 0.05 | 0.04 | -0.89 | 0.05 | -2.92 | 0.07 | -0.71 |
| 2015 | 0.13 | -0.28 | -1.28 | 1.46 | -1.81 | -0.90 | -1.71 |
| 2016 | -0.06 | 1.37 | 0.45 | 0.32 | -2.80 | 1.59 | 0.80 |
| 2017 | 0.30 | 2.32 | 1.20 | 1.59 | -2.36 | 2.57 | 1.65 |
| 2018 | 0.13 | 0.18 | -0.79 | 2.11 | -1.09 | -0.30 | -1.10 |
| 2019 | -0.25 | 2.11 | 1.08 | 0.00 | -3.40 | 2.65 | 1.80 |
| 2020 | 0.40 | 2.22 | 1.85 | 1.94 | 1.13 | 2.18 | 1.83 |
| 2021 | 0.22 | 2.47 | 1.82 | 2.01 | 0.21 | 2.21 | 1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.35

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.40 (return a year 2.43% against 2.41%).
- Against the market: long side 1.11% a year (Sharpe 1.12), short side 1.31% (Sharpe 1.43; positive = its names lagged the market); long share 46%. Raw: long 8.98%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.76% | 0.92 | 0.33 |
| mid | 40% | 0.96% | 1.11 | 0.33 |
| high | 28% | 0.69% | 0.77 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.034% | 1.4% | 2517 |
| INSM@2004-01-02 | INSM | 0.030% | 1.3% | 2016 |
| AVII@2004-01-02 | SRPT | 0.024% | 1.0% | 2289 |
| NVAX@2004-01-02 | NVAX | 0.024% | 1.0% | 868 |
| MRNA@2018-12-07 | MRNA | 0.024% | 1.0% | 486 |
| WWE@2004-01-02 | WWE | -0.023% | -1.0% | 2517 |
| TRUP@2014-07-18 | TRUP | -0.023% | -0.9% | 907 |
| IMMU@2004-01-02 |  | 0.023% | 0.9% | 885 |
| MXWL@2004-01-02 | MXWL | -0.022% | -0.9% | 901 |
| AER@2006-11-21 | AER | 0.022% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00064 | 295.4% | -0.1884% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00079 | 230.9% | -0.1828% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00106 | 171.6% | 0.1812% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1557% | -0.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00135 | 95.9% | 0.1299% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1134% | 0.5% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00178 | 62.5% | 0.1116% | 0.5% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00182 | 59.9% | 0.1088% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00086 | 119.6% | 0.1024% | 0.4% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00132 | 74.6% | -0.0982% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.18

- Top 1% of name-days: 64% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 2.76% against 2.74%).
- Against the market: long side 1.51% a year (Sharpe 1.22), short side 1.24% (Sharpe 1.05; positive = its names lagged the market); long share 55%. Raw: long 9.39%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.78% | 0.83 | 0.33 |
| mid | 40% | 1.09% | 1.02 | 0.33 |
| high | 32% | 0.88% | 0.89 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.042% | 1.5% | 2011 |
| VECO@2004-01-02 | VECO | 0.031% | 1.1% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 1.1% | 2253 |
| MXWL@2004-01-02 | MXWL | -0.025% | -0.9% | 901 |
| GLNG@2004-01-02 | GLNG | 0.025% | 0.9% | 2517 |
| TK@2004-01-02 | TK | -0.024% | -0.9% | 1742 |
| HA@2004-01-02 | HA | -0.024% | -0.9% | 2331 |
| DSW@2005-06-29 | DBI | 0.024% | 0.9% | 2075 |
| TEX@2004-01-02 | TEX | 0.023% | 0.8% | 2517 |
| LL@2007-11-09 | LL | 0.023% | 0.8% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00090 | 170.8% | 0.1536% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00058 | 230.9% | -0.1331% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00106 | 119.6% | 0.1269% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00087 | 130.0% | -0.1125% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 130.4% | 0.1062% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00035 | 295.4% | -0.1038% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00107 | 95.1% | -0.1021% | -0.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00105 | 92.5% | 0.0969% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00049 | 193.5% | -0.0954% | -0.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00109 | -87.3% | -0.0954% | -0.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.08 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **11,678**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
