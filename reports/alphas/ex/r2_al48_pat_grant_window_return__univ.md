# r2_al48_pat_grant_window_return__univ

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks; the whole universe as the zero-score control group.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.13 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.24 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -141% / 17% / 46% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.39 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 63% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / -0.89% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.16 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.01 | -0.05 |
| residual Sharpe after momentum and reversal | 0.13 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.10 |
| rank IC x 100 | 0.10 | 0.13 |
| IC t-stat | 1.39 | 1.64 |
| P&L t-stat, gross, unsmoothed | -0.04 | -0.17 |
| Sharpe, gross, best-net half-life | 0.31 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.09 |
| best-net half-life | 60 | 40 |
| style R² | 0.45 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.13** | 0.29 | -0.03 | 0.46 |
| unsmoothed (h0) | -0.01 | -0.11 | 0.20 | -0.07 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.12 | 0.07 | -0.03 | -0.06 | 0.64 | 0.05 | 0.26 | 0.14 | -0.27 | -0.22 | -0.26 | -0.20 | 0.18 | 0.45 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | -0.01 | -0.98% | 0.71% | 5.6% |
| 2 | -0.43 | 0.05 | -0.74% | 0.57% | 4.5% |
| 5 | -0.31 | 0.11 | -0.53% | 0.47% | 3.7% |
| 10 | -0.20 | 0.18 | -0.35% | 0.42% | 3.3% |
| 20 | -0.10 | 0.24 | -0.18% | 0.37% | 3.0% |
| 40 | -0.01 | 0.30 | -0.03% | 0.34% | 2.7% |
| 60 | 0.01 | 0.31 | 0.03% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.12 | 0.13 | 0.14 | 0.14 | 0.15 | 0.16 | 0.17 | 0.16 | 0.16 | 0.16 | 0.15 | 0.16 | 0.16 | 0.15 | 0.14 | 0.13 | 0.14 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -0.09 | -0.43 | -1.36 | -2.11 | -0.09 | -0.43 |
| 2013 | 0.21 | 1.05 | 0.63 | 1.42 | 0.66 | 1.05 | 0.63 |
| 2014 | 0.25 | 0.77 | 0.41 | 1.93 | 1.19 | 0.77 | 0.41 |
| 2015 | 0.30 | 0.35 | 0.05 | 0.71 | 0.11 | 0.35 | 0.05 |
| 2016 | 0.12 | 0.33 | -0.05 | -0.49 | -1.18 | 0.33 | -0.05 |
| 2017 | -0.03 | -0.28 | -0.60 | -1.04 | -1.65 | -0.28 | -0.60 |
| 2018 | 0.31 | 0.14 | -0.15 | 0.73 | 0.17 | 0.14 | -0.15 |
| 2019 | -0.03 | 0.29 | 0.05 | -0.23 | -0.80 | 0.29 | 0.05 |
| 2020 | -0.00 | 0.61 | 0.38 | -0.09 | -0.47 | 0.61 | 0.38 |
| 2021 | -0.23 | 0.11 | -0.21 | -1.10 | -1.63 | 0.11 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: -141% of the gross P&L (17% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.46% against 0.60%).
- Against the market: long side 1.51% a year (Sharpe 0.66), short side -0.89% (Sharpe -0.56; positive = its names lagged the market); long share 244%. Raw: long 9.36%, short -8.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.15% | 0.16 | 0.27 |
| mid | 48% | 0.29% | 0.29 | 0.31 |
| high | 27% | 0.16% | 0.13 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.081% | 13.4% | 1279 |
| AVII@2004-01-02 | SRPT | 0.065% | 10.8% | 2328 |
| NVDA@2004-01-02 | NVDA | 0.064% | 10.6% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.063% | 10.5% | 989 |
| MRNA@2018-12-07 | MRNA | 0.053% | 8.8% | 525 |
| RNG@2013-09-27 | RNG | 0.051% | 8.4% | 1616 |
| SGMS@2004-01-02 | SGMS | -0.050% | -8.2% | 2517 |
| HTI@2004-11-01 | HALO | -0.049% | -8.2% | 2517 |
| OSK@2004-01-02 | OSK | -0.048% | -8.0% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.047% | 7.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00168 | 281.1% | 0.4723% | 7.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00227 | 199.7% | 0.4534% | 7.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00152 | 295.4% | 0.4490% | 7.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00215 | 140.1% | 0.3014% | 5.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00208 | 119.6% | -0.2490% | -4.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00140 | 168.1% | -0.2360% | -3.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00198 | 112.2% | -0.2220% | -3.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00142 | 145.0% | -0.2059% | -3.4% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00257 | 76.3% | 0.1961% | 3.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00205 | 95.1% | -0.1951% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 3134% of the gross P&L (15% of the absolute contributions); top 10 names: -1024%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.18% against -0.02%).
- Against the market: long side 1.18% a year (Sharpe 0.56), short side -1.19% (Sharpe -0.74; positive = its names lagged the market); long share -7172%. Raw: long 9.03%, short -9.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | -0.01% | -0.01 | 0.26 |
| mid | 137% | -0.03% | -0.03 | 0.30 |
| high | -82% | 0.02% | 0.02 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.072% | -339.6% | 2328 |
| ICPT@2012-10-11 | ICPT | 0.054% | -256.4% | 2014 |
| MU@2004-01-02 | MU | 0.047% | -223.0% | 2517 |
| ARRY@2004-01-02 |  | -0.046% | 216.5% | 1023 |
| MNK@2013-07-01 | MNK | -0.046% | 216.2% | 1302 |
| EXAS@2004-01-02 | EXAS | 0.045% | -213.4% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.044% | -210.9% | 1868 |
| SQ@2015-11-19 | SQ | 0.044% | -207.3% | 1279 |
| PRTA@2012-12-21 | PRTA | 0.043% | -203.6% | 1911 |
| HTI@2004-11-01 | HALO | -0.042% | 197.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00106 | 295.4% | 0.3121% | -148.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00108 | 281.1% | 0.3041% | -144.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00146 | 199.7% | 0.2926% | -138.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00111 | 230.9% | -0.2569% | 121.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00155 | 130.4% | 0.2028% | -96.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00133 | 140.1% | 0.1859% | -88.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00096 | 193.5% | 0.1859% | -88.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00101 | 172.2% | 0.1734% | -82.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00103 | 168.1% | -0.1727% | 81.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00143 | 119.6% | -0.1705% | 80.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.07 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **44,494**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
