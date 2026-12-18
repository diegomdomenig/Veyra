# r2_al48_pat_grant_window_return__placebo_w13

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 13 weeks; PLACEBO: the company's non-grant Tuesdays in place of its grant weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.23 / -0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / -0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -74% / 13% / 44% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 13% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.13% / -0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.37 | -0.49 |
| residual Sharpe after momentum and reversal | 0.23 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.19 |
| rank IC x 100 | 0.20 | 0.14 |
| IC t-stat | 1.65 | 0.99 |
| P&L t-stat, gross, unsmoothed | -1.17 | -1.62 |
| Sharpe, gross, best-net half-life | 0.40 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.23** | 0.61 | -0.04 | 0.65 |
| unsmoothed (h0) | -0.37 | -0.41 | 0.29 | -0.20 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | 0.16 | 0.05 | -0.07 | -0.00 | 0.77 | 0.02 | 0.33 | 0.20 | -0.31 | -0.30 | -0.27 | -0.24 | 0.24 | 0.65 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | -0.37 | -2.41% | 1.18% | 9.3% |
| 2 | -0.66 | -0.25 | -1.77% | 0.85% | 6.8% |
| 5 | -0.39 | -0.06 | -1.07% | 0.67% | 5.3% |
| 10 | -0.17 | 0.11 | -0.50% | 0.56% | 4.5% |
| 20 | 0.02 | 0.26 | 0.06% | 0.49% | 3.9% |
| 40 | 0.14 | 0.35 | 0.46% | 0.43% | 3.4% |
| 60 | 0.21 | 0.40 | 0.74% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.22 | 0.26 | 0.31 | 0.31 | 0.29 | 0.30 | 0.35 | 0.41 | 0.41 | 0.42 | 0.43 | 0.44 | 0.42 | 0.43 | 0.40 | 0.42 | 0.46 | 0.49 | 0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.52 | 0.15 | -0.08 | -1.65 | -2.31 | 0.15 | -0.08 |
| 2013 | -0.16 | 0.58 | 0.28 | -0.33 | -1.10 | 0.58 | 0.28 |
| 2014 | -0.02 | -0.18 | -0.45 | -0.36 | -1.09 | -0.18 | -0.45 |
| 2015 | 0.72 | 1.42 | 1.24 | 0.15 | -0.42 | 1.42 | 1.24 |
| 2016 | -0.16 | -1.19 | -1.44 | -1.07 | -1.65 | -1.19 | -1.44 |
| 2017 | 0.03 | 0.39 | 0.17 | -0.81 | -1.43 | 0.39 | 0.17 |
| 2018 | 0.75 | 1.07 | 0.89 | 0.45 | -0.06 | 1.07 | 0.89 |
| 2019 | -0.03 | -0.23 | -0.41 | -0.40 | -0.95 | -0.23 | -0.41 |
| 2020 | 0.70 | 0.70 | 0.57 | -0.30 | -0.65 | 0.70 | 0.57 |
| 2021 | 0.74 | 0.72 | 0.55 | 0.06 | -0.47 | 0.72 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -74% of the gross P&L (13% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.17% against 1.40%).
- Against the market: long side 2.13% a year (Sharpe 0.61), short side -0.71% (Sharpe -0.32; positive = its names lagged the market); long share 150%. Raw: long 9.98%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.09% | -0.06 | 0.27 |
| mid | 89% | 1.24% | 0.68 | 0.32 |
| high | 18% | 0.25% | 0.16 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.141% | 10.1% | 2328 |
| PCYC@2004-01-02 |  | 0.127% | 9.1% | 857 |
| ARIA@2004-01-02 |  | 0.100% | 7.2% | 1227 |
| ICPT@2012-10-11 | ICPT | -0.095% | -6.8% | 2014 |
| MNK@2013-07-01 | MNK | 0.091% | 6.5% | 1302 |
| TNDM@2013-11-14 | TNDM | 0.088% | 6.3% | 903 |
| TROX@2012-06-18 | TROX | 0.086% | 6.1% | 1348 |
| TSLA@2010-06-29 | TSLA | -0.086% | -6.1% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.084% | 6.0% | 1449 |
| TEX@2004-01-02 | TEX | 0.077% | 5.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00695 | 199.7% | 1.3889% | 10.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00199 | 281.1% | -0.5587% | -4.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00392 | 140.1% | 0.5496% | 3.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00327 | 130.0% | -0.4257% | -3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00230 | 168.1% | 0.3871% | 2.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00437 | 84.2% | -0.3677% | -2.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00298 | 120.1% | 0.3581% | 2.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00358 | 95.1% | -0.3402% | -2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00198 | 171.6% | -0.3402% | -2.4% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00466 | 72.9% | 0.3394% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 138% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -1.00% against -0.99%).
- Against the market: long side 0.66% a year (Sharpe 0.23), short side -1.63% (Sharpe -0.70; positive = its names lagged the market); long share -68%. Raw: long 8.51%, short -9.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | -0.73% | -0.57 | 0.27 |
| mid | -13% | 0.13% | 0.09 | 0.33 |
| high | 39% | -0.39% | -0.30 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -0.095% | 9.7% | 2338 |
| ZGNX@2010-11-23 | ZGNX | -0.084% | 8.5% | 1342 |
| MNK@2013-07-01 | MNK | 0.082% | -8.3% | 1302 |
| INSM@2004-01-02 | INSM | -0.069% | 7.0% | 1963 |
| NLNK@2011-11-11 | NLNK | -0.066% | 6.7% | 695 |
| PCYC@2004-01-02 |  | 0.065% | -6.6% | 857 |
| ICPT@2012-10-11 | ICPT | -0.063% | 6.4% | 2014 |
| AVII@2004-01-02 | SRPT | 0.062% | -6.3% | 2328 |
| AFFY@2006-12-15 | AFFY | 0.062% | -6.3% | 290 |
| DERM@2014-10-03 |  | -0.061% | 6.2% | 755 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00327 | 199.7% | 0.6532% | -6.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00260 | 193.5% | 0.5023% | -5.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00183 | 230.9% | 0.4217% | -4.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00221 | 171.6% | -0.3786% | 3.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00239 | 145.0% | -0.3460% | 3.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00189 | 172.2% | -0.3251% | 3.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00184 | 168.1% | 0.3100% | -3.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00256 | 120.1% | 0.3077% | -3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00235 | 130.0% | -0.3057% | 3.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00311 | 97.6% | -0.3041% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.25 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **42,800**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
