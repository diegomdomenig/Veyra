# r2_ma25_release_day_return_seasonality__skip1

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: leaving out the most recent event of the kind.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 11% / 33% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.88 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 2.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.67 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.83 |
| residual Sharpe after momentum and reversal | 0.48 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.83 |
| rank IC x 100 | 0.39 | 0.75 |
| IC t-stat | 2.30 | 2.92 |
| P&L t-stat, gross, unsmoothed | 1.80 | 2.82 |
| Sharpe, gross, best-net half-life | 0.11 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.48** | 0.01 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.55 | 0.48 | 0.01 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | 0.20 | 0.15 | -0.14 | 0.13 | 0.40 | -0.02 | 0.34 | 0.08 | -0.25 | -0.22 | -0.17 | -0.22 | 0.23 | 0.30 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.67 | 0.55 | -2.81% | 3.06% | 24.3% |
| 2 | -2.44 | 0.17 | -2.58% | 2.62% | 20.8% |
| 5 | -1.56 | -0.16 | -2.09% | 1.66% | 13.2% |
| 10 | -0.48 | -0.02 | -0.69% | 0.41% | 3.3% |
| 20 | -0.38 | 0.01 | -0.55% | 0.32% | 2.6% |
| 40 | -0.29 | 0.07 | -0.44% | 0.29% | 2.3% |
| 60 | -0.25 | 0.11 | -0.37% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | -0.15 | 0.17 | 0.09 | 0.15 | 0.23 | -0.29 | -0.06 | -0.15 | -0.18 | 0.37 | -0.09 | 0.16 | 0.09 | 0.37 | 0.23 | -0.15 | 0.11 | 0.12 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.58 | -6.23 | 0.58 | -6.23 | 0.03 | -0.39 |
| 2013 | -0.10 | -0.24 | -6.68 | -0.24 | -6.68 | -1.15 | -1.64 |
| 2014 | 0.57 | -0.06 | -6.29 | -0.06 | -6.29 | -0.57 | -1.04 |
| 2015 | 0.94 | 1.05 | -3.97 | 1.05 | -3.97 | -1.33 | -1.83 |
| 2016 | -0.12 | -0.68 | -5.81 | -0.68 | -5.81 | -0.27 | -0.70 |
| 2017 | 1.02 | 1.93 | -4.10 | 1.93 | -4.10 | 0.46 | -0.01 |
| 2018 | -0.20 | -0.96 | -6.25 | -0.96 | -6.25 | -0.21 | -0.62 |
| 2019 | 0.45 | 1.46 | -4.54 | 1.46 | -4.54 | 1.49 | 1.14 |
| 2020 | 1.74 | 2.35 | -1.95 | 2.35 | -1.95 | 1.28 | 1.02 |
| 2021 | -0.29 | -0.49 | -3.97 | -0.49 | -3.97 | -0.35 | -0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: -6% of the gross P&L (11% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.28% against 0.28%).
- Against the market: long side 0.08% a year (Sharpe 0.24), short side 0.20% (Sharpe 0.56; positive = its names lagged the market); long share 28%. Raw: long 2.16%, short -1.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.08% | 0.26 | 0.04 |
| mid | 26% | 0.07% | 0.27 | 0.04 |
| high | 46% | 0.13% | 0.56 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TUP@2004-01-02 | TUP | 0.016% | 5.8% | 293 |
| FOSL@2004-01-02 | FOSL | -0.016% | -5.5% | 253 |
| IRBT@2005-11-09 | IRBT | 0.015% | 5.3% | 310 |
| YELL@2004-01-02 | YRCW | 0.013% | 4.5% | 169 |
| PCG@2004-01-02 | PCG | 0.012% | 4.2% | 310 |
| DCPH@2017-09-28 | DCPH | 0.012% | 4.1% | 44 |
| SEE@2004-01-02 | SEE | 0.011% | 3.9% | 310 |
| GCO@2004-01-02 | GCO | 0.010% | 3.7% | 310 |
| CTCT@2007-10-03 |  | 0.010% | 3.6% | 130 |
| LEN@2004-01-02 | LEN | 0.010% | 3.4% | 310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00108 | 87.7% | -0.0948% | -3.3% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00116 | -75.5% | 0.0880% | 3.1% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00146 | 52.9% | 0.0771% | 2.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00074 | 96.0% | -0.0707% | -2.5% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00113 | 57.4% | -0.0651% | -2.3% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00093 | -64.9% | 0.0607% | 2.1% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00117 | 50.6% | -0.0590% | -2.1% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.00114 | -48.0% | 0.0549% | 1.9% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.00091 | 55.3% | -0.0505% | -1.8% |  |
| 2018-08-01 | DBD@2004-01-02 | DBD | -0.00132 | -37.9% | 0.0501% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.65 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **53,006**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
