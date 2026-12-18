# r2_pa3_voltime_resid_s__etf_tri

__etf_tri0 on the ETF residual in trading time (x min(Vbar10 / dv, 3)).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.53 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.97 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.02 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 9.6% |
| cost-model cost a year | 2.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.92% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.64 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.83 | 0.60 |
| residual Sharpe after momentum and reversal | 0.53 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.67 |
| rank IC x 100 | 0.09 | 0.10 |
| IC t-stat | 1.02 | 0.92 |
| P&L t-stat, gross, unsmoothed | 2.03 | 1.64 |
| Sharpe, gross, best-net half-life | 0.90 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.10 |
| best-net half-life | 5 | 60 |
| style R² | 0.30 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.92 | **0.53** | 0.03 | 0.33 | 0.36 |
| unsmoothed (h0) | 0.83 | 0.36 | 0.04 | 0.42 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.24 | 0.02 | -0.10 | 0.09 | 0.15 | 0.05 | -0.50 | 0.10 | -0.08 | -0.02 | 0.10 | 0.02 | 0.06 | 0.05 | 0.30 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 0.83 | -1.87% | 3.53% | 28.0% |
| 2 | 0.00 | 0.92 | 0.01% | 1.63% | 12.9% |
| 5 | 0.11 | 0.90 | 0.21% | 1.21% | 9.6% |
| 10 | 0.03 | 0.76 | 0.05% | 1.05% | 8.3% |
| 20 | -0.07 | 0.63 | -0.13% | 0.96% | 7.6% |
| 40 | -0.05 | 0.62 | -0.09% | 0.90% | 7.2% |
| 60 | 0.04 | 0.67 | 0.07% | 0.88% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.13 | 0.17 | 0.16 | 0.18 | 0.17 | 0.14 | 0.13 | 0.11 | 0.12 | 0.13 | 0.11 | 0.13 | 0.11 | 0.12 | 0.10 | 0.07 | 0.03 | 0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -0.04 | -1.74 | -0.07 | -3.47 | 0.33 | -0.99 |
| 2013 | 0.11 | 1.08 | -0.82 | 1.42 | -2.53 | 0.78 | -0.65 |
| 2014 | 0.33 | 1.78 | 0.22 | 1.60 | -1.31 | 1.26 | -0.01 |
| 2015 | 0.30 | 1.59 | 0.02 | 1.76 | -1.41 | 0.82 | -0.36 |
| 2016 | -0.08 | 1.25 | -0.04 | 0.76 | -1.85 | 1.18 | 0.17 |
| 2017 | 0.15 | 0.86 | -0.82 | 0.84 | -2.47 | 0.89 | -0.43 |
| 2018 | 0.18 | 1.60 | 0.09 | 1.90 | -1.18 | 1.20 | 0.03 |
| 2019 | -0.46 | -0.33 | -1.66 | -1.14 | -3.76 | 0.26 | -0.80 |
| 2020 | 0.22 | 1.06 | 0.67 | 1.19 | 0.52 | 1.05 | 0.69 |
| 2021 | 0.37 | 2.07 | 1.10 | 1.69 | -0.09 | 2.14 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.92

- Top 1% of name-days: 35% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.92% against 1.88%).
- Against the market: long side 0.86% a year (Sharpe 0.86), short side 1.02% (Sharpe 0.88; positive = its names lagged the market); long share 46%. Raw: long 8.74%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.25% | 0.28 | 0.33 |
| mid | 40% | 0.75% | 0.81 | 0.33 |
| high | 46% | 0.87% | 0.95 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.056% | 3.0% | 2189 |
| PTCT@2013-06-20 | PTCT | 0.042% | 2.2% | 1777 |
| BZH@2004-01-02 | BZH | 0.033% | 1.7% | 2259 |
| GLNG@2004-01-02 | GLNG | 0.030% | 1.6% | 2517 |
| HP@2004-01-02 | HP | 0.029% | 1.5% | 2517 |
| OMER@2009-10-08 | OMER | -0.028% | -1.5% | 1694 |
| AXSM@2015-11-19 | AXSM | -0.028% | -1.5% | 647 |
| PRTA@2012-12-21 | PRTA | -0.026% | -1.4% | 1863 |
| SGMS@2004-01-02 | SGMS | 0.026% | 1.4% | 2517 |
| SINA@2004-01-02 |  | -0.025% | -1.3% | 2282 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00075 | 230.9% | -0.1742% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00120 | 112.2% | -0.1342% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00071 | 170.8% | 0.1219% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00120 | 99.8% | -0.1196% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00109 | 108.0% | -0.1173% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00039 | 295.4% | -0.1152% | -0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00109 | 103.9% | 0.1132% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00069 | 151.2% | -0.1048% | -0.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00121 | -85.4% | 0.1031% | 0.5% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 130.4% | 0.1011% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.94% against 1.91%).
- Against the market: long side 0.88% a year (Sharpe 0.77), short side 1.03% (Sharpe 0.81; positive = its names lagged the market); long share 46%. Raw: long 8.76%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.28% | 0.29 | 0.33 |
| mid | 42% | 0.81% | 0.79 | 0.33 |
| high | 43% | 0.82% | 0.82 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.035% | 1.8% | 2189 |
| PTCT@2013-06-20 | PTCT | 0.031% | 1.6% | 1773 |
| GLNG@2004-01-02 | GLNG | 0.030% | 1.6% | 2517 |
| BZH@2004-01-02 | BZH | 0.029% | 1.5% | 2259 |
| OMER@2009-10-08 | OMER | -0.029% | -1.5% | 1694 |
| LL@2007-11-09 | LL | 0.028% | 1.5% | 2075 |
| URI@2004-01-02 | URI | 0.026% | 1.3% | 2517 |
| INSM@2004-01-02 | INSM | 0.025% | 1.3% | 2002 |
| HP@2004-01-02 | HP | 0.025% | 1.3% | 2517 |
| CSTM@2013-05-23 | CSTM | 0.025% | 1.3% | 1558 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00079 | 170.8% | 0.1354% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00044 | 295.4% | -0.1296% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 130.4% | 0.1271% | 0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1228% | -0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00109 | 112.2% | -0.1220% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00111 | 99.8% | -0.1106% | -0.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00125 | -85.4% | 0.1069% | 0.6% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00098 | 108.0% | -0.1063% | -0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00068 | 151.2% | -0.1035% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00105 | 95.1% | -0.0994% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.05 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **10,040**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
