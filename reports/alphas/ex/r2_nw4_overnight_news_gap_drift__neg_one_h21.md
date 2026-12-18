# r2_nw4_overnight_news_gap_drift__neg_one_h21

As __neg_h21 with -1 on every event (the gap's size ignored).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.71 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -78% / 18% / -27% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -1.49 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0104 / -3.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.89% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.62 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.62 |
| residual Sharpe after momentum and reversal | 0.71 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.50 |
| rank IC x 100 | -0.24 | -0.32 |
| IC t-stat | -1.49 | -2.33 |
| P&L t-stat, gross, unsmoothed | 2.18 | 2.06 |
| Sharpe, gross, best-net half-life | 0.69 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.69 | **0.71** | 0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.67 | 0.74 | -0.02 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.07 | -0.09 | 0.08 | -0.09 | -0.14 | 0.04 | 0.03 | -0.02 | 0.02 | -0.00 | 0.03 | 0.13 | 0.08 | -0.07 | 0.07 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.67 | -0.30% | 1.64% | 13.0% |
| 2 | 0.01 | 0.63 | 0.03% | 1.15% | 9.1% |
| 5 | -0.01 | 0.56 | -0.02% | 0.95% | 7.6% |
| 10 | -0.05 | 0.48 | -0.09% | 0.77% | 6.1% |
| 20 | 0.08 | 0.56 | 0.13% | 0.58% | 4.6% |
| 40 | 0.23 | 0.67 | 0.37% | 0.45% | 3.6% |
| 60 | 0.28 | 0.69 | 0.43% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.27 | -0.28 | -0.36 | -0.32 | -0.25 | -0.15 | -0.06 | -0.03 | -0.07 | -0.05 | 0.02 | 0.05 | 0.09 | 0.13 | 0.16 | 0.19 | 0.18 | 0.14 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | -0.74 | -1.27 | 0.16 | -0.88 | -0.74 | -1.27 |
| 2013 | -0.47 | -0.32 | -0.89 | 1.78 | 0.87 | -0.32 | -0.89 |
| 2014 | -0.36 | 0.19 | -0.36 | -1.17 | -2.22 | 0.19 | -0.36 |
| 2015 | 0.59 | 1.05 | 0.56 | 0.82 | -0.08 | 1.05 | 0.56 |
| 2016 | -1.03 | 1.31 | 0.87 | -0.56 | -1.31 | 1.31 | 0.87 |
| 2017 | -0.10 | 1.56 | 1.12 | 0.81 | -0.08 | 1.56 | 1.12 |
| 2018 | 0.14 | 2.53 | 2.13 | 2.22 | 1.47 | 2.53 | 2.13 |
| 2019 | -0.13 | 0.38 | -0.04 | -0.91 | -1.75 | 0.38 | -0.04 |
| 2020 | 0.09 | 0.02 | -0.32 | 2.20 | 1.60 | 0.02 | -0.32 |
| 2021 | -1.18 | 0.70 | 0.40 | 0.45 | -0.22 | 0.70 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.69

- Top 1% of name-days: -78% of the gross P&L (18% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 0.90% against 1.08%).
- Against the market: long side 0.21% a year (Sharpe 0.20), short side 0.89% (Sharpe 0.50; positive = its names lagged the market); long share 19%. Raw: long 8.07%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.37% | 0.42 | 0.27 |
| mid | 67% | 0.73% | 0.75 | 0.33 |
| high | -1% | -0.01% | -0.01 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FCEL@2004-01-02 | FCEL | -0.104% | -9.6% | 273 |
| PTCT@2013-06-20 | PTCT | -0.096% | -8.9% | 1826 |
| APPY@2007-08-28 | RIOT | 0.089% | 8.2% | 439 |
| GME@2004-01-02 | GME | 0.085% | 7.9% | 2285 |
| TSLA@2010-06-29 | TSLA | -0.069% | -6.4% | 2517 |
| CGEN@2004-01-02 | CGEN | -0.068% | -6.3% | 421 |
| MARA@2014-07-28 | MARA | -0.065% | -6.0% | 251 |
| PBYI@2012-10-19 | PBYI | -0.063% | -5.9% | 1951 |
| ICPT@2012-10-11 | ICPT | 0.061% | 5.6% | 2014 |
| LLY@2004-01-02 | LLY | -0.059% | -5.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00956 | 47.2% | -0.4510% | -4.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00135 | 295.4% | -0.3978% | -3.7% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00807 | 42.4% | -0.3423% | -3.2% |  |
| 2020-12-23 | FCEL@2004-01-02 | FCEL | -0.01071 | 24.9% | -0.2667% | -2.5% |  |
| 2020-03-16 | TWST@2018-10-31 | TWST | -0.01165 | -22.9% | 0.2662% | 2.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00093 | 281.1% | 0.2624% | 2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00135 | 193.5% | -0.2616% | -2.4% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.00758 | 34.5% | -0.2612% | -2.4% |  |
| 2021-01-26 | VTIQ@2018-06-11 | NKLA | -0.01103 | 23.6% | -0.2605% | -2.4% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00358 | -68.0% | 0.2437% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: -105% of the gross P&L (33% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.24% against 1.59%).
- Against the market: long side -0.74% a year (Sharpe -0.49), short side 2.34% (Sharpe 0.82; positive = its names lagged the market); long share -46%. Raw: long 7.12%, short -5.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.80% | 0.56 | 0.27 |
| mid | 53% | 0.84% | 0.54 | 0.32 |
| high | -3% | -0.05% | -0.03 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPET@2004-01-02 | TELL | 0.106% | 6.7% | 522 |
| MCRB@2015-06-26 | MCRB | 0.105% | 6.6% | 710 |
| ARIA@2004-01-02 |  | 0.098% | 6.1% | 1257 |
| PENN@2004-01-02 | PENN | -0.092% | -5.8% | 2517 |
| DRNA@2014-01-30 |  | 0.091% | 5.7% | 756 |
| RARE@2014-01-31 | RARE | 0.087% | 5.5% | 1742 |
| DCPH@2017-09-28 | DCPH | 0.085% | 5.3% | 756 |
| BTAI@2018-03-08 | BTAI | 0.080% | 5.0% | 442 |
| AVII@2004-01-02 | SRPT | -0.079% | -4.9% | 2328 |
| TSLA@2010-06-29 | TSLA | -0.077% | -4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00761 | -85.4% | 0.6495% | 4.1% | yes |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00835 | 73.9% | -0.6168% | -3.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00611 | 88.3% | -0.5398% | -3.4% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00694 | -75.5% | 0.5236% | 3.3% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00793 | -61.8% | 0.4902% | 3.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00557 | 74.6% | -0.4157% | -2.6% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | -0.00803 | -51.0% | 0.4098% | 2.6% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00612 | -66.0% | 0.4036% | 2.5% |  |
| 2021-08-06 | DRNA@2014-01-30 | DRNA | -0.01423 | -28.1% | 0.4005% | 2.5% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00728 | -54.2% | 0.3941% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.43 | -0.24 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **44,214**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
