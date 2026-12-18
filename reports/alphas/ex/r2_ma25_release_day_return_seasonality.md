# r2_ma25_release_day_return_seasonality

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: t-statistic of the mean event-session residual e over the last 24 events of each kind within 750 sessions (at least 16), kinds averaged when they coincide, hold 1 (the catalogue's main).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 11% / 35% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.59 |
| IC t-stat (Newey-West, 10 lags) | 1.78 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.56 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.77 |
| residual Sharpe after momentum and reversal | 0.44 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.78 |
| rank IC x 100 | 0.34 | 0.67 |
| IC t-stat | 1.78 | 2.44 |
| P&L t-stat, gross, unsmoothed | 1.65 | 2.60 |
| Sharpe, gross, best-net half-life | 0.12 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.44** | 0.01 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.51 | 0.44 | 0.01 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | 0.20 | 0.15 | -0.14 | 0.13 | 0.43 | -0.02 | 0.34 | 0.09 | -0.25 | -0.23 | -0.18 | -0.22 | 0.23 | 0.32 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.56 | 0.51 | -2.82% | 3.06% | 24.3% |
| 2 | -2.28 | 0.24 | -2.50% | 2.62% | 20.8% |
| 5 | -1.39 | -0.03 | -1.93% | 1.66% | 13.2% |
| 10 | -0.47 | -0.02 | -0.68% | 0.41% | 3.3% |
| 20 | -0.37 | 0.02 | -0.55% | 0.32% | 2.6% |
| 40 | -0.28 | 0.08 | -0.42% | 0.29% | 2.3% |
| 60 | -0.23 | 0.12 | -0.35% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | -0.13 | 0.17 | 0.16 | 0.16 | 0.22 | -0.22 | -0.01 | -0.18 | -0.08 | 0.37 | 0.01 | 0.14 | 0.06 | 0.52 | 0.16 | -0.12 | 0.12 | 0.14 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.09 | -6.44 | 0.09 | -6.44 | 0.05 | -0.37 |
| 2013 | -0.57 | -0.81 | -6.56 | -0.81 | -6.56 | -1.08 | -1.56 |
| 2014 | 0.74 | 0.02 | -5.97 | 0.02 | -5.97 | -0.64 | -1.11 |
| 2015 | 0.78 | 0.75 | -3.94 | 0.75 | -3.94 | -1.25 | -1.74 |
| 2016 | -0.37 | -0.94 | -5.94 | -0.94 | -5.94 | -0.39 | -0.82 |
| 2017 | 1.10 | 1.87 | -4.16 | 1.87 | -4.16 | 0.49 | 0.03 |
| 2018 | -0.28 | -0.93 | -6.25 | -0.93 | -6.25 | -0.14 | -0.54 |
| 2019 | 0.41 | 1.62 | -4.35 | 1.62 | -4.35 | 1.32 | 0.98 |
| 2020 | 2.16 | 2.66 | -1.15 | 2.66 | -1.15 | 1.27 | 1.02 |
| 2021 | -0.32 | -0.57 | -4.13 | -0.57 | -4.13 | -0.24 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 16% of the gross P&L (11% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.27% against 0.27%).
- Against the market: long side 0.09% a year (Sharpe 0.26), short side 0.18% (Sharpe 0.51; positive = its names lagged the market); long share 32%. Raw: long 2.17%, short -1.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.04% | 0.15 | 0.04 |
| mid | 35% | 0.10% | 0.34 | 0.04 |
| high | 49% | 0.13% | 0.55 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TUP@2004-01-02 | TUP | 0.017% | 6.2% | 293 |
| IRBT@2005-11-09 | IRBT | 0.017% | 6.1% | 310 |
| FOSL@2004-01-02 | FOSL | -0.014% | -5.0% | 253 |
| PCG@2004-01-02 | PCG | 0.012% | 4.3% | 310 |
| SEE@2004-01-02 | SEE | 0.012% | 4.2% | 310 |
| CLR@2007-05-15 | CLR | 0.011% | 4.1% | 310 |
| YELL@2004-01-02 | YRCW | 0.011% | 4.1% | 169 |
| DCPH@2017-09-28 | DCPH | 0.011% | 3.9% | 47 |
| LEN@2004-01-02 | LEN | 0.010% | 3.7% | 310 |
| CTCT@2007-10-03 |  | 0.010% | 3.7% | 130 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00091 | 87.7% | -0.0799% | -2.9% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00104 | -75.5% | 0.0782% | 2.9% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00147 | 52.9% | 0.0778% | 2.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00074 | 96.0% | -0.0712% | -2.6% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00100 | -64.9% | 0.0652% | 2.4% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00110 | 57.4% | -0.0629% | -2.3% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.00095 | 55.3% | -0.0527% | -1.9% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00101 | 50.6% | -0.0512% | -1.9% |  |
| 2018-08-01 | DBD@2004-01-02 | DBD | -0.00134 | -37.9% | 0.0508% | 1.9% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.00101 | -48.0% | 0.0487% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.67 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **51,970**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
