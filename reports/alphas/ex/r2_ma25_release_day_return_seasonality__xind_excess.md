# r2_ma25_release_day_return_seasonality__xind_excess

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: ``__long_excess`` over the main's window (the last 24 events of each kind within 750 sessions, everyday mean over 750 sessions).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.80 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 2.11 |
| IC t-stat (Newey-West, 10 lags) | 2.49 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 2.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.64 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / -0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 1.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 1.08 |
| residual Sharpe after momentum and reversal | 0.75 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 1.09 |
| rank IC x 100 | 0.58 | 1.25 |
| IC t-stat | 2.49 | 2.77 |
| P&L t-stat, gross, unsmoothed | 2.64 | 3.56 |
| Sharpe, gross, best-net half-life | -0.24 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.75** | 0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.80 | 0.75 | 0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.00 | 0.20 | 0.12 | -0.13 | 0.14 | 0.09 | -0.10 | 0.03 | 0.08 | -0.11 | 0.02 | -0.08 | -0.01 | 0.13 | 0.13 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.64 | 0.80 | -2.58% | 3.06% | 24.3% |
| 2 | -1.94 | 0.17 | -2.55% | 2.63% | 20.9% |
| 5 | -1.48 | -0.22 | -2.24% | 1.68% | 13.4% |
| 10 | -0.84 | -0.37 | -1.22% | 0.44% | 3.5% |
| 20 | -0.74 | -0.34 | -1.11% | 0.36% | 2.8% |
| 40 | -0.65 | -0.27 | -1.00% | 0.33% | 2.6% |
| 60 | -0.61 | -0.24 | -0.95% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | -0.24 | 0.04 | -0.32 | -0.01 | 0.17 | -0.45 | -0.28 | -0.26 | -0.60 | 0.15 | -0.22 | 0.25 | -0.09 | 0.39 | 0.36 | -0.17 | -0.04 | 0.02 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 1.09 | -5.77 | 1.09 | -5.77 | 0.04 | -0.47 |
| 2013 | -0.69 | -0.98 | -7.11 | -0.98 | -7.11 | -1.03 | -1.54 |
| 2014 | 0.66 | -0.07 | -5.80 | -0.07 | -5.80 | -1.63 | -1.96 |
| 2015 | 0.84 | 1.13 | -3.44 | 1.13 | -3.44 | -2.32 | -2.62 |
| 2016 | 0.17 | 0.04 | -4.82 | 0.04 | -4.82 | 0.82 | 0.46 |
| 2017 | 0.85 | 1.84 | -3.77 | 1.84 | -3.77 | -0.74 | -1.22 |
| 2018 | -0.12 | -0.63 | -5.81 | -0.63 | -5.81 | -0.59 | -1.03 |
| 2019 | 0.47 | 0.89 | -4.55 | 0.89 | -4.55 | 1.47 | 1.07 |
| 2020 | 3.04 | 2.74 | -0.22 | 2.74 | -0.22 | 0.82 | 0.53 |
| 2021 | 0.49 | 0.37 | -2.33 | 0.37 | -2.33 | 0.08 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 17% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 0.51% against 0.52%).
- Against the market: long side 0.25% a year (Sharpe 0.74), short side 0.27% (Sharpe 0.77; positive = its names lagged the market); long share 48%. Raw: long 2.33%, short -1.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.09% | 0.28 | 0.04 |
| mid | 31% | 0.16% | 0.49 | 0.04 |
| high | 52% | 0.27% | 1.06 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TUP@2004-01-02 | TUP | 0.015% | 2.9% | 293 |
| PCG@2004-01-02 | PCG | 0.013% | 2.5% | 310 |
| IRBT@2005-11-09 | IRBT | 0.013% | 2.4% | 310 |
| FOSL@2004-01-02 | FOSL | -0.012% | -2.4% | 253 |
| HTI@2004-11-01 | HALO | 0.011% | 2.1% | 310 |
| SA@2004-04-20 | SA | 0.010% | 2.0% | 294 |
| CHRS@2014-11-06 | CHRS | 0.010% | 1.9% | 175 |
| APPN@2017-05-25 | APPN | 0.010% | 1.9% | 96 |
| UNFI@2004-01-02 | UNFI | -0.010% | -1.9% | 310 |
| CLR@2007-05-15 | CLR | 0.010% | 1.9% | 310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00098 | 87.7% | -0.0855% | -1.7% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00098 | -75.5% | 0.0740% | 1.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00070 | 101.1% | 0.0707% | 1.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00073 | 96.0% | -0.0696% | -1.3% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00119 | 57.4% | -0.0685% | -1.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00078 | -84.5% | -0.0658% | -1.3% | yes |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00107 | 52.9% | 0.0565% | 1.1% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00082 | -61.9% | 0.0511% | 1.0% |  |
| 2021-07-28 | DNJR@2018-03-20 | BTBT | -0.00136 | 35.8% | -0.0486% | -0.9% |  |
| 2016-11-02 | XENT@2014-07-24 | XENT | -0.00111 | -43.2% | 0.0481% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.73 | 0.87 |

## Trials

Trials in this window, every evaluation counted: **55,540**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
