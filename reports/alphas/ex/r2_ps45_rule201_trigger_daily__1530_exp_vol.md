# r2_ps45_rule201_trigger_daily__1530_exp_vol

__1530_exp sized by volatility (scale='vol').

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.07** |
| Sharpe, gross, unsmoothed | 2.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.18 / 2.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.16 / 2.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 50% / 6% |
| rank IC (1 session ahead), mean | -0.0069 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -2.45 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0045 / 0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.73 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -1.22 |
| Sharpe, net of the cost model ($100M) | -5.15 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 34.5% |
| cost-model cost a year | 25.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 5.03% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.07 | 1.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.07 | 1.84 |
| residual Sharpe after momentum and reversal | 2.18 | 2.02 |
| Sharpe, gross, returns clipped at ±30% | 2.16 | 1.96 |
| rank IC x 100 | -0.69 | -0.06 |
| IC t-stat | -2.45 | -0.27 |
| P&L t-stat, gross, unsmoothed | 6.73 | 5.86 |
| Sharpe, gross, best-net half-life | 1.31 | 1.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.28 |
| best-net half-life | 2 | 0 |
| style R² | 0.18 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.07 | **2.18** | -0.02 | -0.20 | 0.01 |
| unsmoothed (h0) | 2.07 | 2.18 | -0.02 | -0.20 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.13 | -0.25 | 0.05 | 0.07 | -0.24 | -0.04 | 0.22 | -0.00 | -0.02 | -0.07 | -0.04 | 0.11 | -0.02 | -0.02 | 0.18 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 2.07 | -1.71% | 14.76% | 117.1% |
| 2 | 0.12 | 1.31 | 0.45% | 4.34% | 34.5% |
| 5 | -0.05 | 0.74 | -0.16% | 2.24% | 17.7% |
| 10 | -0.24 | 0.34 | -0.69% | 1.42% | 11.3% |
| 20 | -0.36 | 0.10 | -0.97% | 0.99% | 7.9% |
| 40 | -0.31 | 0.07 | -0.84% | 0.77% | 6.1% |
| 60 | -0.25 | 0.11 | -0.66% | 0.70% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.69 | -0.70 | -0.69 | -0.64 | -0.71 | -0.76 | -0.54 | -0.58 | -0.78 | -0.55 | -0.93 | -0.78 | -0.53 | -0.75 | -0.75 | -0.78 | -0.66 | -0.56 | -0.67 | -0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.10 | 2.05 | -0.63 | 2.05 | -0.63 | -0.05 | -1.37 |
| 2013 | -0.60 | 1.75 | -0.83 | 1.75 | -0.83 | 2.93 | 1.72 |
| 2014 | -0.75 | 3.30 | 0.85 | 3.30 | 0.85 | 2.41 | 1.33 |
| 2015 | -1.44 | 3.50 | 1.22 | 3.50 | 1.22 | 2.62 | 1.45 |
| 2016 | 1.42 | -0.44 | -2.61 | -0.44 | -2.61 | 0.47 | -0.92 |
| 2017 | -0.79 | 2.74 | 0.08 | 2.74 | 0.08 | 1.74 | 0.25 |
| 2018 | -0.33 | 3.53 | 0.76 | 3.53 | 0.76 | 0.21 | -1.33 |
| 2019 | -0.43 | 3.00 | 0.63 | 3.00 | 0.63 | 2.24 | 0.66 |
| 2020 | -0.34 | 1.36 | -0.60 | 1.36 | -0.60 | 1.19 | 0.14 |
| 2021 | -2.65 | 1.09 | -1.00 | 1.09 | -1.00 | 0.07 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.07

- Top 1% of name-days: 74% of the gross P&L (50% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 2.16 (return a year 13.18% against 13.25%).
- Against the market: long side 0.01% a year (Sharpe 0.00), short side 13.26% (Sharpe 1.95; positive = its names lagged the market); long share 0%. Raw: long 4.98%, short 8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 7.71% | 1.84 | 0.28 |
| mid | 28% | 3.67% | 0.96 | 0.28 |
| high | 14% | 1.88% | 0.54 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.552% | -4.2% | 1923 |
| OSTK@2004-01-02 | OSTK | 0.346% | 2.6% | 1780 |
| AXK@2004-01-02 | AXDX | 0.323% | 2.4% | 1132 |
| XNCR@2013-12-03 | XNCR | -0.298% | -2.3% | 1060 |
| CBAY@2014-06-20 | CBAY | 0.249% | 1.9% | 358 |
| SRNE@2013-10-25 | SRNE | 0.243% | 1.8% | 767 |
| HZNP@2011-07-28 | HZNP | 0.224% | 1.7% | 1703 |
| CY@2004-01-02 |  | -0.220% | -1.7% | 1655 |
| OSG@2004-01-02 | OSG | 0.216% | 1.6% | 167 |
| VHC@2007-12-26 | VHC | 0.198% | 1.5% | 634 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.06182 | 73.9% | -4.5654% | -3.4% |  |
| 2020-03-17 | XNCR@2013-12-03 | XNCR | -0.08252 | 37.7% | -3.1151% | -2.4% |  |
| 2019-06-11 | CBAY@2014-06-20 | CBAY | -0.06123 | -45.4% | 2.7828% | 2.1% |  |
| 2020-03-10 | CY@2004-01-02 | CY | -0.04666 | 48.9% | -2.2811% | -1.7% |  |
| 2021-01-28 | AXK@2004-01-02 | AXDX | -0.06464 | -31.1% | 2.0110% | 1.5% |  |
| 2019-11-18 | I@2013-04-18 | I | -0.04545 | -40.1% | 1.8234% | 1.4% |  |
| 2020-06-22 | SONO@2018-08-02 | SONO | -0.09180 | 17.8% | -1.6337% | -1.2% |  |
| 2012-10-16 | OSG@2004-01-02 | OSG | -0.05379 | -27.3% | 1.4669% | 1.1% |  |
| 2020-10-16 | NAV@2004-01-02 | NAV | -0.06398 | 22.9% | -1.4630% | -1.1% |  |
| 2016-10-05 | KBR@2006-11-16 | KBR | -0.11637 | 12.6% | -1.4609% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.54 | -0.54 | -0.61 |

## Trials

Trials in this window, every evaluation counted: **47,518**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
