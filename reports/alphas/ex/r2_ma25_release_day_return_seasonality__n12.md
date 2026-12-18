# r2_ma25_release_day_return_seasonality__n12

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: the last 12 events of each kind (at least 8).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 11% / 38% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 1.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.89 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / -0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.69 |
| residual Sharpe after momentum and reversal | 0.32 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.69 |
| rank IC x 100 | 0.30 | 0.69 |
| IC t-stat | 1.48 | 2.37 |
| P&L t-stat, gross, unsmoothed | 1.20 | 2.27 |
| Sharpe, gross, best-net half-life | 0.08 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.32** | 0.01 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.38 | 0.32 | 0.01 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.10 | 0.19 | 0.12 | -0.11 | 0.10 | 0.49 | -0.02 | 0.34 | 0.10 | -0.24 | -0.23 | -0.17 | -0.22 | 0.23 | 0.34 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.89 | 0.38 | -2.90% | 3.06% | 24.3% |
| 2 | -2.34 | 0.11 | -2.64% | 2.63% | 20.8% |
| 5 | -1.38 | -0.06 | -1.97% | 1.67% | 13.3% |
| 10 | -0.49 | -0.03 | -0.75% | 0.45% | 3.6% |
| 20 | -0.40 | -0.01 | -0.62% | 0.36% | 2.9% |
| 40 | -0.31 | 0.05 | -0.49% | 0.32% | 2.6% |
| 60 | -0.27 | 0.08 | -0.43% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | -0.20 | -0.18 | 0.08 | 0.12 | 0.31 | -0.05 | 0.12 | -0.21 | 0.12 | 0.16 | 0.00 | 0.26 | -0.06 | 0.48 | 0.02 | -0.12 | 0.30 | 0.18 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.45 | -0.50 | -6.30 | -0.50 | -6.30 | 0.23 | -0.19 |
| 2013 | -0.02 | 0.09 | -6.63 | 0.09 | -6.63 | -1.21 | -1.71 |
| 2014 | 1.09 | 0.99 | -6.29 | 0.99 | -6.29 | -0.68 | -1.15 |
| 2015 | -0.23 | -0.18 | -4.94 | -0.18 | -4.94 | -0.56 | -1.04 |
| 2016 | -0.93 | -1.32 | -5.48 | -1.32 | -5.48 | -0.83 | -1.24 |
| 2017 | 1.22 | 1.51 | -5.07 | 1.51 | -5.07 | 0.19 | -0.22 |
| 2018 | 0.11 | 0.24 | -5.82 | 0.24 | -5.82 | 0.51 | 0.15 |
| 2019 | 0.57 | 1.56 | -3.83 | 1.56 | -3.83 | 0.69 | 0.37 |
| 2020 | 2.14 | 2.09 | -1.85 | 2.09 | -1.85 | 0.75 | 0.49 |
| 2021 | -0.27 | -0.91 | -5.34 | -0.91 | -5.34 | 0.27 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 24% of the gross P&L (11% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.19% against 0.19%).
- Against the market: long side 0.03% a year (Sharpe 0.11), short side 0.15% (Sharpe 0.51; positive = its names lagged the market); long share 18%. Raw: long 2.12%, short -1.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.02% | 0.06 | 0.04 |
| mid | 38% | 0.07% | 0.28 | 0.04 |
| high | 53% | 0.10% | 0.42 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRBT@2005-11-09 | IRBT | 0.015% | 8.0% | 310 |
| CLR@2007-05-15 | CLR | 0.012% | 6.4% | 310 |
| CATM@2007-12-11 | CATM | 0.012% | 6.2% | 284 |
| WING@2015-06-12 | WING | 0.011% | 6.0% | 150 |
| MDCA@2004-01-02 | MDCA | 0.011% | 6.0% | 62 |
| PBYI@2012-10-19 | PBYI | 0.010% | 5.2% | 217 |
| LEN@2004-01-02 | LEN | 0.010% | 5.1% | 310 |
| EEFT@2004-01-02 | EEFT | 0.009% | 4.9% | 310 |
| THC@2004-01-02 | THC | -0.009% | -4.8% | 306 |
| AGIO@2013-07-24 | AGIO | -0.009% | -4.6% | 205 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00112 | -75.5% | 0.0847% | 4.4% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00123 | -64.9% | 0.0796% | 4.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00052 | 134.8% | 0.0697% | 3.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00072 | 96.0% | -0.0693% | -3.6% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00113 | -59.5% | 0.0675% | 3.5% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | 0.00122 | -50.3% | -0.0612% | -3.2% |  |
| 2021-11-03 | KPTI@2013-11-06 | KPTI | -0.00144 | 37.4% | -0.0538% | -2.8% |  |
| 2015-11-06 | LXU@2004-01-02 | LXU | -0.00118 | -44.0% | 0.0521% | 2.7% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00070 | -69.4% | -0.0482% | -2.5% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | 0.00096 | -49.4% | -0.0476% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.49 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **52,866**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
