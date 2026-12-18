# r2_pm6_id_mom_term__sign_xmom_w126

__sign_xmom over 6-1 months (balance and control both 6-1).

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.59 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.79 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -126% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 2.23 |
| IC t-stat (Newey-West, 10 lags) | 7.32 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 7.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.44 | 0.12 |
| residual Sharpe after momentum and reversal | 0.59 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.41 |
| rank IC x 100 | 0.44 | 0.51 |
| IC t-stat | 7.32 | 5.88 |
| P&L t-stat, gross, unsmoothed | 1.37 | 0.38 |
| Sharpe, gross, best-net half-life | 0.65 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.65 | **0.59** | 0.19 | -0.03 | 0.27 |
| unsmoothed (h0) | 0.44 | 0.33 | 0.15 | -0.01 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | -0.14 | 0.08 | -0.03 | -0.22 | 0.46 | 0.07 | 0.30 | 0.15 | -0.22 | -0.25 | -0.02 | -0.12 | 0.17 | 0.38 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.44 | -1.26% | 1.67% | 13.2% |
| 2 | -0.18 | 0.50 | -0.27% | 0.76% | 6.1% |
| 5 | 0.02 | 0.54 | 0.03% | 0.54% | 4.3% |
| 10 | 0.08 | 0.54 | 0.13% | 0.44% | 3.5% |
| 20 | 0.13 | 0.54 | 0.21% | 0.38% | 3.0% |
| 40 | 0.23 | 0.60 | 0.37% | 0.34% | 2.7% |
| 60 | 0.31 | 0.65 | 0.51% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.46 | 0.45 | 0.45 | 0.47 | 0.47 | 0.48 | 0.49 | 0.48 | 0.48 | 0.49 | 0.49 | 0.49 | 0.50 | 0.49 | 0.49 | 0.50 | 0.49 | 0.50 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 2.05 | 1.66 | 0.43 | -1.00 | 2.05 | 1.66 |
| 2013 | 0.11 | 0.92 | 0.45 | -0.54 | -2.35 | 0.92 | 0.45 |
| 2014 | 0.35 | 1.44 | 0.90 | 0.95 | -0.91 | 1.44 | 0.90 |
| 2015 | 0.75 | 1.47 | 1.12 | 1.48 | 0.26 | 1.47 | 1.12 |
| 2016 | 0.50 | 0.47 | 0.06 | 1.28 | -0.22 | 0.47 | 0.06 |
| 2017 | 0.41 | 0.49 | 0.08 | 0.61 | -0.81 | 0.49 | 0.08 |
| 2018 | 0.87 | 2.40 | 2.05 | 1.87 | 0.55 | 2.40 | 2.05 |
| 2019 | 0.45 | -0.91 | -1.22 | 0.71 | -0.64 | -0.91 | -1.22 |
| 2020 | 0.44 | 0.30 | 0.02 | -0.61 | -1.48 | 0.30 | 0.02 |
| 2021 | 0.31 | -0.54 | -0.81 | -0.82 | -1.90 | -0.54 | -0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.65

- Top 1% of name-days: -126% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.27% against 1.07%).
- Against the market: long side 0.33% a year (Sharpe 0.37), short side 0.73% (Sharpe 0.70; positive = its names lagged the market); long share 31%. Raw: long 8.20%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.57% | 0.67 | 0.34 |
| mid | 39% | 0.42% | 0.45 | 0.34 |
| high | 8% | 0.09% | 0.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.051% | -4.8% | 985 |
| BLNK@2018-02-14 | BLNK | -0.042% | -3.9% | 336 |
| AMC@2013-12-18 | AMC | -0.038% | -3.5% | 1491 |
| CLVS@2011-11-16 | CLVS | 0.032% | 3.0% | 1913 |
| UNFI@2004-01-02 | UNFI | 0.030% | 2.8% | 2517 |
| RUBI@2014-04-02 | MGNI | -0.030% | -2.8% | 944 |
| DVAX@2004-02-19 | DVAX | 0.028% | 2.6% | 1029 |
| MCP@2010-07-29 | MCP | 0.028% | 2.6% | 524 |
| RGEN@2004-01-02 | RGEN | 0.028% | 2.6% | 1911 |
| CTRN@2005-05-18 | CTRN | 0.027% | 2.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00115 | 199.7% | -0.2288% | -2.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00218 | 95.2% | -0.2077% | -1.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00186 | 109.7% | -0.2036% | -1.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00134 | 140.1% | -0.1872% | -1.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00226 | -81.2% | 0.1834% | 1.7% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1801% | -1.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00194 | 87.3% | -0.1690% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00114 | 146.0% | -0.1663% | -1.5% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00211 | 78.6% | 0.1661% | 1.5% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00264 | -62.9% | 0.1660% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -198% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.81% against 0.66%).
- Against the market: long side 0.10% a year (Sharpe 0.13), short side 0.53% (Sharpe 0.59; positive = its names lagged the market); long share 16%. Raw: long 7.97%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.16% | 0.20 | 0.34 |
| mid | 71% | 0.47% | 0.57 | 0.33 |
| high | 5% | 0.03% | 0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.039% | -6.0% | 2285 |
| RUBI@2014-04-02 | MGNI | -0.037% | -5.6% | 944 |
| ENPH@2012-03-30 | ENPH | 0.037% | 5.6% | 989 |
| BLNK@2018-02-14 | BLNK | -0.030% | -4.6% | 336 |
| CREE@2004-01-02 | WOLF | 0.028% | 4.3% | 2517 |
| DVAX@2004-02-19 | DVAX | 0.027% | 4.0% | 1029 |
| CLVS@2011-11-16 | CLVS | 0.024% | 3.7% | 1913 |
| RLGY@2012-10-11 | RLGY | -0.024% | -3.7% | 1722 |
| UNT@2004-01-02 | UNT | 0.024% | 3.6% | 1929 |
| RGEN@2004-01-02 | RGEN | 0.024% | 3.6% | 1911 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00091 | 199.7% | -0.1810% | -2.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00149 | 109.7% | -0.1629% | -2.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00116 | 140.1% | -0.1618% | -2.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00174 | 91.1% | -0.1584% | -2.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00120 | 121.7% | -0.1454% | -2.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00151 | 95.2% | -0.1440% | -2.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00163 | -81.2% | 0.1326% | 2.0% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00125 | 103.9% | -0.1295% | -2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00072 | 171.6% | -0.1238% | -1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00084 | 146.0% | -0.1230% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.52 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **6,092**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
