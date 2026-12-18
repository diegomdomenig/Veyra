# r2_ps45_rule201_trigger_daily__1530_exp_x30

__1530_exp without falls deeper than 30% (they rebound).

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.00** |
| Sharpe, gross, unsmoothed | 2.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.10 / 2.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.11 / 2.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 54% / 10% |
| rank IC (1 session ahead), mean | -0.0065 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.27 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.40 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | -0.94 |
| Sharpe, net of the cost model ($100M) | -5.43 |
| annual return, net of 5 bps | 1.52% |
| daily turnover | 36.7% |
| cost-model cost a year | 34.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / 6.45% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.00 | 1.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.00 | 1.83 |
| residual Sharpe after momentum and reversal | 2.10 | 1.98 |
| Sharpe, gross, returns clipped at ±30% | 2.11 | 1.97 |
| rank IC x 100 | -0.65 | -0.02 |
| IC t-stat | -2.27 | -0.09 |
| P&L t-stat, gross, unsmoothed | 6.40 | 5.73 |
| Sharpe, gross, best-net half-life | 1.26 | 1.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.44 |
| best-net half-life | 2 | 0 |
| style R² | 0.14 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.00 | **2.10** | -0.00 | -0.24 | 0.01 |
| unsmoothed (h0) | 2.00 | 2.10 | -0.00 | -0.24 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.15 | -0.21 | 0.04 | 0.08 | -0.20 | -0.04 | 0.20 | 0.02 | -0.03 | -0.07 | -0.05 | 0.09 | -0.04 | 0.00 | 0.14 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 2.00 | 0.60% | 15.38% | 122.1% |
| 2 | 0.30 | 1.26 | 1.52% | 4.62% | 36.7% |
| 5 | 0.12 | 0.74 | 0.51% | 2.41% | 19.2% |
| 10 | -0.06 | 0.39 | -0.25% | 1.58% | 12.5% |
| 20 | -0.15 | 0.19 | -0.62% | 1.14% | 9.1% |
| 40 | -0.12 | 0.17 | -0.48% | 0.94% | 7.5% |
| 60 | -0.08 | 0.19 | -0.32% | 0.89% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.65 | -0.64 | -0.68 | -0.65 | -0.71 | -0.74 | -0.64 | -0.62 | -0.76 | -0.50 | -0.95 | -0.75 | -0.46 | -0.77 | -0.77 | -0.69 | -0.72 | -0.57 | -0.65 | -0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.31 | 2.62 | 0.33 | 2.62 | 0.33 | 0.43 | -0.44 |
| 2013 | -0.72 | 1.33 | -0.69 | 1.33 | -0.69 | 2.80 | 1.84 |
| 2014 | -0.67 | 2.44 | 0.49 | 2.44 | 0.49 | 2.29 | 1.40 |
| 2015 | -1.58 | 3.74 | 1.90 | 3.74 | 1.90 | 2.87 | 1.91 |
| 2016 | 1.39 | -0.81 | -2.40 | -0.81 | -2.40 | 0.23 | -0.88 |
| 2017 | -0.73 | 3.19 | 1.04 | 3.19 | 1.04 | 1.60 | 0.44 |
| 2018 | -0.17 | 4.10 | 1.64 | 4.10 | 1.64 | 0.67 | -0.56 |
| 2019 | -0.02 | 3.09 | 1.14 | 3.09 | 1.14 | 1.97 | 0.72 |
| 2020 | -0.25 | 1.28 | -0.53 | 1.28 | -0.53 | 1.43 | 0.47 |
| 2021 | -2.59 | 0.69 | -1.06 | 0.69 | -1.06 | -0.64 | -1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.00

- Top 1% of name-days: 84% of the gross P&L (54% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 2.11 (return a year 16.02% against 16.19%).
- Against the market: long side -0.04% a year (Sharpe -0.01), short side 16.23% (Sharpe 1.80; positive = its names lagged the market); long share -0%. Raw: long 4.86%, short 11.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 9.30% | 1.89 | 0.28 |
| mid | 31% | 4.98% | 1.00 | 0.28 |
| high | 12% | 1.91% | 0.40 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.927% | -5.7% | 1896 |
| OSTK@2004-01-02 | OSTK | 0.556% | 3.4% | 1752 |
| AXK@2004-01-02 | AXDX | 0.372% | 2.3% | 1115 |
| I@2013-04-18 | I | 0.364% | 2.2% | 364 |
| OSG@2004-01-02 | OSG | 0.345% | 2.1% | 163 |
| VRX@2004-01-02 | BHC | -0.322% | -2.0% | 2044 |
| ZFGN@2014-06-19 | ZFGN | 0.321% | 2.0% | 224 |
| INSY@2013-05-02 | INSY | 0.302% | 1.9% | 958 |
| SRNE@2013-10-25 | SRNE | 0.290% | 1.8% | 754 |
| APPY@2007-08-28 | RIOT | 0.288% | 1.8% | 372 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.09546 | 73.9% | -7.0499% | -4.4% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.05913 | -60.6% | 3.5818% | 2.2% |  |
| 2016-05-25 | AVII@2004-01-02 | SRPT | -0.11301 | 26.6% | -3.0092% | -1.9% |  |
| 2019-11-18 | I@2013-04-18 | I | -0.07434 | -40.1% | 2.9826% | 1.8% |  |
| 2020-03-10 | CY@2004-01-02 | CY | -0.05331 | 48.9% | -2.6061% | -1.6% |  |
| 2019-06-11 | CBAY@2014-06-20 | CBAY | -0.05729 | -45.4% | 2.6035% | 1.6% |  |
| 2021-01-28 | AXK@2004-01-02 | AXDX | -0.08109 | -31.1% | 2.5226% | 1.6% |  |
| 2020-03-17 | XNCR@2013-12-03 | XNCR | -0.06206 | 37.7% | -2.3427% | -1.4% |  |
| 2016-07-08 | CCw@2015-06-19 | CC | -0.12898 | 17.1% | -2.2020% | -1.4% |  |
| 2012-10-16 | OSG@2004-01-02 | OSG | -0.07822 | -27.3% | 2.1332% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.52 | -0.54 | -0.56 |

## Trials

Trials in this window, every evaluation counted: **47,056**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
