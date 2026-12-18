# r2_al48_pat_grant_window_return__univ_w13

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 13 weeks; the whole universe as the zero-score control group.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.13 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -88% / 18% / 68% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.55 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 68% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.73% / -1.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | -0.14 |
| residual Sharpe after momentum and reversal | 0.13 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.20 |
| rank IC x 100 | 0.04 | 0.02 |
| IC t-stat | 0.55 | 0.23 |
| P&L t-stat, gross, unsmoothed | -0.08 | -0.48 |
| Sharpe, gross, best-net half-life | 0.31 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.13** | 0.29 | -0.02 | 0.42 |
| unsmoothed (h0) | -0.03 | 0.01 | 0.13 | -0.10 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | 0.11 | 0.06 | -0.01 | -0.06 | 0.61 | 0.03 | 0.27 | 0.16 | -0.28 | -0.22 | -0.27 | -0.21 | 0.19 | 0.43 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | -0.03 | -1.25% | 0.96% | 7.6% |
| 2 | -0.59 | 0.03 | -0.99% | 0.80% | 6.3% |
| 5 | -0.43 | 0.08 | -0.75% | 0.64% | 5.1% |
| 10 | -0.34 | 0.12 | -0.60% | 0.56% | 4.4% |
| 20 | -0.24 | 0.15 | -0.45% | 0.49% | 3.9% |
| 40 | -0.09 | 0.26 | -0.17% | 0.42% | 3.4% |
| 60 | -0.01 | 0.31 | -0.01% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.01 | 0.01 | 0.01 | 0.02 | 0.03 | 0.02 | 0.01 | 0.00 | 0.02 | 0.03 | 0.05 | 0.05 | 0.04 | 0.06 | 0.06 | 0.07 | 0.06 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.63 | -1.05 | -0.85 | -1.78 | -0.63 | -1.05 |
| 2013 | 0.33 | 1.79 | 1.35 | 2.10 | 1.09 | 1.79 | 1.35 |
| 2014 | 0.23 | 1.09 | 0.68 | 0.88 | -0.05 | 1.09 | 0.68 |
| 2015 | -0.00 | 0.52 | 0.19 | 1.36 | 0.58 | 0.52 | 0.19 |
| 2016 | 0.18 | 0.22 | -0.17 | -0.19 | -0.97 | 0.22 | -0.17 |
| 2017 | -0.33 | -1.04 | -1.39 | -2.36 | -3.18 | -1.04 | -1.39 |
| 2018 | 0.07 | 0.63 | 0.35 | -0.28 | -0.97 | 0.63 | 0.35 |
| 2019 | -0.34 | 0.21 | -0.07 | -0.60 | -1.40 | 0.21 | -0.07 |
| 2020 | 0.26 | 0.69 | 0.46 | 0.32 | -0.19 | 0.69 | 0.46 |
| 2021 | -0.03 | -0.27 | -0.58 | -0.42 | -1.07 | -0.27 | -0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: -88% of the gross P&L (18% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.60% against 0.63%).
- Against the market: long side 1.73% a year (Sharpe 0.74), short side -1.10% (Sharpe -0.66; positive = its names lagged the market); long share 272%. Raw: long 9.59%, short -8.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.15% | 0.16 | 0.27 |
| mid | 46% | 0.29% | 0.29 | 0.31 |
| high | 29% | 0.19% | 0.14 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.095% | 15.0% | 1279 |
| ENPH@2012-03-30 | ENPH | 0.076% | 12.0% | 989 |
| NVDA@2004-01-02 | NVDA | 0.071% | 11.3% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.067% | 10.7% | 2517 |
| RNG@2013-09-27 | RNG | 0.061% | 9.7% | 1616 |
| MU@2004-01-02 | MU | 0.057% | 9.1% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.057% | 9.1% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.057% | -9.0% | 985 |
| ICPT@2012-10-11 | ICPT | 0.054% | 8.6% | 2014 |
| HTI@2004-11-01 | HALO | -0.053% | -8.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00111 | 295.4% | 0.3272% | 5.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00187 | 170.8% | 0.3196% | 5.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00109 | 281.1% | 0.3068% | 4.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00206 | 145.0% | -0.2991% | -4.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00342 | 76.3% | 0.2607% | 4.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00273 | 95.1% | -0.2597% | -4.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00282 | 86.9% | -0.2448% | -3.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00213 | 112.2% | -0.2389% | -3.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00133 | 168.1% | -0.2235% | -3.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00304 | 68.6% | 0.2084% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 1140% of the gross P&L (16% of the absolute contributions); top 10 names: 440%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.02% against -0.04%).
- Against the market: long side 1.20% a year (Sharpe 0.59), short side -1.26% (Sharpe -0.73; positive = its names lagged the market); long share -2191%. Raw: long 9.07%, short -9.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 131% | -0.06% | -0.07 | 0.25 |
| mid | 460% | -0.20% | -0.23 | 0.30 |
| high | -492% | 0.21% | 0.19 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEX@2004-01-02 | TEX | -0.051% | 117.6% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.049% | 113.5% | 2181 |
| CCXI@2012-02-08 | CCXI | -0.049% | 112.2% | 483 |
| RNG@2013-09-27 | RNG | 0.044% | -101.0% | 1616 |
| ITCI@2014-01-31 | ITCI | -0.044% | 100.5% | 1595 |
| LPSN@2004-01-02 | LPSN | 0.043% | -99.8% | 2517 |
| BRKS@2004-01-02 | AZTA | -0.043% | 99.6% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.043% | 98.5% | 1742 |
| ENDP@2004-01-02 | ENDP | 0.043% | -98.2% | 1948 |
| AAOI@2013-09-26 | AAOI | -0.042% | 97.1% | 1553 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00124 | 295.4% | 0.3677% | -84.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00139 | 230.9% | -0.3208% | 74.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00124 | 193.5% | -0.2396% | 55.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00141 | 168.1% | -0.2364% | 54.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00166 | 130.4% | 0.2162% | -49.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00155 | 120.1% | 0.1860% | -42.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00219 | 84.2% | 0.1844% | -42.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00153 | 119.6% | -0.1828% | 42.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00126 | 145.0% | -0.1820% | 42.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00104 | 170.8% | 0.1768% | -40.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.07 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **45,026**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
