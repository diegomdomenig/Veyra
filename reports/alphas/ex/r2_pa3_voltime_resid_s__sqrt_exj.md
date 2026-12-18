# r2_pa3_voltime_resid_s__sqrt_exj

__sqrt with no position for 5 sessions after a JUMP day ([exJ]).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.43** |
| Sharpe, gross, unsmoothed | 1.30 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.20 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.49 / 1.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.26 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.11 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 9.4% |
| cost-model cost a year | 2.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 1.09% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.43 | 1.34 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.30 | 1.25 |
| residual Sharpe after momentum and reversal | 1.20 | 1.20 |
| Sharpe, gross, returns clipped at ±30% | 1.49 | 1.40 |
| rank IC x 100 | 0.10 | 0.12 |
| IC t-stat | 1.26 | 1.47 |
| P&L t-stat, gross, unsmoothed | 3.11 | 3.17 |
| Sharpe, gross, best-net half-life | 1.18 | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.40 |
| best-net half-life | 10 | 10 |
| style R² | 0.26 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.43 | **1.20** | -0.01 | 0.24 | 0.31 |
| unsmoothed (h0) | 1.30 | 1.03 | 0.00 | 0.30 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.28 | -0.01 | -0.10 | 0.06 | 0.17 | -0.07 | -0.42 | 0.03 | -0.19 | 0.08 | 0.14 | 0.13 | 0.11 | -0.01 | 0.26 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.36 | 1.30 | -2.39% | 4.43% | 35.2% |
| 2 | -0.02 | 1.43 | -0.03% | 2.09% | 16.6% |
| 5 | 0.25 | 1.34 | 0.39% | 1.46% | 11.6% |
| 10 | 0.29 | 1.18 | 0.47% | 1.18% | 9.4% |
| 20 | 0.28 | 1.01 | 0.48% | 1.00% | 7.9% |
| 40 | 0.27 | 0.88 | 0.49% | 0.87% | 6.9% |
| 60 | 0.26 | 0.81 | 0.52% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.14 | 0.17 | 0.16 | 0.17 | 0.15 | 0.13 | 0.12 | 0.10 | 0.14 | 0.13 | 0.08 | 0.08 | 0.02 | 0.01 | 0.01 | 0.02 | -0.05 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 1.44 | -0.66 | 1.40 | -2.85 | 1.97 | 0.79 |
| 2013 | 0.28 | 1.79 | -0.79 | 2.16 | -2.84 | 0.83 | -0.73 |
| 2014 | 0.17 | 0.37 | -1.54 | 0.47 | -3.17 | -0.57 | -1.67 |
| 2015 | 0.21 | 1.80 | -0.30 | 2.04 | -2.01 | 0.03 | -1.18 |
| 2016 | -0.05 | 0.74 | -1.07 | 0.47 | -3.09 | 1.44 | 0.35 |
| 2017 | 0.41 | 2.24 | -0.02 | 2.31 | -2.48 | 2.84 | 1.52 |
| 2018 | 0.23 | 1.86 | 0.10 | 2.60 | -0.90 | 0.77 | -0.31 |
| 2019 | -0.41 | 0.30 | -1.64 | -0.56 | -4.53 | 0.99 | -0.15 |
| 2020 | 0.07 | 1.69 | 1.01 | 1.54 | 0.36 | 1.41 | 0.97 |
| 2021 | 0.13 | 3.04 | 1.72 | 2.37 | -0.11 | 2.77 | 1.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.43

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.49 (return a year 2.32% against 2.31%).
- Against the market: long side 1.12% a year (Sharpe 1.26), short side 1.19% (Sharpe 1.40; positive = its names lagged the market); long share 48%. Raw: long 9.00%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.60% | 0.66 | 0.34 |
| mid | 39% | 0.90% | 1.12 | 0.33 |
| high | 35% | 0.81% | 1.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.038% | 1.6% | 2055 |
| TGI@2004-01-02 | TGI | 0.031% | 1.3% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.031% | -1.3% | 2014 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 1.2% | 2331 |
| SMTC@2004-01-02 | SMTC | 0.026% | 1.1% | 2517 |
| WRLD@2004-01-02 | WRLD | 0.025% | 1.1% | 2517 |
| HRTX@2014-01-23 | HRTX | 0.025% | 1.1% | 1616 |
| CONN@2004-01-02 | CONN | 0.025% | 1.1% | 1970 |
| GME@2004-01-02 | GME | 0.025% | 1.1% | 2285 |
| SNTA@2007-02-06 | MDGL | 0.024% | 1.1% | 1316 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00103 | 281.1% | -0.2885% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1362% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00079 | 171.6% | 0.1347% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00083 | 151.2% | -0.1259% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00074 | 168.1% | 0.1249% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1244% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00088 | 140.1% | 0.1237% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00107 | 112.2% | -0.1199% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00087 | 124.5% | 0.1089% | 0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00116 | 92.6% | -0.1072% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.30

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.37 (return a year 2.32% against 2.30%).
- Against the market: long side 1.19% a year (Sharpe 1.22), short side 1.11% (Sharpe 1.22; positive = its names lagged the market); long share 52%. Raw: long 9.07%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.57% | 0.60 | 0.34 |
| mid | 37% | 0.84% | 1.02 | 0.33 |
| high | 39% | 0.88% | 1.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.036% | 1.6% | 1993 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 1.3% | 2236 |
| NVAX@2004-01-02 | NVAX | 0.028% | 1.2% | 936 |
| TEX@2004-01-02 | TEX | 0.028% | 1.2% | 2407 |
| ICPT@2012-10-11 | ICPT | -0.028% | -1.2% | 1925 |
| TGI@2004-01-02 | TGI | 0.027% | 1.2% | 2356 |
| SNTA@2007-02-06 | MDGL | 0.027% | 1.2% | 1247 |
| WATT@2014-03-28 | WATT | 0.027% | 1.2% | 632 |
| SNCR@2006-06-15 | SNCR | -0.026% | -1.1% | 1485 |
| LL@2007-11-09 | LL | 0.025% | 1.1% | 1949 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00097 | 281.1% | -0.2717% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00093 | 168.1% | 0.1565% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00104 | 145.0% | 0.1504% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00105 | 130.4% | 0.1373% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00079 | 170.8% | 0.1354% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00106 | 119.6% | 0.1267% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00054 | 199.7% | -0.1081% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00096 | 112.2% | -0.1072% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00062 | 171.6% | 0.1063% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00111 | 95.1% | -0.1053% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.05 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **10,908**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
