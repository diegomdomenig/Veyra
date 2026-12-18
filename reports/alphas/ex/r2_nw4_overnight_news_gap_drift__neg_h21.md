# r2_nw4_overnight_news_gap_drift__neg_h21

As __neg_h10 held 21 sessions.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -160% / 34% / 42% |
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -0.61 |
| IC t-stat (Newey-West, 10 lags) | -1.99 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0023 / -0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.69% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.52 |
| residual Sharpe after momentum and reversal | 0.62 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.42 |
| rank IC x 100 | -0.33 | -0.35 |
| IC t-stat | -1.99 | -2.49 |
| P&L t-stat, gross, unsmoothed | 1.81 | 1.72 |
| Sharpe, gross, best-net half-life | 0.53 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.62** | -0.03 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.55 | 0.62 | -0.03 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.06 | -0.08 | 0.06 | -0.07 | -0.15 | 0.04 | 0.03 | -0.04 | -0.00 | 0.01 | 0.05 | 0.14 | 0.09 | -0.09 | 0.07 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.55 | -0.53% | 1.67% | 13.3% |
| 2 | -0.08 | 0.52 | -0.18% | 1.16% | 9.2% |
| 5 | -0.11 | 0.44 | -0.24% | 0.96% | 7.6% |
| 10 | -0.16 | 0.35 | -0.32% | 0.78% | 6.2% |
| 20 | -0.06 | 0.41 | -0.11% | 0.59% | 4.7% |
| 40 | 0.08 | 0.51 | 0.14% | 0.45% | 3.6% |
| 60 | 0.13 | 0.53 | 0.20% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | -0.36 | -0.37 | -0.44 | -0.41 | -0.34 | -0.24 | -0.15 | -0.12 | -0.15 | -0.12 | -0.05 | -0.03 | 0.01 | 0.04 | 0.07 | 0.11 | 0.12 | 0.06 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | -0.04 | -1.05 | -0.04 | -1.05 | -0.91 | -1.43 |
| 2013 | -0.53 | 1.96 | 1.08 | 1.96 | 1.08 | -0.15 | -0.71 |
| 2014 | -0.52 | -1.46 | -2.48 | -1.46 | -2.48 | -0.22 | -0.72 |
| 2015 | 0.52 | 0.57 | -0.34 | 0.57 | -0.34 | 0.76 | 0.28 |
| 2016 | -1.00 | -0.63 | -1.34 | -0.63 | -1.34 | 1.06 | 0.63 |
| 2017 | -0.24 | 0.73 | -0.12 | 0.73 | -0.12 | 1.52 | 1.09 |
| 2018 | 0.20 | 1.92 | 1.18 | 1.92 | 1.18 | 2.14 | 1.73 |
| 2019 | -0.15 | -0.69 | -1.47 | -0.69 | -1.47 | 0.41 | -0.00 |
| 2020 | -0.08 | 2.03 | 1.46 | 2.03 | 1.46 | -0.20 | -0.53 |
| 2021 | -1.40 | 0.32 | -0.33 | 0.32 | -0.33 | 0.66 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: -160% of the gross P&L (34% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.07% against 1.39%).
- Against the market: long side -0.76% a year (Sharpe -0.48), short side 2.17% (Sharpe 0.72; positive = its names lagged the market); long share -54%. Raw: long 7.10%, short -5.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.80% | 0.53 | 0.27 |
| mid | 54% | 0.75% | 0.46 | 0.32 |
| high | -11% | -0.15% | -0.10 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MCRB@2015-06-26 | MCRB | 0.116% | 8.3% | 710 |
| ARIA@2004-01-02 |  | 0.104% | 7.5% | 1257 |
| DRNA@2014-01-30 |  | 0.098% | 7.1% | 756 |
| DCPH@2017-09-28 | DCPH | 0.097% | 7.0% | 756 |
| BWS@2004-01-02 | CAL | 0.088% | 6.3% | 2517 |
| AVII@2004-01-02 | SRPT | -0.087% | -6.2% | 2328 |
| MPET@2004-01-02 | TELL | 0.086% | 6.1% | 522 |
| OSTK@2004-01-02 | OSTK | 0.081% | 5.8% | 2181 |
| RLYP@2013-11-15 |  | -0.079% | -5.7% | 421 |
| BTAI@2018-03-08 | BTAI | 0.079% | 5.7% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00935 | 73.9% | -0.6903% | -5.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00770 | 88.3% | -0.6800% | -4.9% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00799 | -75.5% | 0.6032% | 4.3% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00923 | -61.8% | 0.5706% | 4.1% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00617 | -85.4% | 0.5267% | 3.8% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00654 | 74.6% | -0.4881% | -3.5% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00812 | -54.2% | 0.4396% | 3.2% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.00935 | 45.9% | -0.4291% | -3.1% |  |
| 2021-08-06 | DRNA@2014-01-30 | DRNA | -0.01516 | -28.1% | 0.4267% | 3.1% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00947 | -44.4% | 0.4207% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.31 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **43,430**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
