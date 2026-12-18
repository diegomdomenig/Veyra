# r2_ma25_release_day_return_seasonality__long_cpi

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: ``__long`` on CPI eves only.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 11% / 14% |
| rank IC (1 session ahead), mean | 0.0136 |
| IC information ratio, annualised | 3.73 |
| IC t-stat (Newey-West, 10 lags) | 2.58 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0137 / 2.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.46 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 5% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.93 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.93 |
| residual Sharpe after momentum and reversal | 0.70 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.93 |
| rank IC x 100 | 1.36 | 2.20 |
| IC t-stat | 2.58 | 2.32 |
| P&L t-stat, gross, unsmoothed | 2.44 | 3.00 |
| Sharpe, gross, best-net half-life | 0.20 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.70** | 0.01 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.76 | 0.70 | 0.01 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.07 | 0.24 | 0.06 | -0.01 | 0.06 | 0.39 | -0.05 | 0.42 | 0.02 | -0.33 | -0.32 | -0.30 | -0.35 | 0.31 | 0.37 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | 0.76 | -0.81% | 1.20% | 9.5% |
| 2 | -0.69 | 0.44 | -0.80% | 1.24% | 9.9% |
| 5 | -0.72 | 0.11 | -1.26% | 1.31% | 10.4% |
| 10 | -0.33 | 0.05 | -0.80% | 0.69% | 5.5% |
| 20 | -0.10 | 0.15 | -0.21% | 0.26% | 2.1% |
| 40 | -0.08 | 0.18 | -0.16% | 0.26% | 2.0% |
| 60 | -0.07 | 0.20 | -0.13% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.36 | -0.17 | 0.65 | 0.54 | -0.02 | 1.07 | 0.18 | -0.15 | -0.17 | -0.41 | 0.51 | -0.38 | 0.32 | -0.04 | 0.81 | 0.32 | 0.20 | -0.43 | -0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 0.33 | -3.21 | 0.33 | -3.21 | 0.43 | 0.03 |
| 2013 | -0.60 | -0.97 | -4.65 | -0.97 | -4.65 | -0.89 | -1.36 |
| 2014 | 0.18 | 0.01 | -3.28 | 0.01 | -3.28 | -0.60 | -1.08 |
| 2015 | 0.58 | 0.26 | -3.37 | 0.26 | -3.37 | -0.81 | -1.28 |
| 2016 | 1.74 | 1.08 | -2.12 | 1.08 | -2.12 | 0.01 | -0.40 |
| 2017 | 1.58 | 1.81 | -1.45 | 1.81 | -1.45 | -0.78 | -1.18 |
| 2018 | 2.09 | 0.96 | -2.25 | 0.96 | -2.25 | 0.75 | 0.43 |
| 2019 | 0.47 | 1.25 | -3.28 | 1.25 | -3.28 | 0.28 | -0.01 |
| 2020 | 6.53 | 2.32 | 1.39 | 2.32 | 1.39 | 1.54 | 1.36 |
| 2021 | 0.48 | -0.38 | -1.63 | -0.38 | -1.63 | -0.20 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: -3% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 0.40% against 0.41%).
- Against the market: long side 0.18% a year (Sharpe 0.69), short side 0.23% (Sharpe 0.80; positive = its names lagged the market); long share 45%. Raw: long 0.15%, short 0.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.11% | 0.58 | 0.02 |
| mid | 41% | 0.17% | 0.67 | 0.02 |
| high | 32% | 0.13% | 0.63 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HTI@2004-11-01 | HALO | 0.013% | 3.1% | 120 |
| RRGB@2004-01-02 | RRGB | 0.011% | 2.7% | 120 |
| RARX@2016-10-26 |  | 0.010% | 2.4% | 13 |
| SGEN@2004-01-02 | SGEN | 0.009% | 2.3% | 120 |
| FOSL@2004-01-02 | FOSL | -0.009% | -2.2% | 98 |
| PCG@2004-01-02 | PCG | 0.009% | 2.2% | 120 |
| CLVS@2011-11-16 | CLVS | 0.008% | 2.0% | 90 |
| TDSC@2004-01-02 | DDD | -0.008% | -2.0% | 116 |
| CAKE@2004-01-02 | CAKE | 0.008% | 1.9% | 120 |
| DDS@2004-01-02 | DDS | 0.007% | 1.7% | 120 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00097 | 101.1% | 0.0977% | 2.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00097 | 87.7% | -0.0855% | -2.1% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00127 | 57.4% | -0.0728% | -1.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00085 | -84.5% | -0.0715% | -1.8% | yes |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00109 | 53.0% | 0.0575% | 1.4% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | -0.00108 | -43.6% | 0.0470% | 1.2% |  |
| 2019-10-10 | PCG@2004-01-02 | PCG | -0.00158 | -29.1% | 0.0458% | 1.1% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00083 | 50.6% | -0.0421% | -1.0% |  |
| 2021-02-10 | ACB@2018-10-23 | ACB | -0.00177 | 21.2% | -0.0374% | -0.9% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.00084 | 40.9% | 0.0344% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 2.02 | 1.50 |

## Trials

Trials in this window, every evaluation counted: **55,330**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
