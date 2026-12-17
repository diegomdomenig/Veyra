# r2_pa3_voltime_resid_s__etf_tri

__etf_tri0 on the ETF residual in trading time (x min(Vbar10 / dv, 3)).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.55 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.97 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.98 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 9.6% |
| cost-model cost a year | 2.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.94% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.66 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.81 | 0.60 |
| residual Sharpe after momentum and reversal | 0.55 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.69 |
| rank IC x 100 | 0.09 | 0.10 |
| IC t-stat | 0.98 | 0.95 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.66 |
| Sharpe, gross, best-net half-life | 0.91 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.11 |
| best-net half-life | 5 | 5 |
| style R² | 0.31 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.92 | **0.55** | 0.03 | 0.33 | 0.36 |
| unsmoothed (h0) | 0.81 | 0.37 | 0.04 | 0.42 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.24 | 0.01 | -0.11 | 0.09 | 0.15 | 0.04 | -0.50 | 0.10 | -0.06 | -0.01 | 0.10 | 0.02 | 0.00 | 0.05 | 0.31 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.81 | -1.89% | 3.53% | 28.0% |
| 2 | 0.01 | 0.92 | 0.02% | 1.63% | 12.9% |
| 5 | 0.14 | 0.91 | 0.26% | 1.21% | 9.6% |
| 10 | 0.06 | 0.78 | 0.10% | 1.05% | 8.3% |
| 20 | -0.04 | 0.65 | -0.07% | 0.96% | 7.6% |
| 40 | -0.03 | 0.62 | -0.06% | 0.90% | 7.2% |
| 60 | 0.03 | 0.65 | 0.06% | 0.88% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.13 | 0.16 | 0.17 | 0.19 | 0.18 | 0.15 | 0.13 | 0.12 | 0.13 | 0.14 | 0.12 | 0.14 | 0.11 | 0.13 | 0.11 | 0.08 | 0.04 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | -0.06 | -1.75 | -0.13 | -3.53 | 0.39 | -0.95 |
| 2013 | 0.08 | 0.78 | -1.06 | 1.08 | -2.77 | 0.56 | -0.82 |
| 2014 | 0.30 | 1.84 | 0.24 | 1.63 | -1.38 | 1.33 | 0.04 |
| 2015 | 0.27 | 1.38 | -0.16 | 1.56 | -1.57 | 0.61 | -0.55 |
| 2016 | -0.09 | 1.12 | -0.16 | 0.63 | -1.96 | 1.03 | 0.03 |
| 2017 | 0.15 | 0.78 | -0.86 | 0.75 | -2.49 | 0.90 | -0.40 |
| 2018 | 0.22 | 1.80 | 0.29 | 2.07 | -1.01 | 1.41 | 0.26 |
| 2019 | -0.46 | -0.33 | -1.66 | -1.17 | -3.78 | 0.25 | -0.81 |
| 2020 | 0.25 | 1.12 | 0.73 | 1.22 | 0.56 | 1.12 | 0.78 |
| 2021 | 0.39 | 2.23 | 1.25 | 1.84 | 0.04 | 2.29 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.92

- Top 1% of name-days: 34% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.94% against 1.90%).
- Against the market: long side 0.86% a year (Sharpe 0.85), short side 1.03% (Sharpe 0.88; positive = its names lagged the market); long share 46%. Raw: long 8.72%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.28% | 0.30 | 0.33 |
| mid | 41% | 0.79% | 0.85 | 0.33 |
| high | 44% | 0.83% | 0.89 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.056% | 3.0% | 2189 |
| PTCT@2013-06-20 | PTCT | 0.042% | 2.2% | 1777 |
| BZH@2004-01-02 | BZH | 0.033% | 1.7% | 2259 |
| GLNG@2004-01-02 | GLNG | 0.030% | 1.6% | 2517 |
| HP@2004-01-02 | HP | 0.030% | 1.6% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.028% | -1.5% | 647 |
| OMER@2009-10-08 | OMER | -0.027% | -1.4% | 1694 |
| PRTA@2012-12-21 | PRTA | -0.026% | -1.4% | 1884 |
| SGMS@2004-01-02 | SGMS | 0.026% | 1.4% | 2517 |
| SINA@2004-01-02 |  | -0.026% | -1.4% | 2282 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00075 | 230.9% | -0.1723% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00118 | 112.2% | -0.1319% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00075 | 170.8% | 0.1279% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00121 | 99.8% | -0.1207% | -0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00079 | 151.2% | -0.1199% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00111 | 108.0% | -0.1194% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00040 | 295.4% | -0.1182% | -0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00107 | 103.9% | 0.1116% | 0.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00124 | -85.4% | 0.1054% | 0.6% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 130.4% | 0.1038% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.81

- Top 1% of name-days: 50% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.93% against 1.89%).
- Against the market: long side 0.87% a year (Sharpe 0.76), short side 1.02% (Sharpe 0.80; positive = its names lagged the market); long share 46%. Raw: long 8.73%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.27% | 0.27 | 0.33 |
| mid | 43% | 0.82% | 0.82 | 0.33 |
| high | 42% | 0.80% | 0.79 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.035% | 1.8% | 2189 |
| PTCT@2013-06-20 | PTCT | 0.030% | 1.6% | 1773 |
| GLNG@2004-01-02 | GLNG | 0.029% | 1.5% | 2517 |
| BZH@2004-01-02 | BZH | 0.029% | 1.5% | 2259 |
| OMER@2009-10-08 | OMER | -0.029% | -1.5% | 1694 |
| LL@2007-11-09 | LL | 0.029% | 1.5% | 2075 |
| URI@2004-01-02 | URI | 0.026% | 1.4% | 2517 |
| HP@2004-01-02 | HP | 0.026% | 1.4% | 2517 |
| INSM@2004-01-02 | INSM | 0.025% | 1.3% | 2002 |
| CSTM@2013-05-23 | CSTM | 0.025% | 1.3% | 1558 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00082 | 170.8% | 0.1404% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00046 | 295.4% | -0.1365% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 130.4% | 0.1297% | 0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1213% | -0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00107 | 112.2% | -0.1204% | -0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00077 | 151.2% | -0.1163% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00111 | 99.8% | -0.1111% | -0.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00128 | -85.4% | 0.1093% | 0.6% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00100 | 108.0% | -0.1078% | -0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00105 | 95.1% | -0.1000% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.05 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **2,942**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
