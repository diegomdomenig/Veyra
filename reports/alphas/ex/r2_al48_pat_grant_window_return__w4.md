# r2_al48_pat_grant_window_return__w4

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over the latest 4 weeks (g+3 in rows t-20 .. t), the catalogue's sign.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.23** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.06 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -154% / 14% / 69% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 35% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.25% / -1.64% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.24 | -0.29 |
| residual Sharpe after momentum and reversal | 0.06 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.07 |
| rank IC x 100 | -0.00 | -0.05 |
| IC t-stat | -0.04 | -0.41 |
| P&L t-stat, gross, unsmoothed | -0.81 | -0.95 |
| Sharpe, gross, best-net half-life | 0.23 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.23 | **0.06** | 0.36 | -0.05 | 0.39 |
| unsmoothed (h0) | -0.24 | -0.02 | 0.08 | -0.21 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | 0.08 | 0.08 | -0.02 | -0.07 | 0.57 | 0.05 | 0.26 | 0.18 | -0.29 | -0.23 | -0.25 | -0.18 | 0.20 | 0.40 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.30 | -0.24 | -2.74% | 1.98% | 15.7% |
| 2 | -1.19 | -0.36 | -2.53% | 1.52% | 12.0% |
| 5 | -1.00 | -0.31 | -2.13% | 1.22% | 9.7% |
| 10 | -0.74 | -0.17 | -1.63% | 1.01% | 8.0% |
| 20 | -0.46 | -0.00 | -1.07% | 0.81% | 6.4% |
| 40 | -0.18 | 0.18 | -0.45% | 0.65% | 5.1% |
| 60 | -0.08 | 0.23 | -0.21% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.04 | -0.07 | -0.09 | -0.09 | -0.12 | -0.10 | -0.09 | -0.08 | -0.06 | 0.00 | 0.07 | 0.12 | 0.11 | 0.12 | 0.17 | 0.17 | 0.15 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.34 | -1.00 | -1.41 | -0.88 | -2.21 | -1.00 | -1.41 |
| 2013 | 0.46 | 2.26 | 1.86 | 1.36 | -0.05 | 2.26 | 1.86 |
| 2014 | -0.02 | 0.84 | 0.44 | 0.61 | -0.66 | 0.84 | 0.44 |
| 2015 | 0.11 | -0.36 | -0.72 | 0.65 | -0.52 | -0.36 | -0.72 |
| 2016 | -0.57 | -0.10 | -0.48 | -1.26 | -2.41 | -0.10 | -0.48 |
| 2017 | -0.34 | -0.96 | -1.31 | -1.13 | -2.40 | -0.96 | -1.31 |
| 2018 | 0.48 | 1.16 | 0.89 | -0.41 | -1.47 | 1.16 | 0.89 |
| 2019 | -0.01 | 0.10 | -0.19 | -0.84 | -2.08 | 0.10 | -0.19 |
| 2020 | 0.07 | 0.53 | 0.32 | -0.60 | -1.27 | 0.53 | 0.32 |
| 2021 | 0.14 | -0.25 | -0.54 | 0.27 | -0.62 | -0.25 | -0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.23

- Top 1% of name-days: -154% of the gross P&L (14% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.58% against 0.61%).
- Against the market: long side 2.25% a year (Sharpe 0.72), short side -1.64% (Sharpe -0.72; positive = its names lagged the market); long share 372%. Raw: long 10.12%, short -9.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.19% | 0.17 | 0.23 |
| mid | 43% | 0.26% | 0.21 | 0.29 |
| high | 26% | 0.16% | 0.09 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.130% | 21.3% | 1279 |
| MU@2004-01-02 | MU | 0.116% | 19.0% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.101% | 16.6% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.096% | 15.7% | 2517 |
| AAOI@2013-09-26 | AAOI | -0.092% | -15.1% | 1553 |
| ENPH@2012-03-30 | ENPH | 0.088% | 14.3% | 989 |
| TEX@2004-01-02 | TEX | -0.085% | -14.0% | 2517 |
| ARRY@2004-01-02 |  | -0.082% | -13.5% | 1023 |
| PYPL@2015-07-20 | PYPL | 0.079% | 12.9% | 1385 |
| RNG@2013-09-27 | RNG | 0.070% | 11.5% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00758 | 76.3% | 0.5789% | 9.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00580 | 86.9% | -0.5039% | -8.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00368 | 120.1% | 0.4425% | 7.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00455 | 87.3% | -0.3973% | -6.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00272 | 130.4% | 0.3545% | 5.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00245 | 145.0% | -0.3545% | -5.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00362 | 95.1% | -0.3438% | -5.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00120 | 281.1% | 0.3365% | 5.5% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.00610 | 54.5% | 0.3323% | 5.5% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00442 | 68.7% | -0.3034% | -5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.24

- Top 1% of name-days: 88% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.57% against -0.51%).
- Against the market: long side 1.51% a year (Sharpe 0.58), short side -2.02% (Sharpe -0.86; positive = its names lagged the market); long share -296%. Raw: long 9.37%, short -9.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | -0.20% | -0.21 | 0.20 |
| mid | 63% | -0.32% | -0.29 | 0.28 |
| high | -2% | 0.01% | 0.01 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GB@2004-01-02 | ITGR | -0.097% | 18.8% | 2517 |
| W@2014-10-02 | W | 0.070% | -13.6% | 473 |
| PTCT@2013-06-20 | PTCT | -0.067% | 13.1% | 1826 |
| TASR@2004-01-02 | AXON | 0.058% | -11.3% | 2266 |
| TEX@2004-01-02 | TEX | -0.057% | 11.0% | 2517 |
| MODI@2004-01-02 | MOD | 0.056% | -10.9% | 2075 |
| ILMN@2004-01-02 | ILMN | 0.053% | -10.3% | 2517 |
| CVLT@2006-09-22 | CVLT | -0.052% | 10.2% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.052% | 10.1% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.051% | -10.0% | 1924 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00251 | 295.4% | 0.7409% | -14.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00232 | 230.9% | -0.5358% | 10.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00200 | 168.1% | 0.3363% | -6.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00257 | 119.6% | -0.3069% | 6.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00344 | 84.2% | 0.2899% | -5.7% |  |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | -0.00447 | -58.1% | 0.2596% | -5.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00156 | 145.0% | -0.2268% | 4.4% |  |
| 2021-07-09 | STMP@2004-01-02 | STMP | 0.00314 | 64.0% | 0.2012% | -3.9% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00279 | 72.0% | -0.2007% | 3.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00154 | 130.0% | 0.2005% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.08 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **42,618**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
