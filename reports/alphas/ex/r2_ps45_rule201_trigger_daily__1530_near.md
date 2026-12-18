# r2_ps45_rule201_trigger_daily__1530_near

__1530, the near misses alone (-1; every other name 0): the other leg.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 53% / -20% |
| rank IC (1 session ahead), mean | -0.0070 |
| IC information ratio, annualised | -0.83 |
| IC t-stat (Newey-West, 10 lags) | -2.56 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0077 / -1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.43 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | -1.12% |
| daily turnover | 7.5% |
| cost-model cost a year | 5.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.24% / 0.32% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.62 |
| residual Sharpe after momentum and reversal | 0.68 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.80 |
| rank IC x 100 | -0.70 | -0.28 |
| IC t-stat | -2.56 | -1.61 |
| P&L t-stat, gross, unsmoothed | 1.91 | 1.80 |
| Sharpe, gross, best-net half-life | 0.01 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.68** | -0.03 | -0.05 | 0.00 |
| unsmoothed (h0) | 0.66 | 0.68 | -0.03 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.23 | -0.36 | 0.08 | 0.05 | -0.28 | -0.03 | 0.11 | 0.00 | 0.16 | -0.04 | -0.04 | 0.16 | 0.04 | -0.03 | 0.20 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | 0.66 | -11.82% | 17.03% | 135.1% |
| 2 | -1.21 | -0.10 | -5.90% | 5.16% | 41.0% |
| 5 | -0.75 | -0.10 | -3.44% | 2.75% | 21.8% |
| 10 | -0.49 | -0.07 | -2.37% | 1.79% | 14.2% |
| 20 | -0.34 | -0.05 | -1.77% | 1.27% | 10.1% |
| 40 | -0.24 | -0.01 | -1.32% | 1.01% | 8.1% |
| 60 | -0.20 | 0.01 | -1.12% | 0.94% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.70 | -0.43 | -0.42 | -0.63 | -0.44 | -0.77 | -0.67 | -0.77 | -0.70 | -0.65 | -0.61 | -0.86 | -0.56 | -0.39 | -0.62 | -0.91 | -0.64 | -0.80 | -0.61 | -0.73 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.86 | 1.42 | -0.71 | 1.42 | -0.71 | -0.68 | -0.76 |
| 2013 | -0.53 | 1.69 | -0.43 | 1.69 | -0.43 | -0.01 | -0.39 |
| 2014 | -1.19 | 1.68 | 0.01 | 1.68 | 0.01 | 0.78 | 0.54 |
| 2015 | -1.45 | 3.28 | 0.87 | 3.28 | 0.87 | 0.77 | 0.48 |
| 2016 | 1.51 | 1.11 | -1.10 | 1.11 | -1.10 | -0.22 | -0.53 |
| 2017 | -0.19 | 1.48 | -0.98 | 1.48 | -0.98 | -0.31 | -0.70 |
| 2018 | -0.58 | -2.28 | -4.30 | -2.28 | -4.30 | 0.21 | -0.14 |
| 2019 | -0.01 | 0.21 | -1.97 | 0.21 | -1.97 | 0.14 | -0.24 |
| 2020 | -1.52 | -0.82 | -3.04 | -0.82 | -3.04 | -0.63 | -1.07 |
| 2021 | -1.16 | -0.44 | -2.20 | -0.44 | -2.20 | 0.89 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: 55% of the gross P&L (53% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 6.44% against 5.44%).
- Against the market: long side -1.81% a year (Sharpe -0.52), short side 7.24% (Sharpe 0.75; positive = its names lagged the market); long share -33%. Raw: long 6.54%, short -1.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.32% | -0.06 | 0.32 |
| mid | 71% | 3.86% | 0.75 | 0.32 |
| high | 35% | 1.89% | 0.49 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITEK@2015-02-18 | RCKT | -0.436% | -8.0% | 458 |
| CCXI@2012-02-08 | CCXI | -0.402% | -7.4% | 470 |
| WATT@2014-03-28 | WATT | -0.397% | -7.3% | 630 |
| ZLC@2004-01-02 |  | -0.380% | -7.0% | 215 |
| DNJR@2018-03-20 | BTBT | -0.351% | -6.5% | 182 |
| GDP@2004-01-02 | GDP | 0.326% | 6.0% | 650 |
| JCP@2004-01-02 | JCP | -0.298% | -5.5% | 1237 |
| ARIA@2004-01-02 |  | 0.292% | 5.4% | 1121 |
| LCI@2004-01-02 | LCI | 0.292% | 5.4% | 1528 |
| ALDR@2014-05-08 |  | 0.274% | 5.0% | 1025 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-12-27 | WATT@2014-03-28 | WATT | -0.10355 | 53.7% | -5.5618% | -10.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.05600 | 83.4% | -4.6697% | -8.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.02298 | 199.7% | -4.5905% | -8.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.04220 | 96.0% | -4.0503% | -7.5% |  |
| 2014-02-19 | ZLC@2004-01-02 | ZLC | -0.07730 | 40.3% | -3.1160% | -5.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.02753 | 109.7% | -3.0203% | -5.6% |  |
| 2014-11-28 | GDP@2004-01-02 | GDP | -0.08242 | -34.2% | 2.8218% | 5.2% |  |
| 2014-11-28 | PVA@2004-01-02 | PVA | -0.08152 | -29.4% | 2.3996% | 4.4% |  |
| 2014-07-10 | LL@2007-11-09 | LL | -0.10805 | -21.5% | 2.3277% | 4.3% |  |
| 2013-10-11 | ARIA@2004-01-02 | ARIA | -0.10714 | -21.3% | 2.2774% | 4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.88 | -0.67 | -0.57 |

## Trials

Trials in this window, every evaluation counted: **46,076**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
