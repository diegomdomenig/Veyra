# r2_pa7_resid_on_id_split__tri

The catalogue's signs at the kernel horizon: minus the 60-session kernel of the intraday residual plus 0.5 x that of the overnight residual.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.31** |
| Sharpe, gross, unsmoothed | 1.25 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.01 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.34 / 1.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.29 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.00 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 9.9% |
| cost-model cost a year | 2.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.96% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.31 | 0.91 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.25 | 0.90 |
| residual Sharpe after momentum and reversal | 1.01 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 0.95 |
| rank IC x 100 | 0.17 | 0.18 |
| IC t-stat | 2.29 | 2.11 |
| P&L t-stat, gross, unsmoothed | 3.00 | 2.40 |
| Sharpe, gross, best-net half-life | 1.29 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.22 |
| best-net half-life | 5 | 40 |
| style R² | 0.30 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.31 | **1.01** | 0.03 | 0.25 | 0.34 |
| unsmoothed (h0) | 1.25 | 0.94 | 0.04 | 0.34 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.24 | 0.04 | -0.12 | 0.08 | 0.19 | 0.08 | -0.49 | 0.10 | -0.09 | -0.04 | 0.08 | 0.03 | 0.06 | 0.07 | 0.30 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 1.25 | -1.30% | 3.41% | 27.0% |
| 2 | 0.15 | 1.31 | 0.25% | 1.65% | 13.1% |
| 5 | 0.32 | 1.29 | 0.49% | 1.25% | 9.9% |
| 10 | 0.31 | 1.19 | 0.46% | 1.07% | 8.5% |
| 20 | 0.26 | 1.05 | 0.39% | 0.96% | 7.6% |
| 40 | 0.22 | 0.91 | 0.36% | 0.88% | 7.0% |
| 60 | 0.21 | 0.84 | 0.36% | 0.85% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.20 | 0.22 | 0.23 | 0.24 | 0.24 | 0.22 | 0.21 | 0.21 | 0.24 | 0.27 | 0.24 | 0.25 | 0.23 | 0.22 | 0.21 | 0.17 | 0.13 | 0.10 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 0.87 | -0.99 | 0.71 | -2.89 | 1.53 | 0.11 |
| 2013 | -0.03 | 1.25 | -0.88 | 1.33 | -2.68 | 1.30 | -0.37 |
| 2014 | 0.18 | 0.16 | -1.51 | 0.37 | -2.73 | -0.57 | -1.89 |
| 2015 | 0.23 | 1.50 | -0.28 | 1.79 | -1.76 | 1.23 | -0.10 |
| 2016 | 0.09 | 0.72 | -0.69 | 0.40 | -2.36 | 0.87 | -0.23 |
| 2017 | 0.39 | 1.24 | -0.71 | 1.73 | -1.85 | 1.11 | -0.46 |
| 2018 | 0.43 | 2.07 | 0.29 | 2.50 | -0.94 | 1.99 | 0.59 |
| 2019 | 0.00 | 0.75 | -0.77 | 0.28 | -2.67 | 0.86 | -0.34 |
| 2020 | 0.40 | 1.97 | 1.45 | 2.05 | 1.24 | 1.91 | 1.44 |
| 2021 | 0.22 | 2.96 | 1.78 | 2.37 | 0.30 | 2.89 | 1.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.31

- Top 1% of name-days: 50% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 2.11% against 2.15%).
- Against the market: long side 1.13% a year (Sharpe 1.33), short side 1.01% (Sharpe 1.10; positive = its names lagged the market); long share 53%. Raw: long 9.01%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.58% | 0.68 | 0.33 |
| mid | 36% | 0.77% | 1.00 | 0.33 |
| high | 37% | 0.80% | 1.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.047% | 2.2% | 2517 |
| GME@2004-01-02 | GME | 0.038% | 1.8% | 2183 |
| INSM@2004-01-02 | INSM | 0.037% | 1.7% | 1985 |
| GLNG@2004-01-02 | GLNG | 0.030% | 1.4% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.029% | 1.3% | 1545 |
| MTSI@2012-03-15 | MTSI | -0.027% | -1.3% | 1671 |
| PTLA@2013-05-22 | PTLA | 0.027% | 1.2% | 1315 |
| MXWL@2004-01-02 | MXWL | -0.026% | -1.2% | 901 |
| TGTX@2013-05-30 | TGTX | -0.026% | -1.2% | 1405 |
| LPSN@2004-01-02 | LPSN | -0.026% | -1.2% | 2512 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1764% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00102 | 170.8% | 0.1748% | 0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00149 | 103.9% | 0.1546% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00093 | 151.2% | -0.1400% | -0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00094 | 146.0% | 0.1374% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00106 | 130.0% | 0.1373% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00123 | 108.0% | -0.1324% | -0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00100 | 120.1% | -0.1206% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00094 | 119.6% | 0.1119% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00069 | 145.0% | -0.1003% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.25

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 2.29% against 2.35%).
- Against the market: long side 1.27% a year (Sharpe 1.33), short side 1.08% (Sharpe 1.05; positive = its names lagged the market); long share 54%. Raw: long 9.15%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.61% | 0.69 | 0.33 |
| mid | 39% | 0.92% | 1.06 | 0.33 |
| high | 35% | 0.83% | 1.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.044% | 1.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.042% | 1.8% | 1981 |
| GLNG@2004-01-02 | GLNG | 0.033% | 1.4% | 2517 |
| TGTX@2013-05-30 | TGTX | -0.029% | -1.2% | 1405 |
| ITCI@2014-01-31 | ITCI | 0.028% | 1.2% | 1545 |
| MTSI@2012-03-15 | MTSI | -0.027% | -1.2% | 1671 |
| PTLA@2013-05-22 | PTLA | 0.027% | 1.1% | 1307 |
| MXWL@2004-01-02 | MXWL | -0.026% | -1.1% | 901 |
| WATT@2014-03-28 | WATT | 0.026% | 1.1% | 620 |
| GME@2004-01-02 | GME | 0.026% | 1.1% | 2183 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00097 | 193.5% | 0.1880% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00097 | 170.8% | 0.1661% | 0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00142 | 103.9% | 0.1473% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1289% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00113 | 108.0% | -0.1224% | -0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00094 | 130.0% | 0.1216% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00101 | 120.1% | -0.1215% | -0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00080 | 151.2% | -0.1209% | -0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00082 | 146.0% | 0.1202% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00099 | 119.6% | 0.1187% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.21 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **21,492**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
