# r2_ma25_release_day_return_seasonality__ext

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: PPI, retail sales and the advance GDP estimate as further kinds, on their eves too.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.13 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.21 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 11% / 73% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.14 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / -0.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.20 | 0.56 |
| residual Sharpe after momentum and reversal | 0.13 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.56 |
| rank IC x 100 | 0.19 | 0.46 |
| IC t-stat | 1.36 | 2.15 |
| P&L t-stat, gross, unsmoothed | 0.65 | 1.76 |
| Sharpe, gross, best-net half-life | -0.03 | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.20 | **0.13** | 0.02 | 0.00 | 0.02 |
| unsmoothed (h0) | 0.20 | 0.13 | 0.02 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.12 | 0.19 | 0.12 | -0.11 | 0.07 | 0.50 | 0.00 | 0.44 | 0.10 | -0.30 | -0.34 | -0.23 | -0.31 | 0.27 | 0.42 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.14 | 0.20 | -4.73% | 4.81% | 38.2% |
| 2 | -2.58 | 0.09 | -3.29% | 3.24% | 25.7% |
| 5 | -1.30 | 0.10 | -2.04% | 1.96% | 15.5% |
| 10 | -0.61 | -0.09 | -1.00% | 0.60% | 4.8% |
| 20 | -0.52 | -0.11 | -0.84% | 0.41% | 3.3% |
| 40 | -0.43 | -0.07 | -0.70% | 0.34% | 2.7% |
| 60 | -0.38 | -0.03 | -0.62% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | -0.01 | 0.38 | 0.03 | 0.20 | 0.15 | -0.07 | -0.01 | 0.04 | 0.05 | 0.07 | -0.12 | 0.25 | 0.02 | 0.27 | 0.13 | -0.04 | 0.29 | 0.21 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -0.06 | -7.03 | -0.06 | -7.03 | 0.36 | -0.04 |
| 2013 | -0.26 | -1.52 | -8.57 | -1.52 | -8.57 | -1.61 | -2.12 |
| 2014 | 0.66 | 0.46 | -7.83 | 0.46 | -7.83 | -2.44 | -2.95 |
| 2015 | 0.35 | 0.13 | -6.01 | 0.13 | -6.01 | 0.98 | 0.49 |
| 2016 | -0.29 | -0.95 | -7.00 | -0.95 | -7.00 | -0.33 | -0.73 |
| 2017 | 0.88 | 1.78 | -5.22 | 1.78 | -5.22 | -0.00 | -0.46 |
| 2018 | -0.34 | -1.51 | -7.95 | -1.51 | -7.95 | -0.80 | -1.20 |
| 2019 | -0.15 | 0.22 | -6.11 | 0.22 | -6.11 | 0.99 | 0.71 |
| 2020 | 0.81 | 1.66 | -3.58 | 1.66 | -3.58 | 1.34 | 1.10 |
| 2021 | 0.44 | 0.34 | -4.97 | 0.34 | -4.97 | -1.08 | -1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.20

- Top 1% of name-days: 7% of the gross P&L (11% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.13% against 0.13%).
- Against the market: long side 0.11% a year (Sharpe 0.27), short side 0.01% (Sharpe 0.03; positive = its names lagged the market); long share 89%. Raw: long 2.04%, short -1.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | -0.05% | -0.11 | 0.07 |
| mid | 135% | 0.18% | 0.49 | 0.07 |
| high | 0% | 0.00% | 0.00 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | 0.021% | 16.2% | 534 |
| PANL@2004-01-02 | OLED | 0.016% | 12.2% | 534 |
| CTCT@2007-10-03 |  | 0.015% | 11.5% | 223 |
| SLB@2004-01-02 | SLB | 0.014% | 11.0% | 534 |
| DCPH@2017-09-28 | DCPH | 0.014% | 10.8% | 87 |
| CLB@2004-01-02 | CLB | 0.014% | 10.7% | 534 |
| AAVL@2014-07-31 | ADVM | 0.014% | 10.7% | 96 |
| AHC@2004-01-02 | HES | -0.013% | -10.1% | 534 |
| CLR@2007-05-15 | CLR | 0.013% | 10.1% | 534 |
| OSTK@2004-01-02 | OSTK | -0.013% | -10.0% | 468 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00104 | -75.5% | 0.0782% | 6.0% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00147 | 52.9% | 0.0778% | 6.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00074 | 96.0% | -0.0712% | -5.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00074 | 87.7% | -0.0652% | -5.0% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00100 | -64.9% | 0.0652% | 5.0% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00110 | 57.4% | -0.0629% | -4.8% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | 0.00109 | -57.0% | -0.0618% | -4.7% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | 0.00106 | -55.6% | -0.0587% | -4.5% |  |
| 2021-11-09 | AMRS@2010-09-28 | AMRS | 0.00141 | -38.7% | -0.0547% | -4.2% |  |
| 2020-03-17 | PCR@2004-01-02 | TPC | -0.00118 | -45.4% | 0.0538% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.39 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **54,196**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
