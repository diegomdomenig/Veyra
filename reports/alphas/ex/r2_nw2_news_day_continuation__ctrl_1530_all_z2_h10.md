# r2_nw2_news_day_continuation__ctrl_1530_all_z2_h10

Control for __1530_z2_h10: every name with |z1530[t]| >= 2.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.34 / 1.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 14% / 8% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.73 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.10 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.29% / -0.18% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.56 |
| residual Sharpe after momentum and reversal | 1.34 | 1.35 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.53 |
| rank IC x 100 | -0.07 | -0.06 |
| IC t-stat | -0.73 | -0.59 |
| P&L t-stat, gross, unsmoothed | 1.41 | 1.81 |
| Sharpe, gross, best-net half-life | -0.20 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **1.34** | -0.04 | -0.66 | 0.44 |
| unsmoothed (h0) | 0.47 | 1.34 | -0.04 | -0.66 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.33 | -0.31 | 0.04 | 0.10 | -0.07 | -0.19 | 0.52 | 0.38 | 0.11 | 0.29 | -0.25 | -0.31 | -0.27 | -0.24 | 0.07 | 0.58 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | 0.47 | -4.09% | 5.60% | 44.5% |
| 2 | -1.09 | -0.05 | -3.60% | 3.18% | 25.2% |
| 5 | -1.12 | -0.32 | -3.32% | 2.12% | 16.9% |
| 10 | -1.11 | -0.46 | -2.95% | 1.48% | 11.7% |
| 20 | -0.99 | -0.47 | -2.42% | 1.03% | 8.2% |
| 40 | -0.73 | -0.32 | -1.77% | 0.76% | 6.0% |
| 60 | -0.57 | -0.20 | -1.40% | 0.66% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.09 | -0.10 | -0.12 | -0.10 | -0.12 | -0.13 | -0.12 | -0.13 | -0.08 | -0.11 | -0.15 | -0.15 | -0.09 | -0.10 | -0.10 | -0.12 | -0.13 | -0.12 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 1.40 | -1.11 | 1.40 | -1.11 | -0.75 | -1.20 |
| 2013 | 0.02 | 3.35 | 0.16 | 3.35 | 0.16 | 0.97 | 0.43 |
| 2014 | 0.14 | 2.31 | 0.28 | 2.31 | 0.28 | 1.30 | 0.88 |
| 2015 | 0.49 | 1.51 | -0.47 | 1.51 | -0.47 | 0.28 | -0.09 |
| 2016 | -0.08 | 0.78 | -1.04 | 0.78 | -1.04 | -1.22 | -1.69 |
| 2017 | -0.27 | 1.41 | -1.11 | 1.41 | -1.11 | 0.95 | 0.49 |
| 2018 | -0.72 | -2.29 | -4.70 | -2.29 | -4.70 | 0.28 | -0.17 |
| 2019 | 0.02 | 0.90 | -1.21 | 0.90 | -1.21 | -0.69 | -1.10 |
| 2020 | -0.28 | -0.76 | -1.57 | -0.76 | -1.57 | -1.22 | -1.44 |
| 2021 | -0.15 | 0.15 | -1.08 | 0.15 | -1.08 | -0.52 | -0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: 96% of the gross P&L (14% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.62% against 1.76%).
- Against the market: long side -0.43% a year (Sharpe -0.18), short side 2.18% (Sharpe 0.89; positive = its names lagged the market); long share -24%. Raw: long 7.45%, short -5.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.09% | -0.05 | 0.33 |
| mid | 33% | 0.57% | 0.31 | 0.34 |
| high | 72% | 1.27% | 0.76 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.103% | -5.9% | 746 |
| OSTK@2004-01-02 | OSTK | 0.091% | 5.2% | 717 |
| RETA@2016-05-26 | RETA | 0.086% | 4.9% | 255 |
| WVE@2015-11-11 | WVE | 0.082% | 4.7% | 222 |
| VECO@2004-01-02 | VECO | -0.075% | -4.2% | 945 |
| RAD@2004-01-02 | RAD | 0.067% | 3.8% | 603 |
| DVAX@2004-02-19 | DVAX | -0.066% | -3.7% | 370 |
| BLUE@2013-06-19 | BLUE | 0.065% | 3.7% | 648 |
| CONN@2004-01-02 | CONN | 0.065% | 3.7% | 673 |
| PETS@2004-01-23 | PETS | -0.064% | -3.6% | 810 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00560 | 85.8% | 0.4806% | 2.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00552 | 85.3% | 0.4712% | 2.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00472 | 95.2% | 0.4491% | 2.6% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00661 | 65.4% | 0.4324% | 2.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00484 | -87.3% | 0.4224% | 2.4% | yes |
| 2020-06-18 | ENPH@2012-03-30 | ENPH | -0.02279 | 17.1% | -0.3900% | -2.2% |  |
| 2020-06-22 | SONO@2018-08-02 | SONO | -0.02155 | 17.8% | -0.3836% | -2.2% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.00979 | -38.4% | -0.3759% | -2.1% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00607 | 61.6% | 0.3737% | 2.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00492 | 74.1% | -0.3649% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.04 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **24,572**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
