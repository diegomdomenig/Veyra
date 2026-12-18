# r2_pm59_seasonality_resid__y2to4_cal

Mean enow over years 2-4, calendar-date windows.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.55 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -86% / 13% / 5% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.62 |
| IC t-stat (Newey-West, 10 lags) | 4.91 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 4.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.70 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / 0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.36 |
| residual Sharpe after momentum and reversal | 0.46 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.39 |
| rank IC x 100 | 0.38 | 0.44 |
| IC t-stat | 4.91 | 4.93 |
| P&L t-stat, gross, unsmoothed | 1.56 | 1.12 |
| Sharpe, gross, best-net half-life | 0.03 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.46** | 0.06 | -0.00 | 0.03 |
| unsmoothed (h0) | 0.52 | 0.46 | 0.06 | -0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.11 | 0.08 | -0.04 | -0.03 | 0.35 | 0.02 | 0.54 | 0.02 | -0.32 | -0.37 | -0.24 | -0.29 | 0.28 | 0.41 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.70 | 0.52 | -2.89% | 3.52% | 27.9% |
| 2 | -0.78 | 0.37 | -1.36% | 1.76% | 13.9% |
| 5 | -0.62 | 0.23 | -1.12% | 1.28% | 10.2% |
| 10 | -0.56 | 0.12 | -1.05% | 1.01% | 8.0% |
| 20 | -0.49 | 0.04 | -0.96% | 0.79% | 6.3% |
| 40 | -0.40 | 0.02 | -0.83% | 0.63% | 5.0% |
| 60 | -0.34 | 0.03 | -0.73% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.33 | 0.27 | 0.23 | 0.17 | 0.15 | 0.11 | 0.09 | 0.08 | 0.08 | 0.07 | 0.05 | 0.03 | 0.02 | -0.01 | -0.00 | -0.00 | -0.04 | -0.07 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 1.82 | -1.65 | 1.82 | -1.65 | 0.16 | -0.49 |
| 2013 | 0.33 | 0.99 | -2.61 | 0.99 | -2.61 | -1.10 | -1.80 |
| 2014 | 0.13 | 0.62 | -2.23 | 0.62 | -2.23 | 0.96 | 0.42 |
| 2015 | 0.95 | 3.23 | 0.45 | 3.23 | 0.45 | 2.05 | 1.57 |
| 2016 | 0.63 | 0.89 | -1.35 | 0.89 | -1.35 | -1.93 | -2.27 |
| 2017 | 0.96 | 2.46 | 0.12 | 2.46 | 0.12 | -0.13 | -0.56 |
| 2018 | 0.29 | 1.11 | -1.35 | 1.11 | -1.35 | -0.42 | -0.88 |
| 2019 | 0.12 | -0.40 | -2.77 | -0.40 | -2.77 | -0.29 | -0.65 |
| 2020 | 0.23 | -0.21 | -1.62 | -0.21 | -1.62 | 1.42 | 1.15 |
| 2021 | -0.32 | -2.29 | -3.87 | -2.29 | -3.87 | -0.48 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: -86% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.90% against 0.87%).
- Against the market: long side 0.48% a year (Sharpe 0.45), short side 0.39% (Sharpe 0.39; positive = its names lagged the market); long share 55%. Raw: long 8.35%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.33% | 0.36 | 0.34 |
| mid | 42% | 0.37% | 0.41 | 0.33 |
| high | 20% | 0.18% | 0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -5.7% | 2285 |
| WATT@2014-03-28 | WATT | -0.041% | -4.7% | 550 |
| ITMN@2004-01-02 |  | 0.038% | 4.4% | 691 |
| DXCM@2005-04-14 | DXCM | 0.036% | 4.1% | 2517 |
| W@2014-10-02 | W | 0.034% | 3.9% | 1074 |
| EXAS@2004-01-02 | EXAS | 0.032% | 3.7% | 2517 |
| ARWR@2004-09-03 | ARWR | -0.031% | -3.6% | 1429 |
| ITEK@2015-02-18 | RCKT | -0.030% | -3.5% | 483 |
| IBTX@2013-04-03 | IBTX | 0.029% | 3.3% | 882 |
| SBNY@2004-03-23 | SBNY | 0.028% | 3.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00206 | 170.8% | 0.3510% | 4.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00180 | 168.1% | -0.3018% | -3.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00170 | 124.5% | 0.2119% | 2.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00184 | 112.4% | -0.2074% | -2.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00203 | -89.9% | 0.1826% | 2.1% | yes |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00170 | 106.0% | 0.1796% | 2.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00156 | 114.4% | 0.1779% | 2.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00161 | 109.7% | -0.1769% | -2.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00164 | 99.8% | 0.1633% | 1.9% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00195 | 83.4% | -0.1628% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.37 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **45,446**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
