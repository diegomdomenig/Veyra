# r2_ps45_rule201_trigger_daily__1530_exp

After-expiry leg alone: -1 if day t-1 triggered (full session) and day t has not re-triggered by 15:30, so the position earns the first unrestricted day: catalogue variant.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.18** |
| Sharpe, gross, unsmoothed | 2.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.27 / 2.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.28 / 2.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 54% / 10% |
| rank IC (1 session ahead), mean | -0.0069 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -2.45 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0045 / 0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.98 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | -1.01 |
| Sharpe, net of the cost model ($100M) | -5.39 |
| annual return, net of 5 bps | 1.93% |
| daily turnover | 36.8% |
| cost-model cost a year | 34.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.14% / 6.97% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.18 | 2.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.18 | 2.00 |
| residual Sharpe after momentum and reversal | 2.27 | 2.15 |
| Sharpe, gross, returns clipped at ±30% | 2.28 | 2.13 |
| rank IC x 100 | -0.69 | -0.06 |
| IC t-stat | -2.45 | -0.27 |
| P&L t-stat, gross, unsmoothed | 6.98 | 6.28 |
| Sharpe, gross, best-net half-life | 1.35 | 2.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.60 |
| best-net half-life | 2 | 0 |
| style R² | 0.15 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.18 | **2.27** | 0.01 | -0.22 | 0.01 |
| unsmoothed (h0) | 2.18 | 2.27 | 0.01 | -0.22 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.14 | -0.21 | 0.03 | 0.09 | -0.20 | -0.03 | 0.20 | 0.02 | -0.04 | -0.07 | -0.05 | 0.09 | -0.04 | 0.00 | 0.15 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 2.18 | 2.09% | 15.44% | 122.5% |
| 2 | 0.38 | 1.35 | 1.93% | 4.64% | 36.8% |
| 5 | 0.13 | 0.76 | 0.57% | 2.44% | 19.3% |
| 10 | -0.08 | 0.38 | -0.31% | 1.59% | 12.6% |
| 20 | -0.20 | 0.16 | -0.78% | 1.16% | 9.2% |
| 40 | -0.19 | 0.11 | -0.76% | 0.95% | 7.6% |
| 60 | -0.15 | 0.12 | -0.64% | 0.89% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.69 | -0.70 | -0.69 | -0.64 | -0.71 | -0.76 | -0.54 | -0.58 | -0.78 | -0.55 | -0.93 | -0.78 | -0.53 | -0.75 | -0.75 | -0.78 | -0.66 | -0.56 | -0.67 | -0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.10 | 2.60 | 0.33 | 2.60 | 0.33 | 0.70 | -0.20 |
| 2013 | -0.60 | 1.58 | -0.36 | 1.58 | -0.36 | 3.07 | 2.15 |
| 2014 | -0.75 | 2.86 | 0.94 | 2.86 | 0.94 | 2.47 | 1.56 |
| 2015 | -1.44 | 4.05 | 2.28 | 4.05 | 2.28 | 2.94 | 1.98 |
| 2016 | 1.42 | -0.63 | -2.25 | -0.63 | -2.25 | 0.31 | -0.83 |
| 2017 | -0.79 | 3.32 | 1.17 | 3.32 | 1.17 | 1.56 | 0.40 |
| 2018 | -0.33 | 3.99 | 1.54 | 3.99 | 1.54 | 0.25 | -0.98 |
| 2019 | -0.43 | 3.24 | 1.27 | 3.24 | 1.27 | 2.21 | 1.00 |
| 2020 | -0.34 | 1.23 | -0.65 | 1.23 | -0.65 | 1.33 | 0.39 |
| 2021 | -2.65 | 1.05 | -0.71 | 1.05 | -0.71 | -0.50 | -1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.18

- Top 1% of name-days: 86% of the gross P&L (54% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 2.28 (return a year 17.38% against 17.73%).
- Against the market: long side -0.05% a year (Sharpe -0.02), short side 17.80% (Sharpe 1.98; positive = its names lagged the market); long share -0%. Raw: long 4.92%, short 12.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 9.90% | 1.99 | 0.29 |
| mid | 33% | 5.82% | 1.17 | 0.29 |
| high | 11% | 2.01% | 0.42 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -1.031% | -5.8% | 1923 |
| OSTK@2004-01-02 | OSTK | 0.558% | 3.1% | 1780 |
| ZFGN@2014-06-19 | ZFGN | 0.524% | 3.0% | 227 |
| SRNE@2013-10-25 | SRNE | 0.396% | 2.2% | 767 |
| AXK@2004-01-02 | AXDX | 0.369% | 2.1% | 1132 |
| I@2013-04-18 | I | 0.361% | 2.0% | 371 |
| OSG@2004-01-02 | OSG | 0.332% | 1.9% | 167 |
| VHC@2007-12-26 | VHC | 0.319% | 1.8% | 634 |
| VRX@2004-01-02 | BHC | -0.301% | -1.7% | 2075 |
| INSY@2013-05-02 | INSY | 0.301% | 1.7% | 974 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.09546 | 73.9% | -7.0499% | -4.0% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.05721 | -60.6% | 3.4655% | 2.0% |  |
| 2016-05-25 | AVII@2004-01-02 | SRPT | -0.11301 | 26.6% | -3.0092% | -1.7% |  |
| 2019-11-18 | I@2013-04-18 | I | -0.07434 | -40.1% | 2.9826% | 1.7% |  |
| 2020-03-10 | CY@2004-01-02 | CY | -0.05331 | 48.9% | -2.6061% | -1.5% |  |
| 2019-06-11 | CBAY@2014-06-20 | CBAY | -0.05729 | -45.4% | 2.6035% | 1.5% |  |
| 2021-01-28 | AXK@2004-01-02 | AXDX | -0.08109 | -31.1% | 2.5226% | 1.4% |  |
| 2020-03-17 | XNCR@2013-12-03 | XNCR | -0.06206 | 37.7% | -2.3427% | -1.3% |  |
| 2016-07-08 | CCw@2015-06-19 | CC | -0.12898 | 17.1% | -2.2020% | -1.2% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.06668 | -32.3% | 2.1568% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.54 | -0.54 | -0.61 |

## Trials

Trials in this window, every evaluation counted: **46,216**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
