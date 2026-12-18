# r2_ma25_release_day_return_seasonality__n36

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: the last 36 events of each kind within 750 sessions (at least 16; FOMC: the 22-24 meetings that fit).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 11% / 32% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.76 |
| IC t-stat (Newey-West, 10 lags) | 2.14 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 2.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.64 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.88 |
| residual Sharpe after momentum and reversal | 0.53 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.88 |
| rank IC x 100 | 0.37 | 0.75 |
| IC t-stat | 2.14 | 3.01 |
| P&L t-stat, gross, unsmoothed | 2.02 | 3.08 |
| Sharpe, gross, best-net half-life | 0.14 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.53** | 0.01 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.60 | 0.53 | 0.01 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.09 | 0.17 | 0.15 | -0.14 | 0.10 | 0.39 | -0.01 | 0.32 | 0.08 | -0.23 | -0.20 | -0.15 | -0.20 | 0.20 | 0.26 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.64 | 0.60 | -2.78% | 3.06% | 24.3% |
| 2 | -2.35 | 0.22 | -2.52% | 2.62% | 20.8% |
| 5 | -1.44 | -0.04 | -1.94% | 1.66% | 13.1% |
| 10 | -0.39 | 0.06 | -0.57% | 0.40% | 3.2% |
| 20 | -0.32 | 0.07 | -0.46% | 0.31% | 2.5% |
| 40 | -0.25 | 0.11 | -0.36% | 0.28% | 2.2% |
| 60 | -0.22 | 0.14 | -0.31% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | -0.17 | 0.17 | 0.11 | 0.19 | 0.20 | -0.24 | -0.06 | -0.12 | -0.02 | 0.37 | -0.05 | 0.17 | 0.03 | 0.47 | 0.13 | -0.12 | 0.11 | 0.15 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | -0.07 | -6.82 | -0.07 | -6.82 | 0.39 | -0.04 |
| 2013 | -0.52 | -1.04 | -6.87 | -1.04 | -6.87 | -1.24 | -1.74 |
| 2014 | 0.35 | -0.41 | -6.35 | -0.41 | -6.35 | -0.22 | -0.68 |
| 2015 | 0.47 | 0.45 | -4.03 | 0.45 | -4.03 | -1.76 | -2.25 |
| 2016 | 0.20 | -0.12 | -5.95 | -0.12 | -5.95 | -0.00 | -0.43 |
| 2017 | 1.08 | 2.21 | -4.27 | 2.21 | -4.27 | 0.19 | -0.30 |
| 2018 | 0.02 | 0.14 | -6.24 | 0.14 | -6.24 | -0.40 | -0.81 |
| 2019 | 0.59 | 1.79 | -4.47 | 1.79 | -4.47 | 1.65 | 1.28 |
| 2020 | 2.13 | 2.35 | -1.60 | 2.35 | -1.60 | 1.35 | 1.10 |
| 2021 | -0.31 | -0.38 | -3.94 | -0.38 | -3.94 | -0.35 | -0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: 11% of the gross P&L (11% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.30% against 0.31%).
- Against the market: long side 0.10% a year (Sharpe 0.33), short side 0.20% (Sharpe 0.56; positive = its names lagged the market); long share 33%. Raw: long 2.19%, short -1.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.06% | 0.21 | 0.04 |
| mid | 30% | 0.09% | 0.34 | 0.04 |
| high | 51% | 0.16% | 0.65 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TUP@2004-01-02 | TUP | 0.015% | 5.0% | 293 |
| IRBT@2005-11-09 | IRBT | 0.015% | 4.8% | 310 |
| TGI@2004-01-02 | TGI | 0.013% | 4.2% | 310 |
| PCG@2004-01-02 | PCG | 0.012% | 3.9% | 310 |
| SEE@2004-01-02 | SEE | 0.012% | 3.8% | 310 |
| FOSL@2004-01-02 | FOSL | -0.011% | -3.6% | 253 |
| MNTA@2004-06-22 |  | 0.011% | 3.6% | 272 |
| DDS@2004-01-02 | DDS | 0.011% | 3.5% | 310 |
| ITT@2004-01-02 | ITT | 0.011% | 3.4% | 310 |
| CTCT@2007-10-03 |  | 0.010% | 3.4% | 130 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00081 | 96.0% | -0.0779% | -2.5% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00147 | 52.9% | 0.0778% | 2.5% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00087 | -75.5% | 0.0658% | 2.1% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00100 | -64.9% | 0.0652% | 2.1% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00099 | 57.4% | -0.0569% | -1.9% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.00109 | -48.0% | 0.0522% | 1.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00059 | 87.7% | -0.0519% | -1.7% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.00093 | 55.3% | -0.0512% | -1.7% |  |
| 2018-08-01 | DBD@2004-01-02 | DBD | -0.00134 | -37.9% | 0.0508% | 1.7% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00099 | 50.6% | -0.0502% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.44 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **54,812**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
