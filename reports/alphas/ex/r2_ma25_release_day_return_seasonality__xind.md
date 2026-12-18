# r2_ma25_release_day_return_seasonality__xind

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: the return minus its leave-one-out SIC2 mean in place of e (no fitted coefficients), the main's window.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 11% / 18% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 2.27 |
| IC t-stat (Newey-West, 10 lags) | 2.64 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 2.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.44 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / -0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 1.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 1.02 |
| residual Sharpe after momentum and reversal | 0.62 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 1.03 |
| rank IC x 100 | 0.67 | 1.36 |
| IC t-stat | 2.64 | 3.11 |
| P&L t-stat, gross, unsmoothed | 2.28 | 3.42 |
| Sharpe, gross, best-net half-life | 0.00 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **0.62** | 0.02 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.69 | 0.62 | 0.02 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | 0.29 | 0.12 | -0.12 | 0.17 | 0.47 | -0.08 | 0.44 | 0.06 | -0.34 | -0.27 | -0.27 | -0.26 | 0.33 | 0.45 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.44 | 0.69 | -2.61% | 3.06% | 24.3% |
| 2 | -1.57 | 0.34 | -2.27% | 2.62% | 20.8% |
| 5 | -1.01 | 0.02 | -1.85% | 1.67% | 13.2% |
| 10 | -0.39 | -0.04 | -0.77% | 0.43% | 3.5% |
| 20 | -0.34 | -0.03 | -0.67% | 0.35% | 2.8% |
| 40 | -0.30 | -0.01 | -0.60% | 0.33% | 2.6% |
| 60 | -0.28 | 0.00 | -0.57% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | -0.14 | 0.17 | -0.02 | 0.18 | 0.28 | -0.44 | -0.02 | -0.20 | -0.28 | 0.44 | -0.04 | 0.35 | -0.02 | 0.72 | 0.44 | -0.09 | -0.02 | 0.12 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 0.14 | -5.86 | 0.14 | -5.86 | 0.60 | 0.16 |
| 2013 | -0.67 | -1.18 | -7.08 | -1.18 | -7.08 | -1.53 | -2.02 |
| 2014 | 0.61 | -0.43 | -5.97 | -0.43 | -5.97 | -1.92 | -2.30 |
| 2015 | 1.49 | 1.61 | -2.84 | 1.61 | -2.84 | -1.93 | -2.36 |
| 2016 | -0.05 | -0.32 | -4.32 | -0.32 | -4.32 | -0.73 | -1.12 |
| 2017 | 1.54 | 2.33 | -3.02 | 2.33 | -3.02 | 0.53 | 0.15 |
| 2018 | 0.19 | -0.33 | -5.18 | -0.33 | -5.18 | -0.16 | -0.50 |
| 2019 | 0.58 | 0.79 | -4.04 | 0.79 | -4.04 | 1.12 | 0.85 |
| 2020 | 3.15 | 2.43 | -0.18 | 2.43 | -0.18 | 1.34 | 1.16 |
| 2021 | 0.22 | -0.02 | -2.69 | -0.02 | -2.69 | -0.37 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: -8% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 0.48% against 0.48%).
- Against the market: long side 0.24% a year (Sharpe 0.66), short side 0.25% (Sharpe 0.65; positive = its names lagged the market); long share 49%. Raw: long 2.32%, short -1.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.09% | 0.26 | 0.04 |
| mid | 31% | 0.15% | 0.43 | 0.04 |
| high | 51% | 0.25% | 0.88 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TUP@2004-01-02 | TUP | 0.015% | 3.1% | 293 |
| FOSL@2004-01-02 | FOSL | -0.013% | -2.7% | 253 |
| IRBT@2005-11-09 | IRBT | 0.013% | 2.6% | 310 |
| PCG@2004-01-02 | PCG | 0.012% | 2.4% | 310 |
| SA@2004-04-20 | SA | 0.011% | 2.3% | 294 |
| CLR@2007-05-15 | CLR | 0.011% | 2.2% | 310 |
| HTI@2004-11-01 | HALO | 0.011% | 2.2% | 310 |
| MDXG@2013-04-25 | MDXG | 0.010% | 2.1% | 117 |
| APPN@2017-05-25 | APPN | 0.010% | 2.1% | 96 |
| CHRS@2014-11-06 | CHRS | 0.010% | 2.1% | 175 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00113 | 87.7% | -0.0991% | -2.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00077 | 101.1% | 0.0774% | 1.6% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00125 | 57.4% | -0.0715% | -1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00084 | -84.5% | -0.0713% | -1.5% | yes |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00094 | -75.5% | 0.0711% | 1.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00072 | 96.0% | -0.0689% | -1.4% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00100 | 52.9% | 0.0528% | 1.1% |  |
| 2021-07-28 | DNJR@2018-03-20 | BTBT | -0.00138 | 35.8% | -0.0496% | -1.0% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00091 | 50.6% | -0.0461% | -1.0% |  |
| 2018-08-01 | DBD@2004-01-02 | DBD | -0.00122 | -37.9% | 0.0461% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.81 | 1.01 |

## Trials

Trials in this window, every evaluation counted: **54,910**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
