# r2_an34_pt_against_price__mkt_rac

As mkt plus the dated route (a) items (rac).

Family AN, catalogue idea AN34; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 14% / 34% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.38 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0082 / 2.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.65 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.58 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | 3.67% |
| daily turnover | 10.9% |
| cost-model cost a year | 9.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / 4.00% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 70% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.91.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.63 |
| residual Sharpe after momentum and reversal | 0.76 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.63 |
| rank IC x 100 | 0.14 | 0.11 |
| IC t-stat | 2.38 | 1.69 |
| P&L t-stat, gross, unsmoothed | 2.65 | 2.05 |
| Sharpe, gross, best-net half-life | 0.82 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.44 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.76** | 0.12 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.82 | 0.76 | 0.12 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.00 | 0.12 | -0.03 | 0.03 | 0.03 | 0.10 | -0.02 | 0.06 | -0.02 | -0.07 | -0.06 | -0.05 | -0.06 | 0.06 | 0.03 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.58 | 0.82 | 3.67% | 1.37% | 10.9% |
| 2 | 0.49 | 0.68 | 2.95% | 0.98% | 7.8% |
| 5 | 0.41 | 0.59 | 2.36% | 0.79% | 6.3% |
| 10 | 0.27 | 0.42 | 1.48% | 0.67% | 5.3% |
| 20 | -0.17 | -0.02 | -0.83% | 0.53% | 4.2% |
| 40 | -0.22 | -0.08 | -1.00% | 0.44% | 3.5% |
| 60 | -0.12 | 0.03 | -0.50% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.13 | 0.09 | 0.08 | 0.11 | 0.11 | 0.07 | 0.08 | 0.09 | 0.08 | 0.06 | 0.06 | 0.04 | -0.01 | 0.01 | 0.01 | 0.04 | 0.06 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.41 | -0.80 | -0.41 | -0.80 | -0.41 | -0.80 |
| 2013 | 0.14 | 0.68 | 0.35 | 0.68 | 0.35 | 0.68 | 0.35 |
| 2014 | 0.09 | 2.38 | 2.17 | 2.38 | 2.17 | 2.38 | 2.17 |
| 2015 | 0.17 | 0.92 | 0.70 | 0.92 | 0.70 | 0.92 | 0.70 |
| 2016 | 0.22 | 0.18 | -0.00 | 0.18 | -0.00 | 0.18 | -0.00 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.15 | -1.08 | -1.32 | -1.08 | -1.32 | -1.08 | -1.32 |
| 2019 | -0.03 | -0.24 | -0.53 | -0.24 | -0.53 | -0.24 | -0.53 |
| 2020 | 0.53 | 2.28 | 1.97 | 2.28 | 1.97 | 2.28 | 1.97 |
| 2021 | 0.25 | 1.46 | 1.20 | 1.46 | 1.20 | 1.46 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: 58% of the gross P&L (14% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 4.92% against 5.21%).
- Against the market: long side 1.25% a year (Sharpe 0.25), short side 4.00% (Sharpe 0.88; positive = its names lagged the market); long share 24%. Raw: long 7.68%, short -2.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.87% | 0.32 | 0.11 |
| mid | 71% | 3.69% | 0.84 | 0.20 |
| high | 13% | 0.65% | 0.16 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZONA@2004-01-02 | RPRX | 0.973% | 18.7% | 41 |
| AERI@2013-10-25 | AERI | -0.581% | -11.1% | 147 |
| AUXL@2004-07-23 | AUXL | 0.460% | 8.8% | 83 |
| FB@2012-05-18 | FB | 0.380% | 7.3% | 343 |
| CLR@2007-05-15 | CLR | 0.336% | 6.5% | 217 |
| EXPE@2005-08-09 | EXPE | -0.293% | -5.6% | 132 |
| WAGE@2012-05-10 | WAGE | 0.265% | 5.1% | 42 |
| HTZ@2006-11-16 | HTZ | 0.263% | 5.0% | 83 |
| NFLX@2004-01-02 | NFLX | -0.242% | -4.6% | 563 |
| TRGP@2010-12-07 | TRGP | 0.205% | 3.9% | 148 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.10580 | 44.9% | 4.7494% | 9.1% |  |
| 2015-04-27 | AERI@2013-10-25 | AERI | -0.18442 | -16.9% | 3.1094% | 6.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.03957 | 74.3% | 2.9408% | 5.6% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | -0.06530 | -40.0% | 2.6095% | 5.0% |  |
| 2014-09-18 | ZONA@2004-01-02 | RPRX | -0.11027 | -21.7% | 2.3887% | 4.6% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.07631 | 30.5% | 2.3298% | 4.5% |  |
| 2015-10-08 | AERI@2013-10-25 | AERI | 0.16955 | -11.6% | -1.9708% | -3.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.02106 | -89.9% | -1.8930% | -3.6% | yes |
| 2015-05-04 | AERI@2013-10-25 | AERI | -0.10426 | 16.5% | -1.7246% | -3.3% |  |
| 2015-10-07 | AERI@2013-10-25 | AERI | 0.13716 | 12.4% | 1.7054% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.15 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **92,269**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
