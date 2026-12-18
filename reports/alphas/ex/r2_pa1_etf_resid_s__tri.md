# r2_pa1_etf_resid_s__tri

Minus the linearly weighted sum of the 60 in-window ETF residuals (newest weight 1, oldest 1/60) over sd: the kernel the in-sample s-score approximates, without the OU fit.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.90 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.20 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 1.91 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 9.6% |
| cost-model cost a year | 2.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 1.19% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.91 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.01 | 0.85 |
| residual Sharpe after momentum and reversal | 0.90 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 0.97 |
| rank IC x 100 | 0.21 | 0.24 |
| IC t-stat | 1.91 | 2.00 |
| P&L t-stat, gross, unsmoothed | 2.43 | 2.25 |
| Sharpe, gross, best-net half-life | 1.13 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.39 |
| best-net half-life | 5 | 5 |
| style R² | 0.36 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.13 | **0.90** | -0.05 | 0.30 | 0.30 |
| unsmoothed (h0) | 1.01 | 0.64 | -0.00 | 0.52 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.31 | 0.01 | -0.09 | 0.05 | 0.23 | -0.08 | -0.48 | 0.11 | -0.21 | 0.03 | 0.19 | 0.11 | 0.12 | 0.04 | 0.36 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 1.01 | -1.09% | 3.45% | 27.4% |
| 2 | 0.30 | 1.13 | 0.67% | 1.64% | 13.0% |
| 5 | 0.43 | 1.13 | 0.91% | 1.21% | 9.6% |
| 10 | 0.40 | 1.02 | 0.81% | 1.02% | 8.1% |
| 20 | 0.27 | 0.80 | 0.58% | 0.87% | 6.9% |
| 40 | 0.09 | 0.52 | 0.22% | 0.76% | 6.0% |
| 60 | -0.01 | 0.36 | -0.03% | 0.71% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.23 | 0.25 | 0.22 | 0.22 | 0.21 | 0.19 | 0.17 | 0.14 | 0.14 | 0.15 | 0.12 | 0.14 | 0.11 | 0.13 | 0.13 | 0.11 | 0.08 | 0.08 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.59 | 0.51 | 1.21 | -1.77 | 1.59 | 0.51 |
| 2013 | 0.07 | -0.95 | -2.25 | -0.47 | -3.88 | -0.95 | -2.25 |
| 2014 | 0.40 | -0.15 | -1.05 | 0.08 | -2.14 | -0.15 | -1.05 |
| 2015 | 0.05 | 0.44 | -0.43 | 1.25 | -1.06 | 0.44 | -0.43 |
| 2016 | 0.37 | 1.96 | 1.05 | 1.49 | -0.76 | 1.96 | 1.05 |
| 2017 | 0.17 | 0.77 | -0.32 | 0.56 | -2.31 | 0.77 | -0.32 |
| 2018 | 0.07 | 0.75 | -0.30 | 1.46 | -1.16 | 0.75 | -0.30 |
| 2019 | -0.21 | 1.29 | 0.38 | -0.18 | -2.49 | 1.29 | 0.38 |
| 2020 | 0.51 | 2.04 | 1.70 | 2.03 | 1.39 | 2.04 | 1.70 |
| 2021 | 0.48 | 2.36 | 1.71 | 1.79 | 0.37 | 2.36 | 1.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.13

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 2.47% against 2.38%).
- Against the market: long side 1.18% a year (Sharpe 1.04), short side 1.19% (Sharpe 1.06; positive = its names lagged the market); long share 50%. Raw: long 9.06%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.68% | 0.76 | 0.33 |
| mid | 39% | 0.93% | 0.99 | 0.34 |
| high | 32% | 0.76% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.045% | -1.9% | 2014 |
| PTCT@2013-06-20 | PTCT | 0.042% | 1.8% | 1826 |
| WLL@2004-01-02 | WLL | -0.034% | -1.4% | 2077 |
| MRTX@2013-07-15 | MRTX | -0.033% | -1.4% | 1112 |
| TGI@2004-01-02 | TGI | 0.032% | 1.3% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.029% | 1.2% | 1951 |
| PETD@2004-01-02 | PDCE | 0.028% | 1.2% | 2517 |
| ARRY@2004-01-02 | ARRY | -0.026% | -1.1% | 1014 |
| INSM@2004-01-02 | INSM | 0.026% | 1.1% | 2055 |
| FOSL@2004-01-02 | FOSL | -0.025% | -1.1% | 2053 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00110 | 281.1% | -0.3087% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2067% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00114 | 170.8% | 0.1945% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1708% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00081 | 199.7% | -0.1622% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1549% | 0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00128 | 110.5% | 0.1419% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 130.4% | 0.1246% | 0.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00132 | -92.8% | -0.1227% | -0.5% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00143 | 85.8% | -0.1227% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.01

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 2.71% against 2.61%).
- Against the market: long side 1.38% a year (Sharpe 1.03), short side 1.23% (Sharpe 0.91; positive = its names lagged the market); long share 53%. Raw: long 9.26%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.75% | 0.77 | 0.33 |
| mid | 37% | 0.97% | 0.88 | 0.34 |
| high | 34% | 0.89% | 0.74 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.038% | 1.4% | 2050 |
| ICPT@2012-10-11 | ICPT | -0.032% | -1.2% | 2009 |
| TGI@2004-01-02 | TGI | 0.031% | 1.2% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.029% | 1.1% | 1821 |
| CSTM@2013-05-23 | CSTM | 0.029% | 1.1% | 1702 |
| WLL@2004-01-02 | WLL | -0.028% | -1.1% | 2077 |
| MRTX@2013-07-15 | MRTX | -0.027% | -1.0% | 1112 |
| PBYI@2012-10-19 | PBYI | 0.025% | 1.0% | 1951 |
| HRTX@2014-01-23 | HRTX | 0.025% | 1.0% | 1616 |
| LL@2007-11-09 | LL | 0.024% | 0.9% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00097 | 281.1% | -0.2731% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00104 | 170.8% | 0.1775% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00086 | 193.5% | -0.1657% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1490% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00072 | 199.7% | -0.1436% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1359% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1302% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00071 | 168.1% | -0.1192% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00099 | 119.6% | 0.1189% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00099 | 112.2% | -0.1109% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.10 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **7,884**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
