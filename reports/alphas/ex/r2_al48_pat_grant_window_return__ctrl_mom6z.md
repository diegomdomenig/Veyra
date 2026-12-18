# r2_al48_pat_grant_window_return__ctrl_mom6z

AL48 control: the dense version of G, sum of industry-adjusted returns over rows t-128 .. t-1 / (sqrt 128 * sigma63), on E_pat.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.15 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.21 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -126% / 13% / 67% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.55 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 2.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.89% / -1.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.12 | -0.18 |
| residual Sharpe after momentum and reversal | -0.15 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.12 |
| rank IC x 100 | 0.55 | 0.51 |
| IC t-stat | 2.55 | 2.00 |
| P&L t-stat, gross, unsmoothed | -0.37 | -0.55 |
| Sharpe, gross, best-net half-life | 0.26 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.79 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **-0.15** | 0.99 | -0.03 | 0.84 |
| unsmoothed (h0) | -0.12 | -0.28 | 0.73 | -0.36 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.14 | 0.17 | 0.04 | -0.06 | -0.01 | 0.85 | 0.00 | 0.35 | 0.21 | -0.33 | -0.33 | -0.29 | -0.27 | 0.27 | 0.79 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | -0.12 | -2.33% | 1.54% | 12.2% |
| 2 | -0.27 | -0.05 | -1.21% | 0.74% | 5.9% |
| 5 | -0.15 | 0.03 | -0.67% | 0.54% | 4.3% |
| 10 | -0.06 | 0.10 | -0.25% | 0.45% | 3.6% |
| 20 | 0.03 | 0.17 | 0.15% | 0.40% | 3.1% |
| 40 | 0.10 | 0.23 | 0.50% | 0.36% | 2.9% |
| 60 | 0.14 | 0.26 | 0.68% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | 0.53 | 0.56 | 0.57 | 0.56 | 0.60 | 0.61 | 0.64 | 0.65 | 0.64 | 0.63 | 0.66 | 0.67 | 0.68 | 0.68 | 0.68 | 0.70 | 0.71 | 0.70 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | 0.13 | -0.01 | -1.13 | -1.67 | 0.13 | -0.01 |
| 2013 | 0.50 | 1.46 | 1.26 | 1.64 | 0.95 | 1.46 | 1.26 |
| 2014 | 0.14 | -0.21 | -0.40 | -0.34 | -0.91 | -0.21 | -0.40 |
| 2015 | 1.62 | 0.87 | 0.76 | 0.79 | 0.40 | 0.87 | 0.76 |
| 2016 | -0.31 | -1.71 | -1.87 | -1.53 | -2.13 | -1.71 | -1.87 |
| 2017 | 1.05 | 1.18 | 1.04 | 0.61 | 0.12 | 1.18 | 1.04 |
| 2018 | 1.35 | 0.57 | 0.44 | 0.93 | 0.49 | 0.57 | 0.44 |
| 2019 | 0.08 | -0.63 | -0.75 | -0.91 | -1.34 | -0.63 | -0.75 |
| 2020 | 0.77 | 0.36 | 0.28 | -0.41 | -0.63 | 0.36 | 0.28 |
| 2021 | 0.64 | 0.69 | 0.57 | -0.29 | -0.71 | 0.69 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: -126% of the gross P&L (13% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 1.00% against 1.29%).
- Against the market: long side 2.89% a year (Sharpe 0.70), short side -1.58% (Sharpe -0.63; positive = its names lagged the market); long share 220%. Raw: long 10.74%, short -9.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -55% | -0.70% | -0.47 | 0.25 |
| mid | 106% | 1.36% | 0.60 | 0.31 |
| high | 49% | 0.63% | 0.25 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.126% | 9.8% | 695 |
| ENPH@2012-03-30 | ENPH | 0.126% | 9.8% | 989 |
| IMMU@2004-01-02 |  | 0.114% | 8.9% | 926 |
| PCYC@2004-01-02 |  | 0.113% | 8.8% | 857 |
| INHX@2004-06-04 |  | 0.109% | 8.5% | 40 |
| AVII@2004-01-02 | SRPT | 0.104% | 8.1% | 2328 |
| NVDA@2004-01-02 | NVDA | 0.103% | 8.0% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.099% | -7.7% | 1742 |
| ARIA@2004-01-02 |  | 0.085% | 6.6% | 1227 |
| LSCC@2004-01-02 | LSCC | 0.081% | 6.3% | 1933 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00743 | 140.1% | 1.0411% | 8.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00272 | 281.1% | 0.7648% | 6.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00944 | 68.6% | 0.6477% | 5.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00323 | 199.7% | 0.6445% | 5.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00409 | 145.0% | 0.5922% | 4.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00228 | 230.9% | -0.5255% | -4.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00389 | 103.9% | 0.4036% | 3.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00416 | 95.1% | -0.3952% | -3.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00400 | 98.0% | 0.3920% | 3.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00326 | 120.1% | -0.3916% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 374% of the gross P&L (12% of the absolute contributions); top 10 names: -111%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.67% against -0.55%).
- Against the market: long side 1.55% a year (Sharpe 0.41), short side -2.07% (Sharpe -0.83; positive = its names lagged the market); long share -300%. Raw: long 9.39%, short -9.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 153% | -0.83% | -0.61 | 0.25 |
| mid | -65% | 0.35% | 0.18 | 0.31 |
| high | 12% | -0.07% | -0.03 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.086% | -15.7% | 2014 |
| NVDA@2004-01-02 | NVDA | 0.083% | -15.2% | 2517 |
| TDSC@2004-01-02 | DDD | 0.081% | -14.8% | 2434 |
| PCYC@2004-01-02 |  | 0.078% | -14.2% | 857 |
| ENPH@2012-03-30 | ENPH | 0.075% | -13.8% | 989 |
| INHX@2004-06-04 |  | 0.073% | -13.4% | 40 |
| AXSM@2015-11-19 | AXSM | 0.069% | -12.7% | 695 |
| INSM@2004-01-02 | INSM | -0.069% | 12.7% | 1963 |
| GPAC@2015-10-29 | PRPL | 0.064% | -11.8% | 442 |
| AVII@2004-01-02 | SRPT | 0.063% | -11.6% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00498 | 140.1% | 0.6985% | -12.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00217 | 281.1% | 0.6090% | -11.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00179 | 295.4% | -0.5293% | 9.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00247 | 199.7% | 0.4941% | -9.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00262 | 170.8% | -0.4479% | 8.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00244 | 171.6% | -0.4187% | 7.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00280 | 145.0% | 0.4066% | -7.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00311 | 130.0% | -0.4042% | 7.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00562 | 68.6% | 0.3856% | -7.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00355 | 89.7% | -0.3185% | 5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.49 | 0.82 |

## Trials

Trials in this window, every evaluation counted: **41,974**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
