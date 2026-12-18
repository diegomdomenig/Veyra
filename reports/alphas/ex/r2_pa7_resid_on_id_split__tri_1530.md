# r2_pa7_resid_on_id_split__tri_1530

Minus the centred linear 60-session kernel of the intraday PCA residual, the open -> 15:30 residual of t as its newest day.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.41** |
| Sharpe, gross, unsmoothed | 1.33 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.14 / 1.05 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.47 / 1.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.23 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.35 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.68 |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 1.39% |
| daily turnover | 10.1% |
| cost-model cost a year | 2.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / 1.36% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.41 | 0.92 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.33 | 0.92 |
| residual Sharpe after momentum and reversal | 1.14 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 1.47 | 0.97 |
| rank IC x 100 | 0.33 | 0.33 |
| IC t-stat | 3.23 | 2.93 |
| P&L t-stat, gross, unsmoothed | 3.35 | 2.60 |
| Sharpe, gross, best-net half-life | 1.41 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.37 |
| best-net half-life | 5 | 10 |
| style R² | 0.43 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.41 | **1.14** | 0.04 | 0.33 | 0.37 |
| unsmoothed (h0) | 1.33 | 1.05 | 0.07 | 0.51 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.28 | 0.04 | -0.11 | 0.09 | 0.22 | 0.11 | -0.59 | 0.12 | -0.12 | -0.03 | 0.11 | 0.04 | 0.07 | 0.08 | 0.43 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 1.33 | -0.39% | 3.62% | 28.7% |
| 2 | 0.53 | 1.39 | 1.22% | 1.70% | 13.5% |
| 5 | 0.68 | 1.41 | 1.39% | 1.27% | 10.1% |
| 10 | 0.65 | 1.33 | 1.27% | 1.09% | 8.6% |
| 20 | 0.56 | 1.19 | 1.10% | 0.97% | 7.7% |
| 40 | 0.46 | 1.02 | 0.95% | 0.90% | 7.1% |
| 60 | 0.43 | 0.96 | 0.92% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.24 | 0.24 | 0.27 | 0.27 | 0.26 | 0.25 | 0.24 | 0.21 | 0.22 | 0.22 | 0.24 | 0.21 | 0.21 | 0.19 | 0.18 | 0.18 | 0.14 | 0.10 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.90 | 0.59 | 1.17 | -2.19 | 1.90 | 0.59 |
| 2013 | 0.26 | 1.72 | 0.25 | 2.09 | -1.61 | 1.72 | 0.25 |
| 2014 | 0.38 | 0.15 | -0.97 | 0.86 | -1.81 | 0.15 | -0.97 |
| 2015 | 0.38 | 1.01 | -0.17 | 2.08 | -1.02 | 1.01 | -0.17 |
| 2016 | 0.34 | 1.45 | 0.50 | 1.66 | -0.72 | 1.45 | 0.50 |
| 2017 | 0.44 | 1.53 | 0.16 | 1.69 | -1.76 | 1.53 | 0.16 |
| 2018 | 0.55 | 2.27 | 1.09 | 3.23 | 0.29 | 2.27 | 1.09 |
| 2019 | -0.13 | 0.40 | -0.75 | -0.29 | -3.09 | 0.40 | -0.75 |
| 2020 | 0.72 | 2.16 | 1.83 | 2.04 | 1.44 | 2.16 | 1.83 |
| 2021 | 0.38 | 2.64 | 1.90 | 1.85 | 0.40 | 2.64 | 1.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.41

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.47 (return a year 2.93% against 2.91%).
- Against the market: long side 1.54% a year (Sharpe 1.46), short side 1.36% (Sharpe 1.22; positive = its names lagged the market); long share 53%. Raw: long 9.42%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.95% | 1.03 | 0.32 |
| mid | 35% | 1.02% | 1.12 | 0.34 |
| high | 32% | 0.94% | 1.04 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.047% | 1.6% | 2517 |
| GME@2004-01-02 | GME | 0.040% | 1.4% | 2185 |
| INSM@2004-01-02 | INSM | 0.038% | 1.3% | 1987 |
| GLNG@2004-01-02 | GLNG | 0.032% | 1.1% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.031% | 1.1% | 1777 |
| MXWL@2004-01-02 | MXWL | -0.028% | -1.0% | 901 |
| TK@2004-01-02 | TK | -0.028% | -0.9% | 1742 |
| SEDG@2015-03-26 | SEDG | 0.027% | 0.9% | 1399 |
| CRR@2004-01-02 | CRR | -0.025% | -0.9% | 1721 |
| X@2004-01-02 | X | -0.025% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00116 | 170.8% | 0.1983% | 0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00151 | 103.9% | 0.1574% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1542% | -0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00095 | 151.2% | -0.1444% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00115 | 112.2% | -0.1286% | -0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00093 | 130.0% | 0.1209% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1144% | 0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00076 | 146.0% | 0.1109% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00059 | 171.6% | 0.1006% | 0.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00093 | 108.0% | -0.1000% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.33

- Top 1% of name-days: 43% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.39 (return a year 3.48% against 3.48%).
- Against the market: long side 1.89% a year (Sharpe 1.40), short side 1.58% (Sharpe 1.17; positive = its names lagged the market); long share 54%. Raw: long 9.78%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.22% | 1.21 | 0.32 |
| mid | 35% | 1.21% | 1.03 | 0.34 |
| high | 30% | 1.04% | 1.05 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.047% | 1.3% | 1981 |
| GLNG@2004-01-02 | GLNG | 0.037% | 1.1% | 2517 |
| TGI@2004-01-02 | TGI | 0.033% | 0.9% | 2517 |
| KMRT@2004-01-02 | SHLD | -0.031% | -0.9% | 1490 |
| GDOT@2010-07-22 | GDOT | 0.029% | 0.8% | 2517 |
| TK@2004-01-02 | TK | -0.027% | -0.8% | 1742 |
| CSTM@2013-05-23 | CSTM | 0.027% | 0.8% | 1554 |
| SEDG@2015-03-26 | SEDG | 0.027% | 0.8% | 1399 |
| MTW@2004-01-02 | MTW | 0.026% | 0.7% | 2314 |
| TGTX@2013-05-30 | TGTX | -0.025% | -0.7% | 1408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00108 | 170.8% | 0.1852% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00156 | 103.9% | 0.1621% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00085 | 151.2% | -0.1280% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00099 | 119.6% | 0.1181% | 0.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00103 | 112.2% | -0.1158% | -0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00087 | 124.5% | 0.1079% | 0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00111 | 95.1% | -0.1059% | -0.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00053 | 193.5% | 0.1023% | 0.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00063 | 146.0% | 0.0916% | 0.3% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00126 | 70.5% | 0.0891% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.28 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **21,254**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
