# r2_pa3_voltime_resid_s__sqrt_exj

__sqrt with no position for 5 sessions after a JUMP day ([exJ]).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.43** |
| Sharpe, gross, unsmoothed | 1.28 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.22 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.50 / 1.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.24 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 7.9% |
| cost-model cost a year | 2.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 1.05% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.43 | 1.32 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.28 | 1.14 |
| residual Sharpe after momentum and reversal | 1.22 | 1.21 |
| Sharpe, gross, returns clipped at ±30% | 1.50 | 1.39 |
| rank IC x 100 | 0.11 | 0.13 |
| IC t-stat | 1.41 | 1.52 |
| P&L t-stat, gross, unsmoothed | 3.24 | 3.19 |
| Sharpe, gross, best-net half-life | 1.10 | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.47 |
| best-net half-life | 20 | 10 |
| style R² | 0.26 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.43 | **1.22** | -0.01 | 0.24 | 0.31 |
| unsmoothed (h0) | 1.28 | 1.02 | 0.01 | 0.26 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.28 | -0.00 | -0.11 | 0.06 | 0.15 | -0.15 | -0.39 | -0.03 | -0.19 | 0.08 | 0.16 | 0.15 | 0.04 | -0.05 | 0.26 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.47 | 1.28 | -2.51% | 4.44% | 35.3% |
| 2 | -0.04 | 1.43 | -0.06% | 2.09% | 16.6% |
| 5 | 0.28 | 1.38 | 0.44% | 1.46% | 11.6% |
| 10 | 0.36 | 1.25 | 0.58% | 1.18% | 9.4% |
| 20 | 0.36 | 1.10 | 0.61% | 1.00% | 7.9% |
| 40 | 0.33 | 0.94 | 0.61% | 0.87% | 6.9% |
| 60 | 0.30 | 0.85 | 0.58% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.15 | 0.20 | 0.19 | 0.18 | 0.16 | 0.15 | 0.14 | 0.12 | 0.16 | 0.15 | 0.08 | 0.07 | 0.02 | 0.03 | 0.03 | 0.03 | -0.04 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.34 | -0.74 | 1.24 | -2.99 | 2.04 | 1.06 |
| 2013 | 0.26 | 1.52 | -1.01 | 1.92 | -3.05 | 0.78 | -0.48 |
| 2014 | 0.27 | 0.74 | -1.15 | 0.80 | -2.85 | -0.89 | -1.72 |
| 2015 | 0.20 | 1.74 | -0.34 | 1.95 | -2.05 | -0.48 | -1.44 |
| 2016 | -0.09 | 0.53 | -1.16 | 0.10 | -3.23 | 1.71 | 0.77 |
| 2017 | 0.42 | 2.20 | -0.09 | 2.11 | -2.64 | 3.16 | 2.00 |
| 2018 | 0.23 | 1.89 | 0.11 | 2.52 | -0.96 | 0.01 | -0.94 |
| 2019 | -0.37 | 0.36 | -1.63 | -0.37 | -4.40 | 1.35 | 0.39 |
| 2020 | 0.11 | 1.62 | 0.90 | 1.39 | 0.12 | 1.39 | 1.03 |
| 2021 | 0.12 | 3.16 | 1.87 | 2.57 | 0.13 | 2.79 | 2.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.43

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.50 (return a year 2.31% against 2.28%).
- Against the market: long side 1.12% a year (Sharpe 1.27), short side 1.16% (Sharpe 1.38; positive = its names lagged the market); long share 49%. Raw: long 8.97%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.65% | 0.79 | 0.34 |
| mid | 41% | 0.93% | 1.16 | 0.33 |
| high | 30% | 0.69% | 0.85 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.038% | 1.7% | 2055 |
| ICPT@2004-01-02 | ICPT | -0.030% | -1.3% | 2014 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 1.2% | 2331 |
| TGI@2004-01-02 | TGI | 0.028% | 1.2% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.028% | -1.2% | 1928 |
| SMTC@2004-01-02 | SMTC | 0.028% | 1.2% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.027% | 1.2% | 984 |
| SNTA@2007-02-06 | MDGL | 0.026% | 1.1% | 1316 |
| HRTX@2014-01-23 | HRTX | 0.025% | 1.1% | 1616 |
| CONN@2004-01-02 | CONN | 0.025% | 1.1% | 1970 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00101 | 281.1% | -0.2848% | -1.3% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00084 | 229.0% | -0.1929% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00082 | 171.6% | 0.1401% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 130.4% | 0.1379% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00089 | 151.2% | -0.1340% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1234% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00108 | 112.2% | -0.1212% | -0.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00150 | 76.2% | 0.1142% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00076 | 146.0% | 0.1104% | 0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00117 | 92.6% | -0.1086% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.28

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 2.24% against 2.19%).
- Against the market: long side 1.11% a year (Sharpe 1.18), short side 1.08% (Sharpe 1.20; positive = its names lagged the market); long share 51%. Raw: long 8.96%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.73% | 0.85 | 0.34 |
| mid | 33% | 0.73% | 0.88 | 0.33 |
| high | 33% | 0.73% | 0.86 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.036% | 1.6% | 2238 |
| INSM@2004-01-02 | INSM | 0.036% | 1.6% | 1990 |
| NVAX@2004-01-02 | NVAX | 0.033% | 1.5% | 941 |
| ICPT@2004-01-02 | ICPT | -0.030% | -1.4% | 1930 |
| SNTA@2007-02-06 | MDGL | 0.029% | 1.3% | 1244 |
| TK@2004-01-02 | TK | -0.026% | -1.2% | 1672 |
| SNCR@2006-06-15 | SNCR | -0.026% | -1.2% | 1485 |
| CSTM@2013-05-23 | CSTM | 0.026% | 1.2% | 1650 |
| LL@2007-11-09 | LL | 0.026% | 1.2% | 1952 |
| TEX@2004-01-02 | TEX | 0.026% | 1.2% | 2400 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00096 | 281.1% | -0.2700% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00072 | 229.0% | -0.1638% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1543% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00085 | 170.8% | 0.1455% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 130.4% | 0.1400% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1250% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00071 | 168.1% | 0.1190% | 0.5% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00151 | 76.6% | 0.1154% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00066 | 171.6% | 0.1127% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00098 | 112.2% | -0.1105% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.06 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **3,222**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
