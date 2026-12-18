# r2_ps42_extreme_day_info_split__1530_vol

__1530 with info = clip(av/2, 0, 1) only (volume).

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 17% / 20% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.82 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.14% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.61 | 0.56 |
| residual Sharpe after momentum and reversal | 0.48 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.55 |
| rank IC x 100 | 0.04 | 0.03 |
| IC t-stat | 0.66 | 0.49 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.74 |
| Sharpe, gross, best-net half-life | 0.38 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.48** | 0.14 | 0.23 | 0.03 |
| unsmoothed (h0) | 0.61 | 0.48 | 0.14 | 0.23 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.07 | 0.10 | -0.08 | 0.02 | 0.13 | 0.35 | -0.38 | 0.16 | 0.07 | -0.11 | -0.04 | 0.03 | -0.04 | 0.14 | 0.31 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.61 | -5.43% | 9.24% | 73.4% |
| 2 | -0.56 | 0.51 | -2.48% | 4.48% | 35.5% |
| 5 | -0.52 | 0.32 | -1.73% | 2.52% | 20.0% |
| 10 | -0.41 | 0.24 | -1.11% | 1.51% | 12.0% |
| 20 | -0.23 | 0.27 | -0.54% | 0.93% | 7.4% |
| 40 | -0.06 | 0.34 | -0.13% | 0.62% | 5.0% |
| 60 | 0.03 | 0.38 | 0.06% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.07 | 0.05 | 0.06 | -0.00 | 0.01 | -0.02 | 0.03 | 0.05 | 0.04 | 0.05 | 0.07 | 0.05 | -0.03 | -0.03 | -0.05 | -0.04 | -0.05 | -0.04 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 0.59 | -1.21 | 0.59 | -1.21 | 0.79 | 0.25 |
| 2013 | 0.42 | 4.56 | 2.44 | 4.56 | 2.44 | 0.70 | 0.09 |
| 2014 | -0.13 | 0.86 | -1.15 | 0.86 | -1.15 | -0.75 | -1.27 |
| 2015 | 0.03 | -0.63 | -2.15 | -0.63 | -2.15 | 1.00 | 0.49 |
| 2016 | -0.29 | -0.71 | -2.21 | -0.71 | -2.21 | -0.70 | -1.24 |
| 2017 | 0.13 | 0.55 | -0.79 | 0.55 | -0.79 | 0.87 | 0.43 |
| 2018 | -0.08 | -1.81 | -3.65 | -1.81 | -3.65 | 0.92 | 0.45 |
| 2019 | 0.05 | 0.38 | -1.14 | 0.38 | -1.14 | -0.64 | -1.13 |
| 2020 | 0.22 | 1.84 | 1.00 | 1.84 | 1.00 | 0.57 | 0.39 |
| 2021 | 0.30 | 0.69 | -0.60 | 0.69 | -0.60 | 0.99 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: 66% of the gross P&L (17% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 4.07% against 4.06%).
- Against the market: long side -0.69% a year (Sharpe -0.13), short side 4.75% (Sharpe 0.99; positive = its names lagged the market); long share -17%. Raw: long 6.69%, short -2.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.96% | 0.48 | 0.33 |
| mid | 27% | 1.11% | 0.27 | 0.34 |
| high | 24% | 0.98% | 0.32 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.562% | 13.8% | 59 |
| GLNG@2004-01-02 | GLNG | 0.265% | 6.5% | 225 |
| ESPR@2013-06-26 | ESPR | -0.228% | -5.6% | 172 |
| WVE@2015-11-11 | WVE | 0.227% | 5.6% | 65 |
| HRTX@2014-01-23 | HRTX | -0.223% | -5.5% | 132 |
| GME@2004-01-02 | GME | -0.218% | -5.4% | 144 |
| AVII@2004-01-02 | SRPT | 0.214% | 5.3% | 199 |
| RTRX@2014-01-10 | TVTX | 0.191% | 4.7% | 124 |
| BLNK@2018-02-14 | BLNK | 0.187% | 4.6% | 20 |
| OMER@2009-10-08 | OMER | -0.180% | -4.4% | 151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.06511 | -38.4% | -2.4998% | -6.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.03139 | 73.9% | 2.3185% | 5.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.02124 | 99.8% | -2.1191% | -5.2% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.03572 | 57.0% | 2.0357% | 5.0% |  |
| 2015-12-01 | BLOX@2012-04-20 | BLOX | -0.07967 | 22.0% | -1.7534% | -4.3% |  |
| 2017-12-28 | WATT@2014-03-28 | WATT | 0.05219 | 33.2% | 1.7330% | 4.3% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.05231 | -28.7% | -1.5037% | -3.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.01759 | 85.3% | 1.5003% | 3.7% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | 0.07970 | 18.7% | 1.4866% | 3.7% |  |
| 2021-05-20 | LBIO@2015-02-26 | IOVA | -0.10021 | 14.8% | -1.4851% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.04 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **36,570**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
