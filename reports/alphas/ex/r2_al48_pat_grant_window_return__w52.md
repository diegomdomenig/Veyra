# r2_al48_pat_grant_window_return__w52

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 52 weeks (variant e).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.26 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.07 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -481% / 12% / 128% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.68 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / -1.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.02 | -0.18 |
| residual Sharpe after momentum and reversal | -0.26 | -0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | -0.08 |
| rank IC x 100 | 0.33 | 0.31 |
| IC t-stat | 2.68 | 2.19 |
| P&L t-stat, gross, unsmoothed | -0.06 | -0.59 |
| Sharpe, gross, best-net half-life | 0.07 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.07 | **-0.26** | 0.35 | 0.01 | 0.45 |
| unsmoothed (h0) | -0.02 | -0.27 | 0.36 | -0.06 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.11 | 0.15 | 0.05 | -0.04 | -0.02 | 0.62 | -0.00 | 0.31 | 0.10 | -0.31 | -0.25 | -0.26 | -0.22 | 0.24 | 0.44 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | -0.02 | -0.93% | 0.64% | 5.1% |
| 2 | -0.31 | -0.01 | -0.73% | 0.46% | 3.6% |
| 5 | -0.27 | -0.01 | -0.65% | 0.38% | 3.1% |
| 10 | -0.25 | -0.01 | -0.61% | 0.34% | 2.7% |
| 20 | -0.25 | -0.01 | -0.59% | 0.31% | 2.5% |
| 40 | -0.20 | 0.03 | -0.47% | 0.29% | 2.3% |
| 60 | -0.15 | 0.07 | -0.37% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.31 | 0.31 | 0.32 | 0.32 | 0.32 | 0.32 | 0.31 | 0.33 | 0.33 | 0.34 | 0.34 | 0.36 | 0.35 | 0.35 | 0.36 | 0.37 | 0.37 | 0.37 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.37 | -0.64 | -0.50 | -0.95 | -0.37 | -0.64 |
| 2013 | 0.66 | 0.72 | 0.39 | 1.34 | 0.78 | 0.72 | 0.39 |
| 2014 | 0.23 | -1.08 | -1.40 | -0.03 | -0.56 | -1.08 | -1.40 |
| 2015 | 0.64 | -0.03 | -0.25 | 0.69 | 0.29 | -0.03 | -0.25 |
| 2016 | -0.01 | 0.16 | -0.10 | -0.61 | -1.07 | 0.16 | -0.10 |
| 2017 | 0.46 | 0.07 | -0.18 | -0.74 | -1.15 | 0.07 | -0.18 |
| 2018 | 0.59 | 0.27 | 0.06 | 0.79 | 0.46 | 0.27 | 0.06 |
| 2019 | 0.47 | -0.43 | -0.61 | -0.82 | -1.12 | -0.43 | -0.61 |
| 2020 | 0.59 | 0.79 | 0.61 | 0.19 | -0.06 | 0.79 | 0.61 |
| 2021 | -0.24 | 0.14 | -0.10 | -0.30 | -0.73 | 0.14 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.07

- Top 1% of name-days: -481% of the gross P&L (12% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.16% against 0.16%).
- Against the market: long side 1.63% a year (Sharpe 0.56), short side -1.45% (Sharpe -0.70; positive = its names lagged the market); long share 910%. Raw: long 9.48%, short -9.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 0.11% | 0.11 | 0.25 |
| mid | -91% | -0.15% | -0.13 | 0.30 |
| high | 125% | 0.21% | 0.14 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.111% | 67.4% | 1279 |
| SGMS@2004-01-02 | SGMS | -0.092% | -56.2% | 2517 |
| RNG@2013-09-27 | RNG | 0.090% | 54.9% | 1616 |
| NVDA@2004-01-02 | NVDA | 0.086% | 52.3% | 2517 |
| HTI@2004-11-01 | HALO | -0.081% | -49.3% | 2517 |
| TDSC@2004-01-02 | DDD | 0.081% | 49.1% | 2434 |
| TSLA@2010-06-29 | TSLA | 0.079% | 48.0% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.078% | 47.3% | 989 |
| TEX@2004-01-02 | TEX | -0.072% | -43.9% | 2517 |
| Z@2011-07-20 | Z | -0.069% | -41.7% | 964 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00384 | 199.7% | -0.7674% | -46.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00132 | 295.4% | 0.3893% | 23.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00259 | 119.6% | -0.3099% | -18.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00271 | 112.2% | -0.3036% | -18.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00294 | 95.1% | -0.2791% | -17.0% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00325 | 83.4% | 0.2710% | 16.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00312 | -84.5% | 0.2639% | 16.1% | yes |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00336 | 78.6% | 0.2639% | 16.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00277 | 92.4% | 0.2557% | 15.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00132 | 193.5% | 0.2557% | 15.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: 2760% of the gross P&L (11% of the absolute contributions); top 10 names: -337%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against -0.04%).
- Against the market: long side 1.63% a year (Sharpe 0.56), short side -1.66% (Sharpe -0.78; positive = its names lagged the market); long share -5229%. Raw: long 9.48%, short -9.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | -0.01% | -0.01 | 0.24 |
| mid | 249% | -0.11% | -0.09 | 0.30 |
| high | -182% | 0.08% | 0.05 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.089% | -207.0% | 1279 |
| HTI@2004-11-01 | HALO | -0.085% | 198.2% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.081% | -187.6% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.079% | 183.7% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.074% | -172.9% | 989 |
| TEX@2004-01-02 | TEX | -0.073% | 169.8% | 2517 |
| RNG@2013-09-27 | RNG | 0.068% | -157.9% | 1616 |
| NVDA@2004-01-02 | NVDA | 0.067% | -155.7% | 2517 |
| TDSC@2004-01-02 | DDD | 0.067% | -155.6% | 2434 |
| MGNX@2013-10-10 | MGNX | -0.064% | 148.3% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00303 | 199.7% | -0.6057% | 141.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00152 | 295.4% | 0.4492% | -104.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00143 | 230.9% | -0.3300% | 76.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00273 | 119.6% | -0.3263% | 76.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00245 | 112.2% | -0.2746% | 64.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00316 | -84.5% | 0.2669% | -62.2% | yes |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00315 | -82.8% | -0.2611% | 60.9% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00248 | 97.6% | -0.2420% | 56.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00290 | 83.4% | 0.2418% | -56.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00252 | 95.1% | -0.2398% | 55.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.25 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **42,870**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
