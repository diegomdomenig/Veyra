# r2_ma25_release_day_return_seasonality__excess

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: the event mean minus the stock's mean e over all of the last 750 sessions, over the event mean's standard error (seasonal part only).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 11% / 34% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.74 |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.91 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.91 |
| residual Sharpe after momentum and reversal | 0.53 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.91 |
| rank IC x 100 | 0.26 | 0.59 |
| IC t-stat | 1.53 | 2.18 |
| P&L t-stat, gross, unsmoothed | 1.85 | 2.99 |
| Sharpe, gross, best-net half-life | -0.15 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.53** | 0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.58 | 0.53 | 0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | 0.07 | 0.13 | -0.14 | 0.12 | 0.03 | -0.01 | -0.07 | 0.09 | 0.01 | 0.08 | 0.04 | 0.04 | -0.01 | 0.08 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.74 | 0.58 | -2.80% | 3.06% | 24.3% |
| 2 | -2.65 | 0.04 | -2.72% | 2.63% | 20.9% |
| 5 | -1.80 | -0.26 | -2.21% | 1.67% | 13.3% |
| 10 | -0.89 | -0.32 | -1.05% | 0.42% | 3.3% |
| 20 | -0.78 | -0.30 | -0.93% | 0.33% | 2.6% |
| 40 | -0.65 | -0.20 | -0.79% | 0.29% | 2.3% |
| 60 | -0.59 | -0.15 | -0.72% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | -0.21 | 0.03 | -0.10 | -0.01 | 0.14 | -0.28 | -0.25 | -0.19 | -0.27 | 0.19 | -0.14 | 0.04 | 0.02 | 0.19 | 0.12 | -0.18 | 0.14 | 0.02 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 0.93 | -6.36 | 0.93 | -6.36 | -0.46 | -0.96 |
| 2013 | -0.44 | -0.59 | -6.52 | -0.59 | -6.52 | -0.63 | -1.17 |
| 2014 | 0.57 | 0.04 | -6.21 | 0.04 | -6.21 | -0.57 | -1.03 |
| 2015 | 0.28 | 0.33 | -4.17 | 0.33 | -4.17 | -2.10 | -2.49 |
| 2016 | -0.28 | -0.79 | -6.00 | -0.79 | -6.00 | 0.57 | 0.20 |
| 2017 | 0.63 | 1.37 | -4.64 | 1.37 | -4.64 | -0.39 | -0.84 |
| 2018 | -0.58 | -1.37 | -7.09 | -1.37 | -7.09 | -0.50 | -0.98 |
| 2019 | 0.38 | 1.80 | -4.73 | 1.80 | -4.73 | 1.36 | 0.90 |
| 2020 | 2.02 | 2.81 | -1.43 | 2.81 | -1.43 | 0.57 | 0.16 |
| 2021 | -0.06 | -0.04 | -3.78 | -0.04 | -3.78 | 0.15 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 0.29% against 0.29%).
- Against the market: long side 0.09% a year (Sharpe 0.27), short side 0.20% (Sharpe 0.60; positive = its names lagged the market); long share 31%. Raw: long 2.17%, short -1.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.05% | 0.18 | 0.04 |
| mid | 29% | 0.08% | 0.31 | 0.04 |
| high | 52% | 0.15% | 0.68 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TUP@2004-01-02 | TUP | 0.017% | 5.8% | 293 |
| IRBT@2005-11-09 | IRBT | 0.017% | 5.8% | 310 |
| PCG@2004-01-02 | PCG | 0.014% | 4.7% | 310 |
| FOSL@2004-01-02 | FOSL | -0.013% | -4.6% | 253 |
| SEE@2004-01-02 | SEE | 0.012% | 4.1% | 310 |
| YELL@2004-01-02 | YRCW | 0.012% | 4.1% | 169 |
| TGI@2004-01-02 | TGI | 0.011% | 3.8% | 310 |
| DCPH@2017-09-28 | DCPH | 0.011% | 3.7% | 47 |
| MNTA@2004-06-22 |  | 0.010% | 3.6% | 272 |
| CTCT@2007-10-03 |  | 0.010% | 3.4% | 130 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00150 | 52.9% | 0.0792% | 2.7% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00104 | -75.5% | 0.0784% | 2.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00083 | 87.7% | -0.0728% | -2.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00069 | 96.0% | -0.0661% | -2.3% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00091 | -64.9% | 0.0591% | 2.0% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00103 | 57.4% | -0.0590% | -2.0% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00109 | 50.6% | -0.0551% | -1.9% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.00087 | 55.3% | -0.0481% | -1.7% |  |
| 2018-08-01 | DBD@2004-01-02 | DBD | -0.00125 | -37.9% | 0.0475% | 1.6% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.00096 | -48.0% | 0.0462% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.55 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **53,916**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
