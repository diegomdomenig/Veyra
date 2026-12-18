# r2_nw3_bad_news_drift_asymmetry__small

Main, small half only (market-cap rank > 1,000, variant e).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 15% / 67% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.02 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.25 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -3.00 |
| annual return, net of 5 bps | 2.07% |
| daily turnover | 26.2% |
| cost-model cost a year | 35.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.95% / 1.69% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.77 |
| residual Sharpe after momentum and reversal | 0.70 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.70 |
| rank IC x 100 | -0.00 | -0.01 |
| IC t-stat | -0.02 | -0.26 |
| P&L t-stat, gross, unsmoothed | 2.25 | 2.44 |
| Sharpe, gross, best-net half-life | 0.58 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.33 |
| best-net half-life | 2 | 0 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.70** | 0.11 | -0.08 | 0.00 |
| unsmoothed (h0) | 0.70 | 0.70 | 0.11 | -0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.07 | 0.08 | -0.04 | 0.00 | 0.05 | 0.05 | -0.01 | -0.03 | -0.02 | -0.02 | -0.01 | -0.03 | -0.03 | 0.02 | 0.02 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.70 | 1.90% | 6.13% | 48.7% |
| 2 | 0.21 | 0.58 | 2.07% | 3.30% | 26.2% |
| 5 | 0.03 | 0.35 | 0.24% | 2.17% | 17.2% |
| 10 | -0.18 | 0.11 | -1.05% | 1.44% | 11.4% |
| 20 | -0.27 | -0.02 | -1.32% | 0.96% | 7.6% |
| 40 | -0.35 | -0.13 | -1.53% | 0.69% | 5.5% |
| 60 | -0.39 | -0.18 | -1.61% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.06 | 0.02 | 0.03 | 0.07 | -0.00 | -0.03 | -0.02 | -0.03 | -0.04 | -0.07 | -0.04 | -0.04 | -0.05 | -0.06 | -0.02 | -0.04 | -0.06 | -0.06 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.76 | 0.18 | 0.76 | 0.18 | 0.87 | 0.49 |
| 2013 | 0.03 | 0.40 | -0.35 | 0.40 | -0.35 | 0.77 | 0.31 |
| 2014 | -0.05 | -0.25 | -1.01 | -0.25 | -1.01 | 0.30 | -0.22 |
| 2015 | 0.13 | 0.26 | -0.43 | 0.26 | -0.43 | 1.05 | 0.59 |
| 2016 | 0.02 | 1.16 | 0.65 | 1.16 | 0.65 | 1.25 | 0.87 |
| 2017 | 0.04 | 1.42 | 0.84 | 1.42 | 0.84 | 1.15 | 0.78 |
| 2018 | -0.22 | -0.62 | -1.14 | -0.62 | -1.14 | -0.67 | -1.05 |
| 2019 | 0.05 | 0.71 | 0.27 | 0.71 | 0.27 | 0.57 | 0.31 |
| 2020 | 0.25 | 1.66 | 1.25 | 1.66 | 1.25 | 0.65 | 0.37 |
| 2021 | -0.16 | 0.94 | 0.50 | 0.94 | 0.50 | -0.03 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: 58% of the gross P&L (15% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 6.30% against 8.27%).
- Against the market: long side 4.44% a year (Sharpe 0.47), short side 3.83% (Sharpe 0.41; positive = its names lagged the market); long share 54%. Raw: long 11.18%, short -2.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 4.85% | 0.60 | 0.50 |
| mid | 38% | 3.13% | 0.38 | 0.41 |
| high | 4% | 0.29% | 0.08 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARQL@2004-01-02 | ARQL | 0.899% | 10.9% | 29 |
| PTCT@2013-06-20 | PTCT | 0.834% | 10.1% | 292 |
| SABR@2014-04-17 | SABR | 0.770% | 9.3% | 50 |
| OMER@2009-10-08 | OMER | 0.653% | 7.9% | 231 |
| KRYS@2017-09-20 | KRYS | 0.646% | 7.8% | 75 |
| ARCT@2017-11-16 | ARCT | 0.625% | 7.6% | 52 |
| CEMP@2012-02-03 | CEMP | -0.600% | -7.2% | 100 |
| ZONA@2004-01-02 | RPRX | 0.586% | 7.1% | 97 |
| ITEK@2015-02-18 | RCKT | 0.560% | 6.8% | 32 |
| DRNA@2014-01-30 | DRNA | 0.559% | 6.8% | 90 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.08010 | 103.9% | 8.3203% | 10.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.05275 | 121.7% | 6.4171% | 7.8% |  |
| 2012-11-07 | PLXS@2004-01-02 | PLXS | -0.22226 | -26.6% | 5.9223% | 7.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.06635 | 83.4% | 5.5329% | 6.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.05431 | 87.0% | -4.7245% | -5.7% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.06840 | -61.9% | 4.2371% | 5.1% |  |
| 2020-10-08 | CYTK@2004-04-29 | CYTK | 0.09785 | -42.1% | -4.1238% | -5.0% |  |
| 2019-10-07 | AKCA@2017-07-14 | AKCA | -0.12944 | 31.3% | -4.0551% | -4.9% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.06210 | -62.3% | 3.8693% | 4.7% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.06953 | 53.6% | 3.7284% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.02 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **33,280**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
