# r2_ps45_rule201_trigger_daily__1530_exp_rd13

__1530_exp with the day t-1 depth cut to (-13%, -10%]: just past the threshold.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.75** |
| Sharpe, gross, unsmoothed | 1.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.82 / 1.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.90 / 1.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 55% / -3% |
| rank IC (1 session ahead), mean | -0.0057 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -1.60 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0026 / -0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.61 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -4.72 |
| annual return, net of 5 bps | 1.43% |
| daily turnover | 31.9% |
| cost-model cost a year | 31.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.22% / 5.92% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.55.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.75 | 1.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.75 | 1.65 |
| residual Sharpe after momentum and reversal | 1.82 | 1.75 |
| Sharpe, gross, returns clipped at ±30% | 1.90 | 1.82 |
| rank IC x 100 | -0.57 | -0.13 |
| IC t-stat | -1.60 | -0.52 |
| P&L t-stat, gross, unsmoothed | 5.61 | 5.23 |
| Sharpe, gross, best-net half-life | 1.07 | 1.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.54 |
| best-net half-life | 2 | 0 |
| style R² | 0.11 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.75 | **1.82** | -0.05 | -0.14 | 0.01 |
| unsmoothed (h0) | 1.75 | 1.82 | -0.05 | -0.14 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.16 | -0.23 | 0.03 | 0.06 | -0.18 | -0.06 | 0.15 | 0.01 | 0.03 | -0.04 | -0.04 | 0.09 | -0.02 | -0.03 | 0.11 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 1.75 | 1.25% | 12.34% | 97.9% |
| 2 | 0.27 | 1.07 | 1.43% | 4.02% | 31.9% |
| 5 | 0.25 | 0.76 | 1.09% | 1.97% | 15.6% |
| 10 | 0.06 | 0.45 | 0.24% | 1.27% | 10.1% |
| 20 | -0.06 | 0.25 | -0.23% | 0.93% | 7.4% |
| 40 | -0.05 | 0.21 | -0.21% | 0.79% | 6.2% |
| 60 | -0.05 | 0.21 | -0.18% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.57 | -0.21 | -0.33 | -0.54 | -0.60 | -0.70 | -0.42 | -0.72 | -0.21 | -0.35 | -0.48 | -0.40 | -0.37 | -0.78 | -1.18 | -0.57 | -0.41 | -0.34 | -0.31 | -0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.03 | 1.49 | -0.22 | 1.49 | -0.22 | 0.50 | -0.48 |
| 2013 | -0.53 | -0.10 | -1.38 | -0.10 | -1.38 | 0.45 | -0.22 |
| 2014 | -0.65 | 1.05 | -0.46 | 1.05 | -0.46 | 1.33 | 0.57 |
| 2015 | -1.60 | 2.64 | 1.07 | 2.64 | 1.07 | 2.41 | 1.65 |
| 2016 | 1.05 | -0.47 | -1.90 | -0.47 | -1.90 | -0.30 | -1.24 |
| 2017 | -0.58 | 2.59 | 0.82 | 2.59 | 0.82 | 0.88 | 0.07 |
| 2018 | 0.32 | 4.12 | 2.18 | 4.12 | 2.18 | 1.17 | 0.34 |
| 2019 | 0.36 | 4.34 | 2.69 | 4.34 | 2.69 | 3.09 | 2.21 |
| 2020 | -0.62 | 1.74 | 0.06 | 1.74 | 0.06 | 1.09 | 0.16 |
| 2021 | -2.62 | 0.52 | -1.04 | 0.52 | -1.04 | 0.09 | -0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.75

- Top 1% of name-days: 96% of the gross P&L (55% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.90 (return a year 13.88% against 13.73%).
- Against the market: long side -0.14% a year (Sharpe -0.04), short side 13.88% (Sharpe 1.56; positive = its names lagged the market); long share -1%. Raw: long 3.47%, short 10.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 8.61% | 1.70 | 0.20 |
| mid | 28% | 3.90% | 0.85 | 0.21 |
| high | 9% | 1.22% | 0.28 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.657% | -4.8% | 1402 |
| XNCR@2013-12-03 | XNCR | -0.503% | -3.7% | 809 |
| ANV@2007-05-10 | ANV | -0.430% | -3.1% | 199 |
| CBAY@2014-06-20 | CBAY | 0.391% | 2.8% | 271 |
| OSTK@2004-01-02 | OSTK | 0.387% | 2.8% | 1288 |
| AXK@2004-01-02 | AXDX | 0.371% | 2.7% | 859 |
| ECOM@2013-05-23 | ECOM | -0.335% | -2.4% | 379 |
| SRNE@2013-10-25 | SRNE | 0.298% | 2.2% | 587 |
| HZNP@2011-07-28 | HZNP | 0.296% | 2.2% | 1278 |
| NLNK@2011-11-11 | NLNK | -0.286% | -2.1% | 611 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.09546 | 73.9% | -7.0499% | -5.1% |  |
| 2020-03-17 | XNCR@2013-12-03 | XNCR | -0.13367 | 37.7% | -5.0459% | -3.7% |  |
| 2019-06-11 | CBAY@2014-06-20 | CBAY | -0.08031 | -45.4% | 3.6498% | 2.7% |  |
| 2013-04-09 | ANV@2007-05-10 | ANV | -0.12081 | 30.2% | -3.6480% | -2.7% |  |
| 2014-11-07 | ECOM@2013-05-23 | ECOM | -0.06522 | 46.3% | -3.0207% | -2.2% |  |
| 2020-05-27 | TGI@2004-01-02 | TGI | -0.08412 | 30.7% | -2.5800% | -1.9% |  |
| 2014-10-16 | NLNK@2011-11-11 | NLNK | -0.09995 | 25.3% | -2.5262% | -1.8% |  |
| 2021-01-28 | AXK@2004-01-02 | AXDX | -0.08109 | -31.1% | 2.5226% | 1.8% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.04177 | -57.4% | 2.3977% | 1.7% |  |
| 2015-09-28 | HZNP@2011-07-28 | HZNP | -0.10917 | -21.0% | 2.2884% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.52 | -0.49 |

## Trials

Trials in this window, every evaluation counted: **47,000**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
