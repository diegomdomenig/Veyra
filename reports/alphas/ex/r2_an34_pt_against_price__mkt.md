# r2_an34_pt_against_price__mkt

As main, neutralised to market + style instead of industry + style (a thin event book loses names alone in their industry).

Family AN, catalogue idea AN34; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 14% / 40% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 3.01 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0104 / 2.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.80 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.65 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 4.01% |
| daily turnover | 9.8% |
| cost-model cost a year | 8.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.82% / 3.61% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 62% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.91.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.70 |
| residual Sharpe after momentum and reversal | 0.81 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.70 |
| rank IC x 100 | 0.18 | 0.17 |
| IC t-stat | 3.01 | 2.55 |
| P&L t-stat, gross, unsmoothed | 2.80 | 2.26 |
| Sharpe, gross, best-net half-life | 0.87 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 | 0.52 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.81** | 0.11 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.87 | 0.81 | 0.11 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.01 | 0.12 | -0.04 | 0.03 | 0.04 | 0.10 | -0.02 | 0.06 | -0.02 | -0.07 | -0.05 | -0.05 | -0.06 | 0.06 | 0.03 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.65 | 0.87 | 4.01% | 1.24% | 9.8% |
| 2 | 0.53 | 0.70 | 3.09% | 0.87% | 6.9% |
| 5 | 0.48 | 0.64 | 2.63% | 0.71% | 5.6% |
| 10 | 0.21 | 0.35 | 1.08% | 0.60% | 4.8% |
| 20 | -0.30 | -0.16 | -1.39% | 0.48% | 3.8% |
| 40 | -0.39 | -0.26 | -1.73% | 0.41% | 3.2% |
| 60 | -0.31 | -0.16 | -1.22% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.18 | 0.12 | 0.13 | 0.16 | 0.14 | 0.10 | 0.12 | 0.15 | 0.12 | 0.10 | 0.11 | 0.09 | 0.04 | 0.04 | 0.04 | 0.05 | 0.09 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.39 | 0.19 | 0.39 | 0.19 | 0.39 | 0.19 |
| 2013 | 0.14 | 0.54 | 0.21 | 0.54 | 0.21 | 0.54 | 0.21 |
| 2014 | 0.09 | 2.38 | 2.17 | 2.38 | 2.17 | 2.38 | 2.17 |
| 2015 | 0.17 | 0.81 | 0.61 | 0.81 | 0.61 | 0.81 | 0.61 |
| 2016 | 0.22 | 0.18 | -0.00 | 0.18 | -0.00 | 0.18 | -0.00 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.09 | -1.16 | -1.38 | -1.16 | -1.38 | -1.16 | -1.38 |
| 2019 | -0.04 | -0.25 | -0.53 | -0.25 | -0.53 | -0.25 | -0.53 |
| 2020 | 0.54 | 2.34 | 2.03 | 2.34 | 2.03 | 2.34 | 2.03 |
| 2021 | 0.26 | 1.45 | 1.19 | 1.45 | 1.19 | 1.45 | 1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 50% of the gross P&L (14% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 5.14% against 5.41%).
- Against the market: long side 1.82% a year (Sharpe 0.37), short side 3.61% (Sharpe 0.82; positive = its names lagged the market); long share 34%. Raw: long 8.25%, short -2.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.87% | 0.34 | 0.09 |
| mid | 72% | 3.88% | 0.90 | 0.18 |
| high | 12% | 0.66% | 0.17 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZONA@2004-01-02 | RPRX | 0.973% | 18.0% | 41 |
| AERI@2013-10-25 | AERI | -0.640% | -11.8% | 145 |
| AUXL@2004-07-23 | AUXL | 0.461% | 8.5% | 41 |
| FB@2012-05-18 | FB | 0.360% | 6.6% | 335 |
| CLR@2007-05-15 | CLR | 0.303% | 5.6% | 175 |
| WAGE@2012-05-10 | WAGE | 0.273% | 5.0% | 42 |
| EXPE@2005-08-09 | EXPE | -0.272% | -5.0% | 126 |
| HTZ@2006-11-16 | HTZ | 0.262% | 4.9% | 83 |
| FANG@2012-10-12 | FANG | 0.213% | 3.9% | 379 |
| TRGP@2010-12-07 | TRGP | 0.204% | 3.8% | 148 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.10580 | 44.9% | 4.7494% | 8.8% |  |
| 2015-04-27 | AERI@2013-10-25 | AERI | -0.18442 | -16.9% | 3.1094% | 5.8% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.03957 | 74.3% | 2.9408% | 5.4% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | -0.06530 | -40.0% | 2.6095% | 4.8% |  |
| 2014-09-18 | ZONA@2004-01-02 | RPRX | -0.11027 | -21.7% | 2.3887% | 4.4% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.07631 | 30.5% | 2.3298% | 4.3% |  |
| 2015-10-08 | AERI@2013-10-25 | AERI | 0.16955 | -11.6% | -1.9708% | -3.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.02106 | -89.9% | -1.8930% | -3.5% | yes |
| 2015-05-04 | AERI@2013-10-25 | AERI | -0.10426 | 16.5% | -1.7246% | -3.2% |  |
| 2015-10-07 | AERI@2013-10-25 | AERI | 0.13716 | 12.4% | 1.7054% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.17 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **92,045**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
