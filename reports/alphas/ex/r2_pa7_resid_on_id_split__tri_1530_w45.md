# r2_pa7_resid_on_id_split__tri_1530_w45

__tri_1530 with a 45-session kernel (plateau check).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.37** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.08 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.42 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 2.92 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.85 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 1.32% |
| daily turnover | 8.9% |
| cost-model cost a year | 2.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 1.41% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.37 | 0.98 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | 1.13 | 0.82 |
| residual Sharpe after momentum and reversal | 1.08 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 1.42 | 1.02 |
| rank IC x 100 | 0.30 | 0.28 |
| IC t-stat | 2.92 | 2.53 |
| P&L t-stat, gross, unsmoothed | 2.85 | 2.24 |
| Sharpe, gross, best-net half-life | 1.29 | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.50 |
| best-net half-life | 40 | 60 |
| style R² | 0.35 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.37 | **1.08** | 0.05 | 0.30 | 0.34 |
| unsmoothed (h0) | 1.13 | 0.74 | 0.10 | 0.52 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.29 | 0.05 | -0.12 | 0.07 | 0.22 | 0.08 | -0.50 | 0.06 | -0.13 | -0.01 | 0.13 | 0.07 | 0.11 | 0.06 | 0.35 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 1.13 | -1.46% | 4.18% | 33.2% |
| 2 | 0.20 | 1.19 | 0.44% | 2.02% | 16.0% |
| 5 | 0.42 | 1.30 | 0.87% | 1.54% | 12.2% |
| 10 | 0.56 | 1.37 | 1.11% | 1.34% | 10.6% |
| 20 | 0.62 | 1.35 | 1.23% | 1.21% | 9.6% |
| 40 | 0.63 | 1.29 | 1.32% | 1.12% | 8.9% |
| 60 | 0.63 | 1.24 | 1.36% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.19 | 0.18 | 0.18 | 0.19 | 0.15 | 0.14 | 0.11 | 0.10 | 0.12 | 0.15 | 0.12 | 0.10 | 0.09 | 0.09 | 0.10 | 0.12 | 0.09 | 0.12 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 1.14 | -0.23 | 0.28 | -3.94 | 2.36 | 1.39 |
| 2013 | 0.04 | 1.12 | -0.40 | 1.09 | -3.36 | 1.37 | 0.24 |
| 2014 | 0.48 | 0.45 | -0.71 | 1.80 | -1.12 | -0.90 | -1.72 |
| 2015 | 0.32 | 1.26 | 0.03 | 1.64 | -1.85 | 0.56 | -0.33 |
| 2016 | 0.07 | 1.68 | 0.67 | 1.13 | -1.80 | 1.95 | 1.18 |
| 2017 | 0.48 | 1.22 | -0.19 | 1.59 | -2.24 | 1.66 | 0.59 |
| 2018 | 0.38 | 2.08 | 0.83 | 2.12 | -1.23 | 1.23 | 0.28 |
| 2019 | 0.25 | 0.95 | -0.27 | 1.19 | -2.07 | 1.21 | 0.25 |
| 2020 | 0.58 | 1.88 | 1.52 | 1.41 | 0.73 | 1.68 | 1.37 |
| 2021 | 0.58 | 2.69 | 1.93 | 2.01 | 0.47 | 2.47 | 1.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.37

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.42 (return a year 2.71% against 2.70%).
- Against the market: long side 1.34% a year (Sharpe 1.29), short side 1.35% (Sharpe 1.26; positive = its names lagged the market); long share 50%. Raw: long 9.22%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.88% | 0.99 | 0.33 |
| mid | 32% | 0.87% | 0.96 | 0.34 |
| high | 35% | 0.95% | 1.05 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.045% | 1.7% | 2517 |
| INSM@2004-01-02 | INSM | 0.041% | 1.5% | 1999 |
| MXWL@2004-01-02 | MXWL | -0.037% | -1.4% | 901 |
| GBX@2004-01-02 | GBX | 0.033% | 1.2% | 2517 |
| X@2004-01-02 | X | -0.032% | -1.2% | 2517 |
| LPSN@2004-01-02 | LPSN | -0.031% | -1.1% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.031% | 1.1% | 2517 |
| TK@2004-01-02 | TK | -0.028% | -1.0% | 1742 |
| ENPH@2012-03-30 | ENPH | 0.027% | 1.0% | 869 |
| KRA@2009-12-17 | KRA | -0.026% | -1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00119 | 170.8% | 0.2035% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00061 | 295.4% | -0.1813% | -0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00131 | 124.5% | 0.1635% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00147 | 103.9% | 0.1531% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00055 | 230.9% | -0.1263% | -0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00081 | 151.2% | -0.1232% | -0.5% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00186 | 65.2% | -0.1215% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00100 | 119.6% | 0.1201% | 0.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00124 | 95.9% | 0.1189% | 0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00081 | 146.0% | 0.1187% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.13

- Top 1% of name-days: 45% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 2.94% against 2.97%).
- Against the market: long side 1.48% a year (Sharpe 1.08), short side 1.50% (Sharpe 1.10; positive = its names lagged the market); long share 50%. Raw: long 9.36%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.02% | 0.99 | 0.32 |
| mid | 39% | 1.15% | 0.97 | 0.34 |
| high | 27% | 0.80% | 0.79 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.033% | 1.1% | 1993 |
| KMRT@2004-01-02 | SHLD | -0.032% | -1.1% | 1490 |
| X@2004-01-02 | X | -0.030% | -1.0% | 2517 |
| TGTX@2013-05-30 | TGTX | -0.029% | -1.0% | 1444 |
| GCO@2004-01-02 | GCO | 0.028% | 1.0% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.028% | -0.9% | 901 |
| URI@2004-01-02 | URI | 0.027% | 0.9% | 2517 |
| MRC@2012-04-12 | MRC | 0.027% | 0.9% | 1725 |
| GBX@2004-01-02 | GBX | 0.027% | 0.9% | 2517 |
| CLB@2004-01-02 | CLB | -0.025% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00093 | 170.8% | 0.1591% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00120 | 95.2% | -0.1140% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00091 | 124.5% | 0.1137% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00118 | 95.1% | -0.1122% | -0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00107 | 103.9% | 0.1112% | 0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00062 | 168.1% | -0.1041% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00060 | 171.6% | -0.1029% | -0.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00111 | 91.1% | -0.1010% | -0.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00085 | 114.4% | 0.0973% | 0.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00105 | 92.5% | 0.0972% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.34 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **22,696**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
