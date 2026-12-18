# r2_pa7_resid_on_id_split__tri_mkt

Control for __tri_l0: the same kernel of market-demeaned intraday returns.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.12** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.78 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.16 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.67 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 1.14% |
| daily turnover | 10.2% |
| cost-model cost a year | 3.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / 1.19% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 0.55 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.55 |
| residual Sharpe after momentum and reversal | 0.78 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 0.57 |
| rank IC x 100 | 0.27 | 0.27 |
| IC t-stat | 2.17 | 1.64 |
| P&L t-stat, gross, unsmoothed | 2.67 | 1.68 |
| Sharpe, gross, best-net half-life | 1.12 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.23 |
| best-net half-life | 5 | 60 |
| style R² | 0.33 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.12 | **0.78** | 0.07 | 0.34 | 0.30 |
| unsmoothed (h0) | 1.05 | 0.61 | 0.11 | 0.57 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.28 | 0.07 | -0.12 | 0.06 | 0.21 | 0.14 | -0.49 | 0.11 | -0.10 | -0.03 | 0.09 | 0.03 | 0.07 | 0.08 | 0.33 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 1.05 | -0.96% | 3.71% | 29.5% |
| 2 | 0.34 | 1.12 | 0.87% | 1.74% | 13.8% |
| 5 | 0.48 | 1.12 | 1.14% | 1.29% | 10.2% |
| 10 | 0.45 | 1.03 | 1.05% | 1.09% | 8.7% |
| 20 | 0.39 | 0.90 | 0.91% | 0.97% | 7.7% |
| 40 | 0.32 | 0.77 | 0.79% | 0.89% | 7.1% |
| 60 | 0.29 | 0.72 | 0.75% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.29 | 0.30 | 0.29 | 0.31 | 0.29 | 0.27 | 0.24 | 0.22 | 0.25 | 0.28 | 0.25 | 0.27 | 0.25 | 0.22 | 0.23 | 0.22 | 0.17 | 0.10 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 1.68 | 0.56 | 1.27 | -1.73 | 1.68 | 0.56 |
| 2013 | 0.22 | 1.18 | -0.14 | 1.83 | -1.48 | 1.18 | -0.14 |
| 2014 | 0.20 | -1.11 | -1.97 | -0.38 | -2.50 | -1.11 | -1.97 |
| 2015 | 0.19 | 0.63 | -0.19 | 0.96 | -1.25 | 0.63 | -0.19 |
| 2016 | 0.11 | 0.59 | -0.12 | 0.14 | -1.70 | 0.59 | -0.12 |
| 2017 | 0.50 | 1.42 | 0.24 | 1.34 | -1.33 | 1.42 | 0.24 |
| 2018 | 0.38 | 1.29 | 0.40 | 1.84 | -0.43 | 1.29 | 0.40 |
| 2019 | 0.09 | 1.71 | 0.89 | 0.32 | -1.74 | 1.71 | 0.89 |
| 2020 | 0.61 | 1.83 | 1.51 | 1.99 | 1.38 | 1.83 | 1.51 |
| 2021 | 0.46 | 2.10 | 1.56 | 1.59 | 0.37 | 2.10 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.12

- Top 1% of name-days: 49% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 2.72% against 2.67%).
- Against the market: long side 1.49% a year (Sharpe 1.22), short side 1.19% (Sharpe 0.92; positive = its names lagged the market); long share 56%. Raw: long 9.36%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.80% | 0.83 | 0.34 |
| mid | 36% | 0.95% | 0.94 | 0.34 |
| high | 35% | 0.92% | 0.78 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.050% | 1.9% | 2189 |
| TGI@2004-01-02 | TGI | 0.045% | 1.7% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.033% | -1.3% | 901 |
| INSM@2004-01-02 | INSM | 0.031% | 1.1% | 2007 |
| CONN@2004-01-02 | CONN | 0.028% | 1.1% | 1921 |
| OLG@2004-01-02 | BRS | 0.028% | 1.0% | 1742 |
| FSLR@2006-11-17 | FSLR | -0.027% | -1.0% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.027% | 1.0% | 1401 |
| TK@2004-01-02 | TK | -0.027% | -1.0% | 1742 |
| LXU@2004-01-02 | LXU | -0.027% | -1.0% | 1592 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00090 | 170.8% | 0.1541% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00118 | 130.0% | 0.1535% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00093 | 151.2% | -0.1404% | -0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00120 | 103.9% | 0.1252% | 0.5% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00163 | -74.4% | -0.1211% | -0.5% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00179 | 65.2% | -0.1164% | -0.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00184 | 60.8% | -0.1117% | -0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00101 | 108.0% | -0.1095% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00037 | 295.4% | -0.1083% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00062 | 171.6% | 0.1063% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.05

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 3.02% against 3.01%).
- Against the market: long side 1.63% a year (Sharpe 1.13), short side 1.38% (Sharpe 0.90; positive = its names lagged the market); long share 54%. Raw: long 9.51%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.77% | 0.75 | 0.34 |
| mid | 37% | 1.12% | 0.94 | 0.34 |
| high | 37% | 1.12% | 0.87 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.049% | 1.6% | 2002 |
| TGI@2004-01-02 | TGI | 0.039% | 1.3% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.033% | 1.1% | 2517 |
| TK@2004-01-02 | TK | -0.032% | -1.1% | 1742 |
| MXWL@2004-01-02 | MXWL | -0.032% | -1.1% | 901 |
| PCR@2004-01-02 | TPC | 0.031% | 1.0% | 2517 |
| CSTM@2013-05-23 | CSTM | 0.030% | 1.0% | 1558 |
| LXU@2004-01-02 | LXU | -0.028% | -0.9% | 1592 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 0.9% | 2235 |
| PTLA@2013-05-22 | PTLA | 0.027% | 0.9% | 1328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00109 | 170.8% | 0.1855% | 0.6% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00228 | 52.8% | -0.1203% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1158% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00106 | 108.0% | -0.1141% | -0.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00131 | -85.4% | 0.1121% | 0.4% | yes |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00150 | -74.4% | -0.1113% | -0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00073 | 151.2% | -0.1111% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00111 | 95.1% | -0.1059% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 130.4% | 0.1045% | 0.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00080 | 130.0% | 0.1040% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.22 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **21,660**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
