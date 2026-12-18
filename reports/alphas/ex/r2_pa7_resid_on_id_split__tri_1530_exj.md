# r2_pa7_resid_on_id_split__tri_1530_exj

__tri_1530 with no position for 5 sessions after a JUMP day ([exJ]).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.44** |
| Sharpe, gross, unsmoothed | 1.35 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.18 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.50 / 1.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 3.20 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.39 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.68 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 1.38% |
| daily turnover | 10.4% |
| cost-model cost a year | 2.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 1.38% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.44 | 0.94 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.35 | 0.94 |
| residual Sharpe after momentum and reversal | 1.18 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 1.50 | 1.00 |
| rank IC x 100 | 0.31 | 0.31 |
| IC t-stat | 3.20 | 2.93 |
| P&L t-stat, gross, unsmoothed | 3.39 | 2.66 |
| Sharpe, gross, best-net half-life | 1.44 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.39 |
| best-net half-life | 5 | 60 |
| style R² | 0.42 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.44 | **1.18** | 0.05 | 0.32 | 0.36 |
| unsmoothed (h0) | 1.35 | 1.07 | 0.07 | 0.49 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.28 | 0.04 | -0.11 | 0.09 | 0.22 | 0.11 | -0.58 | 0.12 | -0.12 | -0.04 | 0.10 | 0.03 | 0.07 | 0.09 | 0.42 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 1.35 | -0.59% | 3.79% | 30.1% |
| 2 | 0.52 | 1.43 | 1.18% | 1.79% | 14.2% |
| 5 | 0.68 | 1.44 | 1.38% | 1.31% | 10.4% |
| 10 | 0.65 | 1.35 | 1.25% | 1.10% | 8.7% |
| 20 | 0.57 | 1.20 | 1.08% | 0.97% | 7.7% |
| 40 | 0.49 | 1.07 | 0.96% | 0.88% | 7.0% |
| 60 | 0.45 | 1.00 | 0.89% | 0.84% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.23 | 0.24 | 0.27 | 0.26 | 0.25 | 0.25 | 0.23 | 0.21 | 0.22 | 0.21 | 0.24 | 0.20 | 0.21 | 0.18 | 0.16 | 0.15 | 0.12 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 1.92 | 0.57 | 1.04 | -2.54 | 1.92 | 0.57 |
| 2013 | 0.30 | 1.89 | 0.37 | 2.64 | -1.20 | 1.89 | 0.37 |
| 2014 | 0.32 | 0.10 | -1.07 | 0.80 | -2.02 | 0.10 | -1.07 |
| 2015 | 0.36 | 1.09 | -0.13 | 2.06 | -1.26 | 1.09 | -0.13 |
| 2016 | 0.37 | 1.49 | 0.51 | 1.70 | -0.79 | 1.49 | 0.51 |
| 2017 | 0.47 | 1.48 | 0.07 | 1.73 | -1.91 | 1.48 | 0.07 |
| 2018 | 0.44 | 2.25 | 1.05 | 2.85 | -0.17 | 2.25 | 1.05 |
| 2019 | -0.09 | 0.64 | -0.54 | -0.13 | -3.10 | 0.64 | -0.54 |
| 2020 | 0.62 | 2.14 | 1.81 | 2.01 | 1.38 | 2.14 | 1.81 |
| 2021 | 0.39 | 2.70 | 1.92 | 2.00 | 0.39 | 2.70 | 1.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.44

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.50 (return a year 2.95% against 2.93%).
- Against the market: long side 1.55% a year (Sharpe 1.45), short side 1.38% (Sharpe 1.27; positive = its names lagged the market); long share 53%. Raw: long 9.43%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.91% | 1.01 | 0.32 |
| mid | 36% | 1.04% | 1.15 | 0.34 |
| high | 33% | 0.98% | 1.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.043% | 1.5% | 2180 |
| TGI@2004-01-02 | TGI | 0.043% | 1.5% | 2517 |
| INSM@2004-01-02 | INSM | 0.038% | 1.3% | 1987 |
| PTCT@2013-06-20 | PTCT | 0.034% | 1.2% | 1777 |
| GLNG@2004-01-02 | GLNG | 0.030% | 1.0% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.028% | 1.0% | 1399 |
| CONN@2004-01-02 | CONN | 0.027% | 0.9% | 1902 |
| TK@2004-01-02 | TK | -0.027% | -0.9% | 1742 |
| CRR@2004-01-02 | CRR | -0.026% | -0.9% | 1721 |
| MXWL@2004-01-02 | MXWL | -0.026% | -0.9% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00107 | 170.8% | 0.1822% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00055 | 295.4% | -0.1628% | -0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00097 | 151.2% | -0.1470% | -0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00136 | 103.9% | 0.1419% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00120 | 112.2% | -0.1350% | -0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00093 | 130.0% | 0.1211% | 0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00078 | 146.0% | 0.1137% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00093 | 119.6% | 0.1110% | 0.4% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00144 | -74.4% | -0.1073% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00084 | 124.5% | 0.1049% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.35

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.41 (return a year 3.45% against 3.45%).
- Against the market: long side 1.89% a year (Sharpe 1.37), short side 1.56% (Sharpe 1.22; positive = its names lagged the market); long share 55%. Raw: long 9.78%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.17% | 1.17 | 0.32 |
| mid | 35% | 1.22% | 1.05 | 0.34 |
| high | 30% | 1.05% | 1.07 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.047% | 1.4% | 1934 |
| GLNG@2004-01-02 | GLNG | 0.036% | 1.1% | 2452 |
| KMRT@2004-01-02 | SHLD | -0.030% | -0.9% | 1439 |
| TK@2004-01-02 | TK | -0.029% | -0.9% | 1690 |
| GDOT@2010-07-22 | GDOT | 0.028% | 0.8% | 2382 |
| GME@2004-01-02 | GME | 0.028% | 0.8% | 2053 |
| CSTM@2013-05-23 | CSTM | 0.028% | 0.8% | 1509 |
| SEDG@2015-03-26 | SEDG | 0.027% | 0.8% | 1334 |
| TGI@2004-01-02 | TGI | 0.027% | 0.8% | 2408 |
| LPSN@2004-01-02 | LPSN | -0.026% | -0.8% | 2393 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00116 | 170.8% | 0.1978% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00162 | 103.9% | 0.1681% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00086 | 151.2% | -0.1295% | -0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00112 | 112.2% | -0.1259% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1203% | 0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00092 | 124.5% | 0.1142% | 0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00115 | 95.1% | -0.1097% | -0.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00054 | 193.5% | 0.1041% | 0.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00063 | 146.0% | 0.0925% | 0.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00077 | 120.1% | -0.0924% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.29 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **22,472**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
