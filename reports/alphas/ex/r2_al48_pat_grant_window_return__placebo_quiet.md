# r2_al48_pat_grant_window_return__placebo_quiet

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks, quiet windows only; PLACEBO: the company's non-grant Tuesdays in place of its grant weeks (quiet ones).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.53** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.42 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 12% / 42% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.58 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 12% |
| event IC (scored names only), mean / t-stat | 0.0038 / 3.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.16% / -0.81% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.11 | -0.24 |
| residual Sharpe after momentum and reversal | 0.42 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.27 |
| rank IC x 100 | 0.38 | 0.46 |
| IC t-stat | 3.58 | 3.71 |
| P&L t-stat, gross, unsmoothed | -0.36 | -0.78 |
| Sharpe, gross, best-net half-life | 0.53 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.53 | **0.42** | 0.36 | -0.03 | 0.42 |
| unsmoothed (h0) | -0.11 | -0.24 | 0.28 | -0.09 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.07 | 0.07 | -0.07 | -0.06 | 0.60 | 0.03 | 0.36 | 0.13 | -0.30 | -0.27 | -0.21 | -0.20 | 0.25 | 0.44 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | -0.11 | -1.39% | 0.87% | 6.9% |
| 2 | -0.36 | 0.00 | -0.86% | 0.62% | 4.9% |
| 5 | -0.19 | 0.12 | -0.46% | 0.49% | 3.9% |
| 10 | -0.07 | 0.21 | -0.17% | 0.42% | 3.3% |
| 20 | 0.07 | 0.33 | 0.18% | 0.37% | 2.9% |
| 40 | 0.21 | 0.45 | 0.53% | 0.34% | 2.7% |
| 60 | 0.30 | 0.53 | 0.77% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.40 | 0.39 | 0.41 | 0.42 | 0.44 | 0.45 | 0.46 | 0.47 | 0.47 | 0.49 | 0.50 | 0.49 | 0.51 | 0.51 | 0.49 | 0.50 | 0.49 | 0.50 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.65 | 1.37 | -0.98 | -1.61 | 1.65 | 1.37 |
| 2013 | -0.10 | -0.98 | -1.31 | -1.49 | -2.21 | -0.98 | -1.31 |
| 2014 | 0.05 | 0.07 | -0.25 | -1.29 | -1.96 | 0.07 | -0.25 |
| 2015 | 0.78 | 1.38 | 1.16 | 0.40 | -0.06 | 1.38 | 1.16 |
| 2016 | 0.41 | -0.05 | -0.30 | 0.93 | 0.40 | -0.05 | -0.30 |
| 2017 | 0.28 | 0.53 | 0.24 | -0.03 | -0.57 | 0.53 | 0.24 |
| 2018 | 0.78 | 1.19 | 0.97 | 0.70 | 0.25 | 1.19 | 0.97 |
| 2019 | 0.21 | 0.28 | 0.10 | 0.13 | -0.30 | 0.28 | 0.10 |
| 2020 | 1.00 | 0.67 | 0.49 | 0.06 | -0.25 | 0.67 | 0.49 |
| 2021 | 0.34 | 0.24 | 0.04 | -0.68 | -1.13 | 0.24 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.53

- Top 1% of name-days: -72% of the gross P&L (12% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.05% against 1.35%).
- Against the market: long side 2.16% a year (Sharpe 0.71), short side -0.81% (Sharpe -0.38; positive = its names lagged the market); long share 160%. Raw: long 10.02%, short -8.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.16% | -0.12 | 0.27 |
| mid | 89% | 1.19% | 0.77 | 0.32 |
| high | 23% | 0.32% | 0.27 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.114% | 8.5% | 2328 |
| ITCI@2014-01-31 | ITCI | 0.110% | 8.2% | 1595 |
| PCYC@2004-01-02 |  | 0.107% | 7.9% | 857 |
| INHX@2004-06-04 |  | 0.098% | 7.3% | 40 |
| ROKU@2017-09-28 | ROKU | -0.093% | -6.9% | 819 |
| STMP@2004-01-02 |  | 0.092% | 6.8% | 2475 |
| NVAX@2004-01-02 | NVAX | -0.087% | -6.5% | 924 |
| LPSN@2004-01-02 | LPSN | 0.078% | 5.8% | 1861 |
| ANAC@2010-11-24 |  | 0.071% | 5.3% | 568 |
| MPWR@2004-11-19 | MPWR | 0.071% | 5.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00665 | 140.1% | 0.9322% | 6.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00219 | 295.4% | 0.6464% | 4.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00318 | 193.5% | 0.6152% | 4.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00308 | 199.7% | 0.6149% | 4.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00150 | 281.1% | 0.4204% | 3.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00469 | 82.2% | -0.3855% | -2.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00413 | 86.9% | 0.3587% | 2.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00255 | 130.0% | -0.3315% | -2.5% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00353 | 78.6% | 0.2776% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00183 | 145.0% | -0.2655% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: 429% of the gross P&L (12% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.48% against -0.27%).
- Against the market: long side 1.26% a year (Sharpe 0.43), short side -1.51% (Sharpe -0.70; positive = its names lagged the market); long share -497%. Raw: long 9.11%, short -9.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 179% | -0.48% | -0.38 | 0.27 |
| mid | -203% | 0.55% | 0.41 | 0.32 |
| high | 124% | -0.33% | -0.31 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.078% | -29.1% | 1227 |
| MGNX@2013-10-10 | MGNX | 0.076% | -28.4% | 1742 |
| ROKU@2017-09-28 | ROKU | -0.075% | 28.0% | 819 |
| IRBT@2005-11-09 | IRBT | 0.065% | -24.3% | 2517 |
| INHX@2004-06-04 |  | 0.065% | -24.3% | 40 |
| ALKS@2004-01-02 | ALKS | -0.065% | 24.1% | 2276 |
| RDYN@2006-06-28 | CSII | -0.063% | 23.3% | 1616 |
| MLNX@2007-02-08 |  | -0.061% | 22.5% | 2096 |
| CROX@2006-02-08 | CROX | -0.059% | 22.0% | 2517 |
| W@2014-10-02 | W | -0.059% | 21.8% | 473 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00310 | 230.9% | 0.7153% | -26.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00447 | 140.1% | 0.6268% | -23.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00314 | 172.2% | 0.5405% | -20.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00199 | 199.7% | 0.3984% | -14.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00124 | 295.4% | 0.3658% | -13.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00255 | 130.0% | -0.3315% | 12.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00248 | 130.4% | 0.3229% | -12.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00113 | 281.1% | 0.3185% | -11.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00161 | 193.5% | 0.3123% | -11.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00174 | 171.6% | -0.2994% | 11.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.48 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **45,180**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
