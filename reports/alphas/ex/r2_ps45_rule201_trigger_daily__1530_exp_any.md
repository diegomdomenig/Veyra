# r2_ps45_rule201_trigger_daily__1530_exp_any

__1530_exp counting names that triggered again on day t by 15:30 too (still restricted on t+1).

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.76** |
| Sharpe, gross, unsmoothed | 1.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.93 / 1.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.88 / 1.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 54% / 2% |
| rank IC (1 session ahead), mean | -0.0069 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -2.47 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0049 / -0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.85 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -1.00 |
| Sharpe, net of the cost model ($100M) | -5.14 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 36.4% |
| cost-model cost a year | 34.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.36% / 5.90% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.76 | 1.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.76 | 1.59 |
| residual Sharpe after momentum and reversal | 1.93 | 1.79 |
| Sharpe, gross, returns clipped at ±30% | 1.88 | 1.73 |
| rank IC x 100 | -0.69 | -0.08 |
| IC t-stat | -2.47 | -0.40 |
| P&L t-stat, gross, unsmoothed | 5.85 | 5.22 |
| Sharpe, gross, best-net half-life | 1.01 | 1.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.28 |
| best-net half-life | 2 | 0 |
| style R² | 0.26 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.76 | **1.93** | 0.01 | -0.39 | 0.03 |
| unsmoothed (h0) | 1.76 | 1.93 | 0.01 | -0.39 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.16 | -0.24 | 0.09 | 0.04 | -0.22 | -0.02 | 0.38 | 0.02 | -0.04 | -0.06 | -0.07 | 0.07 | -0.04 | -0.02 | 0.26 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 1.76 | -0.39% | 15.08% | 119.7% |
| 2 | 0.13 | 1.01 | 0.70% | 4.59% | 36.4% |
| 5 | -0.09 | 0.47 | -0.44% | 2.42% | 19.2% |
| 10 | -0.27 | 0.13 | -1.24% | 1.58% | 12.5% |
| 20 | -0.39 | -0.08 | -1.76% | 1.15% | 9.1% |
| 40 | -0.39 | -0.12 | -1.75% | 0.94% | 7.4% |
| 60 | -0.35 | -0.10 | -1.61% | 0.88% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.69 | -0.75 | -0.64 | -0.62 | -0.78 | -0.76 | -0.49 | -0.62 | -0.76 | -0.60 | -1.00 | -0.78 | -0.51 | -0.72 | -0.80 | -0.80 | -0.63 | -0.55 | -0.64 | -0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.17 | 1.78 | -0.23 | 1.78 | -0.23 | 0.64 | -0.14 |
| 2013 | -0.53 | 1.15 | -0.71 | 1.15 | -0.71 | 2.77 | 1.86 |
| 2014 | -1.08 | 2.03 | 0.26 | 2.03 | 0.26 | 2.12 | 1.23 |
| 2015 | -1.31 | 3.86 | 2.20 | 3.86 | 2.20 | 2.46 | 1.68 |
| 2016 | 1.39 | -1.13 | -2.70 | -1.13 | -2.70 | -0.18 | -1.28 |
| 2017 | -0.64 | 2.81 | 0.75 | 2.81 | 0.75 | 1.43 | 0.34 |
| 2018 | -0.34 | 3.83 | 1.46 | 3.83 | 1.46 | 0.10 | -1.13 |
| 2019 | -0.51 | 3.00 | 1.12 | 3.00 | 1.12 | 1.91 | 0.80 |
| 2020 | -0.48 | 0.97 | -0.86 | 0.97 | -0.86 | 0.23 | -0.57 |
| 2021 | -2.33 | 0.65 | -0.89 | 0.65 | -0.89 | -0.55 | -1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.76

- Top 1% of name-days: 85% of the gross P&L (54% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.88 (return a year 14.91% against 14.90%).
- Against the market: long side -0.10% a year (Sharpe -0.03), short side 15.00% (Sharpe 1.60; positive = its names lagged the market); long share -1%. Raw: long 5.23%, short 9.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 10.15% | 1.98 | 0.30 |
| mid | 26% | 3.89% | 0.76 | 0.29 |
| high | 6% | 0.86% | 0.18 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.973% | -6.5% | 1968 |
| OSTK@2004-01-02 | OSTK | 0.495% | 3.3% | 1819 |
| ZFGN@2014-06-19 | ZFGN | 0.433% | 2.9% | 229 |
| OSG@2004-01-02 | OSG | 0.356% | 2.4% | 169 |
| CRC@2014-12-01 | CRC | -0.354% | -2.4% | 825 |
| I@2013-04-18 | I | 0.323% | 2.2% | 376 |
| VHC@2007-12-26 | VHC | 0.309% | 2.1% | 651 |
| SRNE@2013-10-25 | SRNE | 0.307% | 2.1% | 782 |
| CCw@2015-06-19 | CC | -0.275% | -1.8% | 1199 |
| TGI@2004-01-02 | TGI | -0.273% | -1.8% | 2094 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.09507 | 73.9% | -7.0212% | -4.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.03952 | 77.5% | -3.0640% | -2.1% |  |
| 2016-05-25 | AVII@2004-01-02 | SRPT | -0.11261 | 26.6% | -2.9984% | -2.0% |  |
| 2019-11-18 | I@2013-04-18 | I | -0.07406 | -40.1% | 2.9714% | 2.0% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.04583 | -60.6% | 2.7760% | 1.9% |  |
| 2019-06-11 | CBAY@2014-06-20 | CBAY | -0.05739 | -45.4% | 2.6080% | 1.8% |  |
| 2016-07-08 | CCw@2015-06-19 | CC | -0.12917 | 17.1% | -2.2054% | -1.5% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.06630 | -32.3% | 2.1445% | 1.4% |  |
| 2012-10-16 | OSG@2004-01-02 | OSG | -0.07816 | -27.3% | 2.1317% | 1.4% |  |
| 2020-05-27 | TGI@2004-01-02 | TGI | -0.06590 | 30.7% | -2.0212% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.57 | -0.59 | -0.65 |

## Trials

Trials in this window, every evaluation counted: **47,098**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
