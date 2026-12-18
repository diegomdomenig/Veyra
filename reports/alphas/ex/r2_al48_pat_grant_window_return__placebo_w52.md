# r2_al48_pat_grant_window_return__placebo_w52

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 52 weeks; PLACEBO: the company's non-grant Tuesdays in place of its grant weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.12 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.30 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 12% / 58% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.85 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0059 / 3.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.27% / -0.93% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | 0.07 |
| residual Sharpe after momentum and reversal | 0.12 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.10 |
| rank IC x 100 | 0.57 | 0.54 |
| IC t-stat | 3.85 | 3.14 |
| P&L t-stat, gross, unsmoothed | 0.84 | 0.23 |
| Sharpe, gross, best-net half-life | 0.40 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.68 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.12** | 0.60 | 0.02 | 0.66 |
| unsmoothed (h0) | 0.26 | 0.05 | 0.59 | -0.09 | 0.69 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.20 | 0.04 | -0.07 | 0.04 | 0.78 | -0.04 | 0.43 | 0.08 | -0.33 | -0.34 | -0.28 | -0.28 | 0.30 | 0.68 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.26 | -0.16% | 0.73% | 5.8% |
| 2 | 0.06 | 0.29 | 0.18% | 0.50% | 4.0% |
| 5 | 0.12 | 0.33 | 0.40% | 0.41% | 3.2% |
| 10 | 0.17 | 0.36 | 0.56% | 0.36% | 2.8% |
| 20 | 0.18 | 0.36 | 0.61% | 0.32% | 2.6% |
| 40 | 0.21 | 0.38 | 0.71% | 0.30% | 2.4% |
| 60 | 0.23 | 0.40 | 0.78% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.57 | 0.57 | 0.59 | 0.59 | 0.58 | 0.57 | 0.58 | 0.58 | 0.57 | 0.57 | 0.56 | 0.57 | 0.59 | 0.58 | 0.58 | 0.58 | 0.59 | 0.60 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 0.80 | 0.59 | 0.09 | -0.30 | 0.80 | 0.59 |
| 2013 | 0.20 | 0.27 | 0.02 | 0.69 | 0.18 | 0.27 | 0.02 |
| 2014 | 0.44 | 0.63 | 0.41 | 0.63 | 0.21 | 0.63 | 0.41 |
| 2015 | 1.36 | 1.46 | 1.31 | 0.86 | 0.57 | 1.46 | 1.31 |
| 2016 | -0.01 | -1.62 | -1.81 | -1.47 | -1.87 | -1.62 | -1.81 |
| 2017 | 0.50 | 0.69 | 0.49 | 0.28 | -0.09 | 0.69 | 0.49 |
| 2018 | 1.03 | 0.85 | 0.68 | 1.01 | 0.71 | 0.85 | 0.68 |
| 2019 | 0.02 | -0.30 | -0.45 | -0.26 | -0.52 | -0.30 | -0.45 |
| 2020 | 1.03 | 0.90 | 0.77 | 0.15 | -0.04 | 0.90 | 0.77 |
| 2021 | 0.75 | 0.12 | -0.02 | 0.60 | 0.31 | 0.12 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -34% of the gross P&L (12% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.98% against 1.32%).
- Against the market: long side 2.27% a year (Sharpe 0.66), short side -0.93% (Sharpe -0.45; positive = its names lagged the market); long share 170%. Raw: long 10.12%, short -8.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.27% | -0.19 | 0.26 |
| mid | 85% | 1.13% | 0.62 | 0.31 |
| high | 35% | 0.46% | 0.30 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.168% | 12.7% | 2328 |
| ENPH@2012-03-30 | ENPH | 0.117% | 8.9% | 989 |
| MRNA@2018-12-07 | MRNA | -0.115% | -8.7% | 525 |
| PCYC@2004-01-02 |  | 0.113% | 8.6% | 857 |
| ARWR@2004-09-03 | ARWR | 0.090% | 6.8% | 1389 |
| TROX@2012-06-18 | TROX | 0.083% | 6.2% | 1348 |
| HZNP@2011-07-28 | HZNP | 0.080% | 6.0% | 1993 |
| AVGO@2009-08-06 | AVGO | 0.079% | 5.9% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.074% | 5.6% | 2014 |
| BRKS@2004-01-02 | AZTA | 0.072% | 5.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00498 | 199.7% | 0.9953% | 7.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00272 | 281.1% | 0.7654% | 5.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00233 | 295.4% | -0.6884% | -5.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00292 | 168.1% | 0.4907% | 3.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00325 | 145.0% | 0.4706% | 3.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00299 | 140.1% | 0.4192% | 3.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00148 | 230.9% | -0.3423% | -2.6% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00381 | 82.2% | -0.3134% | -2.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00339 | 87.3% | 0.2959% | 2.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00308 | 95.1% | 0.2926% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -96% of the gross P&L (12% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.48% against 0.83%).
- Against the market: long side 1.95% a year (Sharpe 0.59), short side -1.10% (Sharpe -0.52; positive = its names lagged the market); long share 230%. Raw: long 9.80%, short -8.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -59% | -0.49% | -0.36 | 0.26 |
| mid | 115% | 0.95% | 0.55 | 0.32 |
| high | 44% | 0.37% | 0.24 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.137% | 16.6% | 2328 |
| ENPH@2012-03-30 | ENPH | 0.104% | 12.5% | 989 |
| PCYC@2004-01-02 |  | 0.102% | 12.3% | 857 |
| TSLA@2010-06-29 | TSLA | -0.088% | -10.7% | 2517 |
| INSM@2004-01-02 | INSM | -0.087% | -10.6% | 1963 |
| ARIA@2004-01-02 |  | 0.085% | 10.3% | 1227 |
| MRNA@2018-12-07 | MRNA | -0.082% | -10.0% | 525 |
| TROX@2012-06-18 | TROX | 0.078% | 9.4% | 1337 |
| BRKS@2004-01-02 | AZTA | 0.068% | 8.3% | 2517 |
| AVGO@2009-08-06 | AVGO | 0.068% | 8.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00420 | 199.7% | 0.8396% | 10.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00226 | 281.1% | 0.6347% | 7.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00184 | 295.4% | -0.5435% | -6.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00273 | 145.0% | 0.3961% | 4.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00153 | 230.9% | -0.3532% | -4.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00269 | 130.0% | -0.3501% | -4.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00210 | 140.1% | 0.2945% | 3.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00175 | 168.1% | 0.2941% | 3.6% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00381 | 72.9% | 0.2774% | 3.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00337 | 82.2% | -0.2768% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.82 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **42,940**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
