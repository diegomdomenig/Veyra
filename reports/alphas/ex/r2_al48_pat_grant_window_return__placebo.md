# r2_al48_pat_grant_window_return__placebo

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks; PLACEBO: the company's non-grant Tuesdays in place of its grant weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.12 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.27 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -57% / 13% / 48% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | 0.0043 / 2.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.20% / -0.92% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.01 | -0.12 |
| residual Sharpe after momentum and reversal | 0.12 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.12 |
| rank IC x 100 | 0.40 | 0.39 |
| IC t-stat | 2.94 | 2.47 |
| P&L t-stat, gross, unsmoothed | -0.03 | -0.40 |
| Sharpe, gross, best-net half-life | 0.37 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.69 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.12** | 0.64 | -0.02 | 0.70 |
| unsmoothed (h0) | -0.01 | -0.17 | 0.46 | -0.16 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.18 | 0.04 | -0.07 | 0.03 | 0.80 | -0.01 | 0.35 | 0.15 | -0.32 | -0.31 | -0.28 | -0.25 | 0.26 | 0.69 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.01 | -1.19% | 0.92% | 7.3% |
| 2 | -0.24 | 0.06 | -0.71% | 0.64% | 5.1% |
| 5 | -0.10 | 0.15 | -0.29% | 0.50% | 4.0% |
| 10 | 0.01 | 0.23 | 0.04% | 0.43% | 3.4% |
| 20 | 0.11 | 0.31 | 0.34% | 0.38% | 3.0% |
| 40 | 0.16 | 0.34 | 0.54% | 0.35% | 2.8% |
| 60 | 0.20 | 0.37 | 0.68% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.41 | 0.42 | 0.43 | 0.44 | 0.45 | 0.47 | 0.49 | 0.49 | 0.47 | 0.48 | 0.50 | 0.49 | 0.50 | 0.49 | 0.47 | 0.48 | 0.48 | 0.50 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.67 | 0.45 | -1.12 | -1.69 | 0.67 | 0.45 |
| 2013 | 0.18 | 1.35 | 1.07 | 1.11 | 0.47 | 1.35 | 1.07 |
| 2014 | 0.07 | 0.27 | 0.03 | -0.51 | -1.04 | 0.27 | 0.03 |
| 2015 | 0.95 | 1.30 | 1.13 | 0.65 | 0.25 | 1.30 | 1.13 |
| 2016 | -0.06 | -2.06 | -2.28 | -1.13 | -1.62 | -2.06 | -2.28 |
| 2017 | 0.14 | 0.31 | 0.11 | -0.43 | -0.90 | 0.31 | 0.11 |
| 2018 | 1.08 | 1.20 | 1.02 | 1.34 | 0.95 | 1.20 | 1.02 |
| 2019 | 0.19 | -0.44 | -0.60 | -0.53 | -0.89 | -0.44 | -0.60 |
| 2020 | 1.13 | 0.53 | 0.42 | 0.14 | -0.10 | 0.53 | 0.42 |
| 2021 | 0.60 | 0.56 | 0.41 | 0.03 | -0.35 | 0.56 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: -57% of the gross P&L (13% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.91% against 1.27%).
- Against the market: long side 2.20% a year (Sharpe 0.63), short side -0.92% (Sharpe -0.43; positive = its names lagged the market); long share 172%. Raw: long 10.06%, short -8.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -43% | -0.55% | -0.38 | 0.27 |
| mid | 107% | 1.36% | 0.74 | 0.32 |
| high | 36% | 0.46% | 0.29 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.139% | 11.0% | 2328 |
| PCYC@2004-01-02 |  | 0.134% | 10.6% | 857 |
| ENPH@2012-03-30 | ENPH | 0.102% | 8.1% | 989 |
| ARIA@2004-01-02 |  | 0.093% | 7.3% | 1227 |
| MRNA@2018-12-07 | MRNA | -0.083% | -6.6% | 525 |
| TSLA@2010-06-29 | TSLA | -0.083% | -6.5% | 2517 |
| TROX@2012-06-18 | TROX | 0.082% | 6.5% | 1348 |
| TNDM@2013-11-14 | TNDM | 0.080% | 6.3% | 903 |
| ARWR@2004-09-03 | ARWR | 0.072% | 5.7% | 1389 |
| TEAM@2015-12-10 | TEAM | 0.069% | 5.4% | 1074 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00523 | 199.7% | 1.0437% | 8.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00246 | 281.1% | 0.6926% | 5.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00337 | 140.1% | 0.4724% | 3.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00227 | 168.1% | 0.3824% | 3.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00291 | 130.0% | -0.3785% | -3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00224 | 145.0% | 0.3254% | 2.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00472 | 68.6% | 0.3238% | 2.6% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00428 | 72.9% | 0.3120% | 2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00132 | 230.9% | -0.3042% | -2.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00356 | 84.2% | -0.2997% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 4461% of the gross P&L (12% of the absolute contributions); top 10 names: -999%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.17% against -0.03%).
- Against the market: long side 1.38% a year (Sharpe 0.44), short side -1.38% (Sharpe -0.63; positive = its names lagged the market); long share 44222%. Raw: long 9.23%, short -9.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2390% | -0.63% | -0.48 | 0.27 |
| mid | -2390% | 0.63% | 0.41 | 0.32 |
| high | 101% | -0.03% | -0.02 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.103% | 393.0% | 1826 |
| PCYC@2004-01-02 |  | 0.092% | -352.3% | 857 |
| MNK@2013-07-01 | MNK | 0.076% | -290.0% | 1302 |
| ARIA@2004-01-02 |  | 0.076% | -288.4% | 1227 |
| ALKS@2004-01-02 | ALKS | -0.067% | 256.8% | 2276 |
| SEDG@2015-03-26 | SEDG | 0.066% | -252.5% | 1449 |
| ARRY@2004-01-02 |  | 0.062% | -235.7% | 1023 |
| MVSN@2004-01-02 |  | 0.061% | -234.5% | 1196 |
| PANL@2004-01-02 | OLED | -0.059% | 225.5% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.058% | -221.0% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00339 | 199.7% | 0.6763% | -258.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00223 | 230.9% | 0.5147% | -196.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00176 | 281.1% | 0.4935% | -188.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00246 | 170.8% | -0.4209% | 160.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00304 | 130.0% | -0.3950% | 151.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00217 | 171.6% | -0.3725% | 142.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00488 | 68.6% | 0.3346% | -127.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00155 | 193.5% | -0.3005% | 114.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00166 | 168.1% | 0.2790% | -106.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00281 | 97.6% | -0.2747% | 105.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.57 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **41,904**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
