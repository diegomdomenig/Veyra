# r2_pm59_seasonality_resid__cal

y1to4 aligned by calendar date (the window starts after the same date k years ago; variant e).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -115% / 13% / -3% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 4.35 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 4.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.81 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.15 |
| residual Sharpe after momentum and reversal | 0.25 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.19 |
| rank IC x 100 | 0.37 | 0.45 |
| IC t-stat | 4.35 | 4.23 |
| P&L t-stat, gross, unsmoothed | 1.07 | 0.48 |
| Sharpe, gross, best-net half-life | 0.10 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.34 | **0.25** | 0.12 | -0.00 | 0.09 |
| unsmoothed (h0) | 0.34 | 0.25 | 0.12 | -0.00 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.15 | 0.08 | -0.05 | -0.01 | 0.47 | -0.04 | 0.67 | -0.02 | -0.38 | -0.41 | -0.27 | -0.35 | 0.33 | 0.61 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.81 | 0.34 | -3.32% | 3.70% | 29.3% |
| 2 | -0.91 | 0.18 | -1.70% | 1.78% | 14.2% |
| 5 | -0.75 | 0.04 | -1.46% | 1.30% | 10.3% |
| 10 | -0.67 | -0.05 | -1.37% | 1.02% | 8.1% |
| 20 | -0.54 | -0.06 | -1.18% | 0.80% | 6.4% |
| 40 | -0.35 | 0.02 | -0.84% | 0.63% | 5.0% |
| 60 | -0.22 | 0.10 | -0.56% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.29 | 0.25 | 0.20 | 0.14 | 0.14 | 0.10 | 0.07 | 0.07 | 0.07 | 0.06 | 0.03 | 0.01 | 0.00 | -0.02 | -0.04 | -0.04 | -0.07 | -0.09 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | 2.46 | -0.86 | 2.46 | -0.86 | -0.18 | -0.74 |
| 2013 | 0.46 | 1.55 | -2.01 | 1.55 | -2.01 | -0.19 | -0.81 |
| 2014 | 0.43 | 1.67 | -1.27 | 1.67 | -1.27 | 1.11 | 0.57 |
| 2015 | 1.09 | 3.04 | 0.49 | 3.04 | 0.49 | 2.33 | 1.97 |
| 2016 | 0.36 | -0.54 | -2.28 | -0.54 | -2.28 | -2.00 | -2.26 |
| 2017 | 1.19 | 2.46 | -0.15 | 2.46 | -0.15 | -0.60 | -1.05 |
| 2018 | 0.22 | 0.88 | -1.70 | 0.88 | -1.70 | -1.05 | -1.43 |
| 2019 | -0.33 | -1.49 | -3.82 | -1.49 | -3.82 | -0.53 | -0.84 |
| 2020 | -0.01 | -0.88 | -2.33 | -0.88 | -2.33 | 2.30 | 2.06 |
| 2021 | -0.32 | -1.55 | -3.15 | -1.55 | -3.15 | -0.36 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.34

- Top 1% of name-days: -115% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.67% against 0.63%).
- Against the market: long side 0.55% a year (Sharpe 0.48), short side 0.07% (Sharpe 0.07; positive = its names lagged the market); long share 89%. Raw: long 8.42%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.33% | 0.34 | 0.34 |
| mid | 33% | 0.21% | 0.21 | 0.33 |
| high | 14% | 0.09% | 0.10 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | 0.042% | 6.6% | 2517 |
| GME@2004-01-02 | GME | -0.041% | -6.5% | 2285 |
| WATT@2014-03-28 | WATT | -0.040% | -6.3% | 669 |
| ANAB@2017-01-26 | ANAB | -0.036% | -5.8% | 743 |
| W@2014-10-02 | W | 0.031% | 4.9% | 1326 |
| ITEK@2015-02-18 | RCKT | -0.030% | -4.9% | 483 |
| ITMN@2004-01-02 |  | 0.030% | 4.8% | 691 |
| EXAS@2004-01-02 | EXAS | 0.030% | 4.8% | 2517 |
| ALDR@2014-05-08 |  | -0.030% | -4.8% | 883 |
| SHOP@2015-05-21 | SHOP | 0.028% | 4.5% | 1167 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00196 | 170.8% | 0.3339% | 5.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00172 | 168.1% | -0.2886% | -4.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00176 | 112.4% | -0.1984% | -3.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00200 | 92.4% | 0.1850% | 2.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00167 | 106.0% | 0.1772% | 2.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00191 | -89.9% | 0.1717% | 2.7% | yes |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00234 | 72.9% | -0.1702% | -2.7% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00192 | -78.8% | -0.1517% | -2.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00128 | 114.4% | 0.1460% | 2.3% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00170 | 83.4% | -0.1419% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.34 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **44,564**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
