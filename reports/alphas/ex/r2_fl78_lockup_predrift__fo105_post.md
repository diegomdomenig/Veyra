# r2_fl78_lockup_predrift__fo105_post

FL78 follow-on lock-up, after the date (adapted to members; post hoc): -1 on X' and the 9 sessions after it, X' = the offering's known date + 105 calendar days, for equity offerings (424B7 resale, 424B4, 424B5; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.07 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.01 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1096% / 54% / 255% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.73 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0044 / -0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -1.35% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / -0.54% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | 0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.05 | 0.06 |
| residual Sharpe after momentum and reversal | 0.07 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | 0.14 |
| rank IC x 100 | -0.38 | -0.02 |
| IC t-stat | -1.73 | -0.10 |
| P&L t-stat, gross, unsmoothed | -0.15 | 0.17 |
| Sharpe, gross, best-net half-life | -0.17 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.05 | **0.07** | -0.31 | -0.08 | 0.05 |
| unsmoothed (h0) | -0.05 | 0.07 | -0.31 | -0.08 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | -0.31 | 0.08 | -0.02 | -0.25 | -0.42 | 0.10 | -0.26 | 0.06 | 0.22 | 0.25 | 0.34 | 0.25 | -0.21 | 0.33 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.05 | -4.38% | 3.81% | 30.3% |
| 2 | -0.74 | -0.30 | -4.22% | 2.26% | 17.9% |
| 5 | -0.84 | -0.47 | -4.12% | 1.55% | 12.3% |
| 10 | -0.84 | -0.52 | -3.57% | 1.10% | 8.7% |
| 20 | -0.67 | -0.41 | -2.55% | 0.77% | 6.1% |
| 40 | -0.47 | -0.23 | -1.66% | 0.58% | 4.6% |
| 60 | -0.39 | -0.17 | -1.35% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.45 | -0.38 | -0.37 | -0.33 | -0.36 | -0.31 | -0.51 | -0.55 | -0.64 | -0.53 | -0.57 | -0.58 | -0.63 | -0.62 | -0.59 | -0.70 | -0.69 | -0.62 | -0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.77 | 1.50 | 0.92 | 1.50 | 0.92 | 0.80 | 0.58 |
| 2013 | -0.47 | -0.60 | -1.47 | -0.60 | -1.47 | 0.19 | -0.12 |
| 2014 | -1.46 | -0.12 | -0.81 | -0.12 | -0.81 | -1.13 | -1.41 |
| 2015 | -0.43 | 0.07 | -0.62 | 0.07 | -0.62 | -1.19 | -1.40 |
| 2016 | 0.15 | 0.97 | 0.11 | 0.97 | 0.11 | 1.81 | 1.54 |
| 2017 | -0.67 | -0.77 | -1.52 | -0.77 | -1.52 | 0.39 | 0.12 |
| 2018 | 0.10 | -0.82 | -1.47 | -0.82 | -1.47 | -0.55 | -0.79 |
| 2019 | 0.62 | -1.43 | -2.07 | -1.43 | -2.07 | -0.98 | -1.24 |
| 2020 | 0.97 | 0.04 | -0.36 | 0.04 | -0.36 | -0.88 | -1.05 |
| 2021 | -1.85 | 0.25 | -0.33 | 0.25 | -0.33 | 0.37 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.05

- Top 1% of name-days: 1096% of the gross P&L (54% of the absolute contributions); top 10 names: 255%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.08% against -0.32%).
- Against the market: long side 0.06% a year (Sharpe 0.02), short side -0.41% (Sharpe -0.06; positive = its names lagged the market); long share -16%. Raw: long 7.72%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -195% | 0.62% | 0.17 | 0.29 |
| mid | -329% | 1.04% | 0.22 | 0.36 |
| high | 624% | -1.98% | -0.53 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.920% | 290.2% | 980 |
| ITMN@2004-01-02 |  | -0.491% | 155.0% | 684 |
| BHVN@2017-05-04 | BHVN | -0.426% | 134.5% | 922 |
| XON@2013-08-08 |  | 0.379% | -119.6% | 1331 |
| ELLI@2011-04-15 |  | 0.341% | -107.6% | 1683 |
| AXNX@2018-10-31 | AXNX | 0.318% | -100.2% | 525 |
| CPE@2004-01-02 | CPE | -0.295% | 93.2% | 1414 |
| ESPR@2013-06-26 | ESPR | -0.293% | 92.3% | 1750 |
| OCGN@2019-09-30 | OCGN | 0.290% | -91.6% | 213 |
| HRTX@2014-01-23 | HRTX | 0.290% | -91.4% | 1604 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.06450 | 62.5% | -4.0333% | 127.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.02208 | 170.8% | -3.7708% | 119.2% |  |
| 2019-04-12 | BHVN@2017-05-04 | BHVN | -0.15267 | 20.0% | -3.0472% | 96.3% |  |
| 2012-10-26 | IMGN@2004-01-02 | IMGN | -0.13078 | -16.8% | 2.1924% | -69.3% |  |
| 2012-12-10 | MCP@2010-07-29 | MCP | -0.09693 | 19.7% | -1.9083% | 60.3% |  |
| 2020-11-09 | HAQ.U@2005-07-29 | ALT | -0.05128 | -37.1% | 1.9007% | -60.1% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.03595 | 51.9% | -1.8646% | 58.9% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.03438 | -53.5% | 1.8404% | -58.2% |  |
| 2016-07-29 | MDCA@2004-01-02 | MDCA | -0.05992 | -29.9% | 1.7888% | -56.5% |  |
| 2018-11-02 | CARB@2011-08-11 | CARB | -0.07431 | -24.0% | 1.7871% | -56.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.35 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **69,484**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
