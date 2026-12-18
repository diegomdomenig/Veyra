# r2_pm7_tug_resid_z__sign

rk(up/down-day balance of xi) - rk(balance of xo), 12-1: consistency, not size.

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.66 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -61% / 12% / 22% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 4.12 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 4.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.66% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.31 | -0.03 |
| residual Sharpe after momentum and reversal | 0.51 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.28 |
| rank IC x 100 | 0.35 | 0.52 |
| IC t-stat | 4.12 | 3.78 |
| P&L t-stat, gross, unsmoothed | 0.85 | -0.10 |
| Sharpe, gross, best-net half-life | 0.59 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.51** | 0.11 | -0.01 | 0.11 |
| unsmoothed (h0) | 0.31 | 0.21 | 0.11 | -0.00 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.06 | -0.28 | 0.02 | 0.01 | -0.27 | 0.30 | 0.04 | 0.05 | 0.18 | -0.09 | -0.07 | 0.08 | 0.03 | -0.10 | 0.28 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.31 | -0.78% | 1.03% | 8.1% |
| 2 | -0.14 | 0.34 | -0.22% | 0.51% | 4.0% |
| 5 | -0.01 | 0.40 | -0.02% | 0.39% | 3.1% |
| 10 | 0.07 | 0.45 | 0.11% | 0.33% | 2.6% |
| 20 | 0.14 | 0.50 | 0.21% | 0.30% | 2.4% |
| 40 | 0.20 | 0.55 | 0.31% | 0.28% | 2.2% |
| 60 | 0.25 | 0.59 | 0.37% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.34 | 0.35 | 0.35 | 0.36 | 0.37 | 0.38 | 0.39 | 0.38 | 0.39 | 0.39 | 0.39 | 0.39 | 0.40 | 0.40 | 0.40 | 0.41 | 0.42 | 0.42 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | 2.30 | 1.97 | 1.73 | 0.99 | 2.30 | 1.97 |
| 2013 | 0.31 | 1.58 | 1.20 | 1.13 | 0.12 | 1.58 | 1.20 |
| 2014 | 0.34 | 1.01 | 0.56 | 1.41 | 0.28 | 1.01 | 0.56 |
| 2015 | 0.47 | 0.47 | 0.01 | 0.77 | -0.33 | 0.47 | 0.01 |
| 2016 | 0.26 | 1.60 | 1.21 | 1.59 | 0.65 | 1.60 | 1.21 |
| 2017 | 0.22 | 0.72 | 0.31 | 1.03 | -0.00 | 0.72 | 0.31 |
| 2018 | 1.20 | 2.92 | 2.60 | 2.77 | 2.00 | 2.92 | 2.60 |
| 2019 | 0.15 | -1.20 | -1.47 | -0.62 | -1.32 | -1.20 | -1.47 |
| 2020 | -0.30 | -1.97 | -2.31 | -3.33 | -3.99 | -1.97 | -2.31 |
| 2021 | 0.21 | 0.17 | -0.12 | -0.62 | -1.30 | 0.17 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: -61% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 0.98% against 0.89%).
- Against the market: long side 0.24% a year (Sharpe 0.30), short side 0.66% (Sharpe 0.76; positive = its names lagged the market); long share 27%. Raw: long 8.10%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.82% | 0.90 | 0.35 |
| mid | 9% | 0.08% | 0.09 | 0.33 |
| high | -0% | -0.00% | -0.00 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.039% | 4.4% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.038% | 4.3% | 903 |
| MOXC@2016-11-15 | MOXC | -0.036% | -4.0% | 85 |
| GME@2004-01-02 | GME | 0.035% | 3.9% | 2285 |
| TEAM@2015-12-10 | TEAM | 0.034% | 3.8% | 1279 |
| CTRN@2005-05-18 | CTRN | 0.032% | 3.5% | 2517 |
| NVR@2004-01-02 | NVR | 0.029% | 3.3% | 2517 |
| COKE@2004-01-02 | COKE | -0.028% | -3.2% | 2517 |
| AMED@2004-01-02 | AMED | 0.028% | 3.2% | 2517 |
| Z@2011-07-20 | Z | 0.028% | 3.1% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00109 | 199.7% | -0.2185% | -2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00144 | 146.0% | -0.2105% | -2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00142 | 145.0% | 0.2061% | 2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00096 | 193.5% | -0.1855% | -2.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00195 | 87.3% | -0.1706% | -1.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00115 | 124.5% | 0.1435% | 1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00081 | 170.8% | -0.1375% | -1.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00122 | 103.9% | -0.1269% | -1.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00197 | -62.9% | 0.1236% | 1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00039 | 281.1% | -0.1106% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: -154% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.56% against 0.49%).
- Against the market: long side 0.11% a year (Sharpe 0.13), short side 0.39% (Sharpe 0.44; positive = its names lagged the market); long share 22%. Raw: long 7.97%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 128% | 0.63% | 0.69 | 0.35 |
| mid | 22% | 0.11% | 0.13 | 0.33 |
| high | -50% | -0.25% | -0.30 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.041% | 8.3% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.031% | -6.3% | 545 |
| MRTX@2013-07-15 | MRTX | 0.031% | 6.2% | 1112 |
| MOXC@2016-11-15 | MOXC | -0.029% | -5.9% | 85 |
| SPTN@2004-01-02 | SPTN | -0.029% | -5.8% | 2517 |
| UNT@2004-01-02 | UNT | 0.027% | 5.5% | 1929 |
| TEAM@2015-12-10 | TEAM | 0.026% | 5.4% | 1279 |
| SAM@2004-01-02 | SAM | 0.026% | 5.3% | 2517 |
| Z@2011-07-20 | Z | 0.026% | 5.2% | 2391 |
| RUBI@2014-04-02 | MGNI | -0.025% | -5.1% | 944 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00151 | 146.0% | -0.2200% | -4.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00119 | 171.6% | -0.2039% | -4.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00099 | 199.7% | -0.1968% | -4.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00085 | 172.2% | -0.1461% | -3.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00154 | 87.3% | -0.1346% | -2.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1305% | 2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00065 | 193.5% | -0.1257% | -2.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00110 | 103.9% | -0.1147% | -2.3% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00171 | -62.9% | 0.1078% | 2.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00113 | 91.1% | -0.1030% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.32 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **17,978**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
