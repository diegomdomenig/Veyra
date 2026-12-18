# r2_nw4_overnight_news_gap_drift__neg_oc_h21

As __neg_h21 on any non-LIST CORP article in the OVN slot (any number of tickers).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.46 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.38 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -195% / 18% / -59% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.69 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 0.58% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.49 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.44 | 0.45 |
| residual Sharpe after momentum and reversal | 0.46 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.43 |
| rank IC x 100 | -0.26 | -0.44 |
| IC t-stat | -1.69 | -3.36 |
| P&L t-stat, gross, unsmoothed | 1.44 | 1.53 |
| Sharpe, gross, best-net half-life | 0.48 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.48 | **0.46** | 0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.44 | 0.51 | -0.01 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.05 | -0.07 | 0.10 | -0.13 | -0.13 | 0.08 | 0.03 | -0.01 | 0.01 | -0.02 | 0.03 | 0.12 | 0.08 | -0.06 | 0.09 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.44 | -0.89% | 1.62% | 12.8% |
| 2 | -0.26 | 0.39 | -0.55% | 1.13% | 8.9% |
| 5 | -0.27 | 0.34 | -0.53% | 0.94% | 7.5% |
| 10 | -0.26 | 0.31 | -0.47% | 0.77% | 6.1% |
| 20 | -0.12 | 0.39 | -0.20% | 0.59% | 4.7% |
| 40 | 0.02 | 0.48 | 0.03% | 0.45% | 3.6% |
| 60 | 0.05 | 0.48 | 0.08% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.27 | -0.27 | -0.30 | -0.27 | -0.20 | -0.13 | -0.07 | -0.05 | -0.07 | -0.02 | -0.00 | 0.04 | 0.07 | 0.09 | 0.11 | 0.16 | 0.19 | 0.14 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.94 | -1.47 | -0.02 | -1.09 | -1.01 | -1.49 |
| 2013 | -0.70 | -0.08 | -0.71 | 1.46 | 0.51 | -0.49 | -1.09 |
| 2014 | -0.27 | -0.15 | -0.75 | -1.61 | -2.74 | -0.13 | -0.70 |
| 2015 | 0.51 | 0.72 | 0.17 | 0.65 | -0.32 | 0.66 | 0.15 |
| 2016 | -0.95 | 0.88 | 0.40 | -0.51 | -1.30 | 0.99 | 0.55 |
| 2017 | -0.15 | 1.41 | 0.93 | 0.12 | -0.77 | 1.60 | 1.16 |
| 2018 | 0.02 | 1.42 | 0.98 | 1.55 | 0.75 | 1.73 | 1.32 |
| 2019 | -0.13 | 0.26 | -0.22 | -0.65 | -1.52 | 0.30 | -0.15 |
| 2020 | 0.10 | -0.20 | -0.58 | 1.70 | 1.06 | -0.49 | -0.85 |
| 2021 | -1.03 | 1.12 | 0.78 | 0.70 | 0.00 | 1.16 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.48

- Top 1% of name-days: -195% of the gross P&L (18% of the absolute contributions); top 10 names: -59%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.55% against 0.73%).
- Against the market: long side 0.08% a year (Sharpe 0.08), short side 0.66% (Sharpe 0.38; positive = its names lagged the market); long share 11%. Raw: long 7.95%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.05% | 0.05 | 0.25 |
| mid | 104% | 0.77% | 0.79 | 0.32 |
| high | -10% | -0.08% | -0.08 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.095% | -12.9% | 1826 |
| FCEL@2004-01-02 | FCEL | -0.091% | -12.3% | 273 |
| PBYI@2012-10-19 | PBYI | -0.072% | -9.8% | 1951 |
| GME@2004-01-02 | GME | 0.069% | 9.4% | 2285 |
| CGEN@2004-01-02 | CGEN | -0.065% | -8.9% | 421 |
| TSLA@2010-06-29 | TSLA | -0.064% | -8.7% | 2517 |
| ZM@2019-04-18 | ZM | -0.060% | -8.2% | 442 |
| ICPT@2012-10-11 | ICPT | 0.057% | 7.8% | 2014 |
| FB@2012-05-18 | FB | -0.057% | -7.7% | 2162 |
| AAPL@2004-01-02 | AAPL | -0.053% | -7.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00168 | 295.4% | -0.4957% | -6.8% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00900 | 47.2% | -0.4244% | -5.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00097 | 281.1% | 0.2720% | 3.7% |  |
| 2020-03-16 | TWST@2018-10-31 | TWST | -0.01117 | -22.9% | 0.2554% | 3.5% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00388 | 65.2% | -0.2531% | -3.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00338 | 74.6% | -0.2520% | -3.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00391 | 60.8% | -0.2377% | -3.2% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.00365 | -64.0% | 0.2337% | 3.2% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00540 | 42.4% | -0.2292% | -3.1% |  |
| 2020-12-23 | FCEL@2004-01-02 | FCEL | -0.00921 | 24.9% | -0.2292% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -174% of the gross P&L (31% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.66% against 0.97%).
- Against the market: long side -0.81% a year (Sharpe -0.57), short side 1.76% (Sharpe 0.66; positive = its names lagged the market); long share -86%. Raw: long 7.06%, short -6.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.37% | 0.28 | 0.25 |
| mid | 99% | 0.96% | 0.68 | 0.31 |
| high | -36% | -0.35% | -0.25 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.093% | 9.6% | 1257 |
| MCRB@2015-06-26 | MCRB | 0.093% | 9.5% | 710 |
| AVII@2004-01-02 | SRPT | -0.082% | -8.5% | 2328 |
| DCPH@2017-09-28 | DCPH | 0.079% | 8.1% | 756 |
| SOLR@2008-07-24 |  | 0.078% | 8.0% | 506 |
| RARE@2014-01-31 | RARE | 0.072% | 7.4% | 1742 |
| BWS@2004-01-02 | CAL | 0.071% | 7.3% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.070% | 7.2% | 2181 |
| RLYP@2013-11-15 |  | -0.067% | -6.8% | 421 |
| MPET@2004-01-02 | TELL | 0.066% | 6.8% | 522 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00653 | 88.3% | -0.5768% | -5.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00763 | 73.9% | -0.5632% | -5.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00600 | 74.6% | -0.4479% | -4.6% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00722 | -61.8% | 0.4467% | 4.6% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00583 | -75.5% | 0.4399% | 4.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00491 | -85.4% | 0.4189% | 4.3% | yes |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.00814 | 45.9% | -0.3739% | -3.8% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00826 | -44.4% | 0.3672% | 3.8% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00560 | 65.2% | -0.3649% | -3.8% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00670 | -54.2% | 0.3627% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.49 | -0.29 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **44,004**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
