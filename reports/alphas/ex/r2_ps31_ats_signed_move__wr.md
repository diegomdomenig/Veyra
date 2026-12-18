# r2_ps31_ats_signed_move__wr

Reversal tilted by the rank of the regular-hours trade size, to t-1: -sum 2^-j z (1 - 2 R(tsz)).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.70 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.97 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.46 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.99 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 19.4% |
| cost-model cost a year | 6.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / 0.87% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.78 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.85 | 0.59 |
| residual Sharpe after momentum and reversal | 0.70 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.79 |
| rank IC x 100 | 0.06 | 0.14 |
| IC t-stat | 0.46 | 0.75 |
| P&L t-stat, gross, unsmoothed | 2.17 | 1.81 |
| Sharpe, gross, best-net half-life | 0.62 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.64 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.96 | **0.70** | -0.03 | 0.88 | 0.89 |
| unsmoothed (h0) | 0.85 | 0.38 | 0.00 | 0.64 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.36 | 0.06 | -0.11 | 0.06 | 0.27 | -0.40 | -0.59 | -0.13 | -0.28 | 0.19 | 0.31 | 0.19 | 0.21 | -0.06 | 0.64 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.02 | 0.85 | -9.16% | 11.50% | 91.3% |
| 2 | -0.99 | 0.96 | -3.44% | 6.54% | 51.9% |
| 5 | -0.42 | 0.90 | -1.53% | 4.53% | 35.9% |
| 10 | -0.15 | 0.84 | -0.54% | 3.34% | 26.5% |
| 20 | -0.10 | 0.62 | -0.38% | 2.44% | 19.4% |
| 40 | -0.19 | 0.34 | -0.72% | 1.81% | 14.4% |
| 60 | -0.27 | 0.18 | -1.06% | 1.54% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.01 | 0.02 | -0.19 | -0.08 | 0.01 | -0.07 | -0.12 | -0.23 | -0.02 | 0.18 | 0.12 | 0.01 | -0.19 | -0.08 | 0.03 | 0.08 | 0.06 | -0.04 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.61 | 2.21 | -1.82 | 3.32 | -4.43 | 1.71 | 0.51 |
| 2013 | 0.20 | 2.24 | -2.56 | 2.20 | -6.89 | 0.47 | -0.91 |
| 2014 | -0.18 | -0.02 | -2.89 | -0.88 | -6.89 | -0.65 | -1.49 |
| 2015 | 0.20 | 0.86 | -1.83 | 0.76 | -4.50 | -0.64 | -1.37 |
| 2016 | -0.30 | 0.18 | -2.74 | 0.68 | -4.61 | 1.48 | 0.44 |
| 2017 | 0.21 | 1.37 | -2.25 | 1.44 | -5.72 | 0.85 | -0.36 |
| 2018 | 0.34 | 1.34 | -2.14 | 1.67 | -4.61 | -0.33 | -1.44 |
| 2019 | -0.72 | -0.79 | -3.72 | -1.37 | -7.17 | 1.54 | 0.49 |
| 2020 | 0.77 | 2.27 | 1.42 | 2.06 | 0.36 | 1.18 | 0.85 |
| 2021 | -0.48 | 0.46 | -1.11 | -0.16 | -3.28 | 1.02 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.96

- Top 1% of name-days: 83% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 3.27% against 3.34%).
- Against the market: long side 1.93% a year (Sharpe 0.88), short side 1.42% (Sharpe 0.96; positive = its names lagged the market); long share 58%. Raw: long 9.81%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.72% | 0.55 | 0.33 |
| mid | 40% | 1.33% | 0.93 | 0.34 |
| high | 39% | 1.29% | 0.89 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.030% | -0.9% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.030% | -0.9% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.029% | 0.9% | 1935 |
| CVI@2007-10-23 | CVI | -0.029% | -0.9% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.028% | 0.9% | 2390 |
| INSM@2004-01-02 | INSM | 0.028% | 0.8% | 2018 |
| VRX@2004-01-02 | BHC | 0.027% | 0.8% | 2517 |
| BTE@2006-03-27 | BTE | -0.027% | -0.8% | 957 |
| GME@2004-01-02 | GME | -0.026% | -0.8% | 2211 |
| GCO@2004-01-02 | GCO | 0.025% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00102 | 295.4% | 0.3007% | 0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00114 | 171.6% | 0.1956% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00121 | 130.4% | 0.1573% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00107 | 146.0% | 0.1564% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00114 | 124.5% | 0.1421% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1358% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00107 | 109.7% | 0.1170% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00105 | 108.0% | -0.1135% | -0.3% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00152 | 72.0% | 0.1094% | 0.3% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00203 | -51.9% | 0.1052% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.53% against 2.59%).
- Against the market: long side 1.48% a year (Sharpe 0.76), short side 1.11% (Sharpe 0.82; positive = its names lagged the market); long share 57%. Raw: long 9.36%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.89% | 0.76 | 0.33 |
| mid | 35% | 0.91% | 0.69 | 0.34 |
| high | 31% | 0.79% | 0.62 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.054% | -2.1% | 2211 |
| PBYI@2012-10-19 | PBYI | 0.040% | 1.6% | 1935 |
| CVNA@2017-04-28 | CVNA | 0.029% | 1.1% | 866 |
| HOLI@2008-08-01 | HOLI | 0.028% | 1.1% | 2390 |
| VRX@2004-01-02 | BHC | 0.027% | 1.1% | 2517 |
| CSTM@2013-05-23 | CSTM | 0.027% | 1.0% | 1626 |
| INSM@2004-01-02 | INSM | 0.027% | 1.0% | 2017 |
| LCI@2004-01-02 | LCI | 0.026% | 1.0% | 1565 |
| BAS@2005-12-09 | BAS | 0.026% | 1.0% | 1346 |
| GCO@2004-01-02 | GCO | 0.026% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00102 | 295.4% | 0.3014% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 230.9% | -0.1968% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00101 | 171.6% | 0.1739% | 0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00161 | 103.9% | -0.1670% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00108 | 145.0% | 0.1565% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00119 | 130.0% | -0.1553% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 130.4% | 0.1174% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00094 | 124.5% | 0.1166% | 0.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00156 | 74.6% | -0.1162% | -0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00075 | 146.0% | 0.1093% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.04 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **29,416**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
