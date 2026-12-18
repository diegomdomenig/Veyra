# r2_al48_pat_grant_window_return__posdm

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; sum (max(r_g, 0) - 1 / sqrt(2 pi)) / sqrt(weeks) over 26 weeks (the positive part less its no-news mean).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.03** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.15 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.03 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1607% / 12% / 247% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.71 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.74% / -1.67% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.05 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.05 | -0.10 |
| residual Sharpe after momentum and reversal | -0.15 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | -0.03 |
| rank IC x 100 | 0.27 | 0.32 |
| IC t-stat | 2.71 | 2.54 |
| P&L t-stat, gross, unsmoothed | -0.15 | -0.31 |
| Sharpe, gross, best-net half-life | 0.03 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.26 |
| best-net half-life | 40 | 40 |
| style R² | 0.35 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.03 | **-0.15** | 0.27 | -0.05 | 0.32 |
| unsmoothed (h0) | -0.05 | -0.10 | 0.23 | -0.10 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | 0.07 | 0.09 | -0.04 | -0.06 | 0.55 | 0.05 | 0.20 | 0.16 | -0.23 | -0.17 | -0.22 | -0.11 | 0.13 | 0.35 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.05 | -1.15% | 0.81% | 6.4% |
| 2 | -0.41 | -0.03 | -0.89% | 0.58% | 4.6% |
| 5 | -0.33 | 0.00 | -0.72% | 0.47% | 3.7% |
| 10 | -0.27 | 0.03 | -0.60% | 0.41% | 3.3% |
| 20 | -0.25 | 0.03 | -0.55% | 0.37% | 2.9% |
| 40 | -0.23 | 0.03 | -0.52% | 0.33% | 2.6% |
| 60 | -0.26 | -0.01 | -0.60% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.26 | 0.28 | 0.27 | 0.27 | 0.27 | 0.27 | 0.28 | 0.29 | 0.28 | 0.30 | 0.29 | 0.31 | 0.32 | 0.32 | 0.31 | 0.32 | 0.32 | 0.34 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.14 | -0.45 | -0.84 | -1.44 | 0.09 | -0.19 |
| 2013 | 0.60 | 1.56 | 1.17 | 2.04 | 1.34 | 1.06 | 0.70 |
| 2014 | -0.01 | -0.52 | -0.87 | -0.37 | -1.05 | -0.70 | -1.02 |
| 2015 | 0.45 | -0.71 | -1.02 | -0.12 | -0.69 | -0.96 | -1.25 |
| 2016 | 0.03 | -0.05 | -0.40 | -0.61 | -1.19 | 0.06 | -0.26 |
| 2017 | 0.23 | -0.40 | -0.68 | -0.74 | -1.23 | -0.20 | -0.47 |
| 2018 | 1.05 | 1.17 | 0.92 | 1.26 | 0.80 | 1.07 | 0.84 |
| 2019 | 0.27 | 0.15 | -0.11 | -0.19 | -0.68 | 0.13 | -0.10 |
| 2020 | 0.28 | 0.08 | -0.13 | 0.13 | -0.20 | 0.17 | -0.03 |
| 2021 | -0.03 | -0.76 | -1.04 | -0.80 | -1.25 | -0.61 | -0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.03

- Top 1% of name-days: -1607% of the gross P&L (12% of the absolute contributions); top 10 names: 247%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.06% against 0.06%).
- Against the market: long side 1.66% a year (Sharpe 0.60), short side -1.58% (Sharpe -0.72; positive = its names lagged the market); long share 2178%. Raw: long 9.51%, short -9.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -310% | -0.20% | -0.19 | 0.24 |
| mid | 90% | 0.06% | 0.05 | 0.30 |
| high | 320% | 0.20% | 0.15 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.112% | 177.0% | 989 |
| MNK@2013-07-01 | MNK | -0.103% | -162.5% | 1302 |
| SQ@2015-11-19 | SQ | 0.093% | 147.4% | 1279 |
| PBYI@2012-10-19 | PBYI | -0.092% | -145.5% | 1924 |
| CPS@2013-10-17 | CPS | 0.075% | 118.7% | 1428 |
| TDSC@2004-01-02 | DDD | 0.069% | 110.0% | 2434 |
| EXAS@2004-01-02 | EXAS | 0.061% | 97.3% | 2517 |
| ONNN@2004-01-02 | ON | -0.059% | -93.9% | 2517 |
| PINS@2019-04-18 | PINS | -0.059% | -93.7% | 442 |
| MU@2004-01-02 | MU | 0.058% | 92.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00231 | 295.4% | -0.6811% | -108.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00227 | 199.7% | 0.4540% | 72.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00247 | 130.4% | 0.3222% | 51.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00469 | 68.6% | 0.3221% | 51.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00176 | 168.1% | -0.2953% | -46.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00244 | 120.1% | 0.2930% | 46.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00272 | 98.0% | -0.2664% | -42.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00183 | 145.0% | -0.2651% | -42.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00344 | 76.3% | 0.2630% | 41.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00274 | 95.1% | -0.2606% | -41.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 929% of the gross P&L (11% of the absolute contributions); top 10 names: -127%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.13% against -0.10%).
- Against the market: long side 1.54% a year (Sharpe 0.57), short side -1.63% (Sharpe -0.74; positive = its names lagged the market); long share -1622%. Raw: long 9.40%, short -9.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 162% | -0.16% | -0.15 | 0.24 |
| mid | 61% | -0.06% | -0.05 | 0.30 |
| high | -124% | 0.12% | 0.09 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.088% | -90.6% | 989 |
| MNK@2013-07-01 | MNK | -0.088% | 90.3% | 1302 |
| PBYI@2012-10-19 | PBYI | -0.073% | 75.5% | 1924 |
| SQ@2015-11-19 | SQ | 0.070% | -71.7% | 1279 |
| CPS@2013-10-17 | CPS | 0.070% | -71.6% | 1428 |
| ARRY@2004-01-02 |  | -0.066% | 68.3% | 1023 |
| MU@2004-01-02 | MU | 0.066% | -68.1% | 2517 |
| SPR@2006-11-21 | SPR | -0.061% | 62.6% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.060% | -61.9% | 2517 |
| AVII@2004-01-02 | SRPT | 0.058% | -60.0% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00147 | 295.4% | -0.4357% | 44.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00213 | 199.7% | 0.4251% | -43.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00446 | 84.2% | 0.3757% | -38.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00275 | 130.4% | 0.3591% | -37.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00234 | 145.0% | -0.3394% | 35.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00433 | 68.6% | 0.2971% | -30.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00120 | 230.9% | -0.2765% | 28.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00135 | 193.5% | 0.2615% | -27.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00265 | 98.0% | -0.2598% | 26.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00215 | 120.1% | 0.2583% | -26.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.24 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **43,360**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
