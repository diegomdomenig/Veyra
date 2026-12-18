# r2_fl31_voluntary_disclosure_abnormal__small

FL31 abnormal voluntary disclosure: (V - base) / sqrt(base + 1), V the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 63; the less liquid half only (63-session dollar-volume rank through t-1; names outside neutral).

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.24 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -77% / 14% / 25% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 22% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.09 | -0.13 |
| residual Sharpe after momentum and reversal | 0.24 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.22 |
| rank IC x 100 | -0.00 | -0.03 |
| IC t-stat | -0.01 | -0.69 |
| P&L t-stat, gross, unsmoothed | -0.29 | -0.42 |
| Sharpe, gross, best-net half-life | 0.31 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.24** | 0.07 | 0.00 | 0.04 |
| unsmoothed (h0) | -0.09 | -0.14 | 0.04 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | 0.02 | -0.01 | 0.03 | -0.08 | 0.18 | -0.06 | 0.08 | 0.04 | -0.08 | -0.11 | -0.05 | -0.14 | 0.06 | 0.07 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.09 | -1.27% | 0.90% | 7.1% |
| 2 | -0.67 | -0.04 | -0.95% | 0.65% | 5.1% |
| 5 | -0.60 | -0.04 | -0.86% | 0.55% | 4.4% |
| 10 | -0.50 | 0.02 | -0.72% | 0.49% | 3.9% |
| 20 | -0.36 | 0.12 | -0.52% | 0.44% | 3.5% |
| 40 | -0.19 | 0.24 | -0.29% | 0.39% | 3.1% |
| 60 | -0.09 | 0.31 | -0.14% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.02 | 0.02 | 0.02 | 0.01 | 0.01 | -0.00 | -0.00 | -0.00 | -0.00 | -0.00 | -0.01 | -0.01 | -0.02 | -0.02 | -0.02 | -0.01 | -0.02 | -0.00 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.13 | -0.38 | -0.48 | -1.45 | 0.13 | -0.38 |
| 2013 | -0.20 | -0.25 | -0.74 | -1.12 | -2.13 | -0.25 | -0.74 |
| 2014 | 0.01 | 0.44 | -0.01 | 0.19 | -0.71 | 0.44 | -0.01 |
| 2015 | -0.12 | 0.89 | 0.47 | -0.38 | -1.28 | 0.89 | 0.47 |
| 2016 | -0.17 | -0.84 | -1.27 | -0.80 | -1.60 | -0.84 | -1.27 |
| 2017 | 0.21 | -0.21 | -0.66 | -0.17 | -0.98 | -0.21 | -0.66 |
| 2018 | 0.22 | 0.49 | 0.07 | 0.52 | -0.28 | 0.49 | 0.07 |
| 2019 | -0.04 | 1.51 | 1.09 | -0.25 | -0.98 | 1.51 | 1.09 |
| 2020 | -0.00 | 0.19 | -0.12 | 0.74 | 0.06 | 0.19 | -0.12 |
| 2021 | 0.03 | 0.74 | 0.35 | 0.32 | -0.48 | 0.74 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: -77% of the gross P&L (14% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.44% against 0.48%).
- Against the market: long side 0.50% a year (Sharpe 0.26), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 104%. Raw: long 8.37%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 0.45% | 0.35 | 0.64 |
| mid | 3% | 0.02% | 0.02 | 0.35 |
| high | 3% | 0.01% | 0.12 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.070% | 14.5% | 1910 |
| WTW@2004-01-02 | WW | -0.062% | -12.9% | 2411 |
| EDMC@2009-10-02 | EDMC | 0.057% | 11.8% | 147 |
| AXSM@2015-11-19 | AXSM | 0.056% | 11.7% | 694 |
| CRC@2014-12-01 | CRC | -0.055% | -11.4% | 762 |
| NBR@2004-01-02 | NBR | 0.053% | 11.0% | 331 |
| CTRN@2005-05-18 | CTRN | 0.051% | 10.6% | 2517 |
| BWS@2004-01-02 | CAL | -0.051% | -10.6% | 2517 |
| FOLD@2007-05-31 | FOLD | 0.050% | 10.4% | 1782 |
| AMHC@2004-01-02 | TVTY | -0.050% | -10.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00209 | 171.6% | -0.3590% | -7.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00389 | 86.9% | 0.3381% | 7.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00209 | 145.0% | -0.3029% | -6.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00310 | 92.5% | -0.2868% | -6.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00118 | 230.9% | -0.2733% | -5.7% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00298 | -81.4% | 0.2424% | 5.1% | yes |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00353 | -62.9% | 0.2223% | 4.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00076 | 281.1% | 0.2147% | 4.5% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00292 | 72.7% | 0.2125% | 4.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00243 | 84.4% | 0.2046% | 4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: 200% of the gross P&L (12% of the absolute contributions); top 10 names: -120%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.16% against -0.12%).
- Against the market: long side 0.02% a year (Sharpe 0.01), short side -0.12% (Sharpe -0.06; positive = its names lagged the market); long share -20%. Raw: long 7.88%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | -0.14% | -0.11 | 0.66 |
| mid | -16% | 0.02% | 0.02 | 0.34 |
| high | -0% | 0.00% | 0.34 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.064% | 53.0% | 331 |
| MNTA@2004-06-22 | MNTA | 0.062% | -51.3% | 2093 |
| PRTA@2012-12-21 | PRTA | 0.062% | -51.2% | 1900 |
| ZONA@2004-01-02 | RPRX | 0.059% | -49.0% | 673 |
| VECO@2004-01-02 | VECO | 0.055% | -45.8% | 2164 |
| ESPR@2013-06-26 | ESPR | 0.055% | -45.7% | 1163 |
| YELL@2004-01-02 | YRCW | 0.055% | -45.4% | 1385 |
| ZGNX@2010-11-23 | ZGNX | -0.047% | 39.1% | 1315 |
| RCII@2004-01-02 | RCII | -0.046% | 38.3% | 2195 |
| TSRA@2004-01-02 | XPER | -0.046% | 37.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00221 | 172.2% | -0.3808% | 31.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00183 | 193.5% | -0.3531% | 29.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00219 | 130.4% | 0.2861% | -23.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00113 | 230.9% | 0.2617% | -21.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00144 | 171.6% | -0.2477% | 20.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00157 | 151.2% | 0.2373% | -19.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00173 | 130.0% | 0.2247% | -18.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00236 | 92.6% | 0.2188% | -18.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00172 | 121.7% | -0.2090% | 17.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00166 | 124.5% | -0.2070% | 17.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.03 | 3.85 |

## Trials

Trials in this window, every evaluation counted: **31,978**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
