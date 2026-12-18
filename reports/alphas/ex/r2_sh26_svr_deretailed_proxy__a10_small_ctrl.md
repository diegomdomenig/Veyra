# r2_sh26_svr_deretailed_proxy__a10_small_ctrl

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; Control: -M_10(a) (SH9's form) in the less liquid half only.

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.26 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.55 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -15% / 15% / 13% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.82 |
| IC t-stat (Newey-West, 10 lags) | -2.51 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -2.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.45 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 6.4% |
| cost-model cost a year | 3.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.27 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.18 |
| residual Sharpe after momentum and reversal | 0.26 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.49 |
| rank IC x 100 | -0.12 | -0.13 |
| IC t-stat | -2.51 | -2.61 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.54 |
| Sharpe, gross, best-net half-life | 0.30 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.30 | **0.26** | 0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.19 | 0.10 | 0.02 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.14 | -0.04 | 0.06 | -0.04 | 0.01 | -0.02 | -0.07 | -0.02 | 0.12 | -0.00 | -0.04 | 0.00 | -0.02 | 0.02 | 0.05 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.04 | 0.19 | -3.11% | 3.15% | 25.0% |
| 2 | -1.28 | 0.16 | -1.95% | 1.94% | 15.4% |
| 5 | -0.91 | 0.23 | -1.39% | 1.50% | 11.9% |
| 10 | -0.66 | 0.29 | -1.01% | 1.22% | 9.6% |
| 20 | -0.50 | 0.29 | -0.79% | 1.01% | 8.0% |
| 40 | -0.34 | 0.30 | -0.59% | 0.87% | 6.9% |
| 60 | -0.27 | 0.30 | -0.50% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.09 | -0.12 | -0.09 | -0.08 | -0.05 | -0.04 | -0.02 | -0.02 | -0.01 | 0.01 | -0.00 | 0.04 | 0.01 | 0.03 | 0.06 | 0.07 | 0.08 | 0.09 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | 0.16 | -0.59 | 0.96 | -1.90 | 0.51 | -0.16 |
| 2013 | -0.27 | -0.13 | -0.92 | -1.48 | -4.53 | -0.40 | -1.10 |
| 2014 | 0.31 | 1.17 | 0.66 | 2.40 | -0.09 | 0.82 | 0.40 |
| 2015 | 0.10 | -0.91 | -1.61 | 0.09 | -2.34 | -1.16 | -1.76 |
| 2016 | -0.23 | 0.44 | -0.28 | -0.07 | -2.50 | 0.63 | -0.04 |
| 2017 | 0.03 | -0.66 | -1.32 | 1.84 | -0.63 | -0.62 | -1.20 |
| 2018 | -0.32 | 0.60 | -0.12 | 0.10 | -2.28 | 0.52 | -0.13 |
| 2019 | -0.28 | 0.18 | -0.46 | -1.24 | -3.28 | 0.43 | -0.17 |
| 2020 | -0.27 | 0.95 | 0.39 | -0.33 | -1.80 | 1.02 | 0.53 |
| 2021 | -0.04 | 0.71 | 0.10 | 0.11 | -1.92 | 0.79 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.30

- Top 1% of name-days: -15% of the gross P&L (15% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.87% against 0.53%).
- Against the market: long side 0.66% a year (Sharpe 0.38), short side -0.14% (Sharpe -0.07; positive = its names lagged the market); long share 126%. Raw: long 8.53%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -45% | -0.24% | -0.17 | 0.62 |
| mid | 138% | 0.73% | 0.65 | 0.37 |
| high | 7% | 0.04% | 0.25 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.160% | -30.4% | 2013 |
| ZGNX@2010-11-23 | ZGNX | -0.063% | -12.0% | 1573 |
| AGIO@2013-07-24 | AGIO | 0.055% | 10.5% | 1867 |
| DERM@2014-10-03 |  | 0.051% | 9.8% | 754 |
| CMTL@2004-01-02 | CMTL | 0.050% | 9.5% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.047% | 9.0% | 1885 |
| APYw@2018-04-27 |  | 0.045% | 8.6% | 294 |
| GPAC@2015-10-29 | PRPL | 0.044% | 8.4% | 441 |
| GPRE@2006-03-15 | GPRE | -0.043% | -8.2% | 1867 |
| SDRL@2010-04-15 | SDRL | 0.041% | 7.8% | 143 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00524 | 281.1% | -1.4718% | -28.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00480 | 86.9% | 0.4169% | 7.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00198 | 193.5% | -0.3822% | -7.3% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00503 | 72.7% | -0.3658% | -7.0% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00376 | -91.8% | 0.3453% | 6.6% | yes |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00524 | 61.6% | -0.3226% | -6.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00363 | 76.3% | 0.2772% | 5.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00161 | 171.6% | -0.2765% | -5.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00289 | 92.4% | -0.2667% | -5.1% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00294 | 86.9% | -0.2550% | -4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: 140% of the gross P&L (11% of the absolute contributions); top 10 names: -132%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.57% against 0.29%).
- Against the market: long side 0.40% a year (Sharpe 0.22), short side -0.11% (Sharpe -0.06; positive = its names lagged the market); long share 138%. Raw: long 8.28%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | -0.09% | -0.07 | 0.65 |
| mid | 130% | 0.38% | 0.40 | 0.35 |
| high | 2% | 0.01% | 0.18 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.057% | -19.6% | 1335 |
| YELL@2004-01-02 | YRCW | -0.057% | -19.5% | 1385 |
| CTMX@2015-10-08 | CTMX | -0.053% | -18.0% | 945 |
| AERI@2013-10-25 | AERI | 0.048% | 16.3% | 1568 |
| MGNX@2013-10-10 | MGNX | -0.047% | -16.0% | 1658 |
| SNTA@2007-02-06 | MDGL | -0.046% | -15.6% | 1129 |
| ZINC@2007-08-10 | ZINC | -0.045% | -15.2% | 943 |
| LXU@2004-01-02 | LXU | -0.045% | -15.2% | 1592 |
| SYRG@2011-07-27 | SRCI | -0.043% | -14.8% | 838 |
| ICPT@2012-10-11 | ICPT | -0.042% | -14.5% | 302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00178 | 281.1% | -0.4992% | -17.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00214 | 230.9% | -0.4952% | -16.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00176 | 193.5% | -0.3406% | -11.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00218 | 146.0% | -0.3181% | -10.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00203 | 119.6% | -0.2433% | -8.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00212 | 101.1% | 0.2141% | 7.3% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00231 | -91.8% | 0.2117% | 7.2% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00226 | 87.3% | 0.1977% | 6.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00216 | -85.4% | -0.1842% | -6.3% | yes |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00212 | -81.4% | -0.1724% | -5.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.08 | -0.58 |

## Trials

Trials in this window, every evaluation counted: **64,528**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
