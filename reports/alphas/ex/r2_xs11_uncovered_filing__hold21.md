# r2_xs11_uncovered_filing__hold21

As main, held flat for 21 sessions.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 13% / -22% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.47 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.43 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.53 | 0.42 |
| residual Sharpe after momentum and reversal | 0.71 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.45 |
| rank IC x 100 | 0.07 | 0.08 |
| IC t-stat | 1.47 | 1.77 |
| P&L t-stat, gross, unsmoothed | 1.51 | 1.27 |
| Sharpe, gross, best-net half-life | 0.26 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.71** | -0.00 | -0.15 | 0.04 |
| unsmoothed (h0) | 0.53 | 0.71 | -0.00 | -0.15 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | -0.01 | 0.05 | 0.00 | -0.08 | 0.27 | 0.02 | 0.06 | 0.15 | -0.10 | -0.08 | -0.06 | -0.07 | 0.11 | 0.11 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.53 | -1.38% | 2.53% | 20.0% |
| 2 | -0.34 | 0.46 | -0.83% | 1.73% | 13.7% |
| 5 | -0.31 | 0.42 | -0.69% | 1.37% | 10.8% |
| 10 | -0.26 | 0.40 | -0.52% | 1.05% | 8.3% |
| 20 | -0.23 | 0.35 | -0.40% | 0.75% | 5.9% |
| 40 | -0.24 | 0.27 | -0.37% | 0.54% | 4.3% |
| 60 | -0.22 | 0.26 | -0.33% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.09 | 0.07 | 0.07 | 0.09 | 0.07 | 0.06 | 0.06 | 0.04 | 0.02 | 0.02 | 0.05 | 0.05 | 0.03 | 0.02 | 0.01 | 0.02 | 0.00 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | -0.16 | -1.43 | -0.16 | -1.43 | 0.32 | -0.23 |
| 2013 | 0.07 | 1.31 | -0.07 | 1.31 | -0.07 | 0.38 | -0.25 |
| 2014 | -0.02 | 1.06 | -0.26 | 1.06 | -0.26 | -0.38 | -0.87 |
| 2015 | 0.28 | 1.85 | 0.83 | 1.85 | 0.83 | 1.33 | 0.86 |
| 2016 | 0.14 | 1.00 | -0.15 | 1.00 | -0.15 | -0.54 | -1.03 |
| 2017 | -0.06 | -0.67 | -1.72 | -0.67 | -1.72 | 0.81 | 0.30 |
| 2018 | 0.06 | -0.57 | -1.73 | -0.57 | -1.73 | 0.60 | 0.08 |
| 2019 | 0.16 | 0.67 | -0.35 | 0.67 | -0.35 | 0.02 | -0.46 |
| 2020 | 0.00 | 1.05 | 0.31 | 1.05 | 0.31 | 0.22 | -0.19 |
| 2021 | 0.09 | -0.31 | -1.23 | -0.31 | -1.23 | -0.00 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 8% of the gross P&L (13% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.52% against 1.40%).
- Against the market: long side -0.36% a year (Sharpe -0.18), short side 1.72% (Sharpe 0.83; positive = its names lagged the market); long share -26%. Raw: long 7.50%, short -6.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.75% | 0.39 | 0.35 |
| mid | 35% | 0.49% | 0.28 | 0.35 |
| high | 11% | 0.16% | 0.12 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.146% | -10.4% | 101 |
| NABI@2004-01-02 | VXRT | -0.145% | -10.4% | 130 |
| AAVL@2014-07-31 | ADVM | -0.129% | -9.2% | 285 |
| CDIS@2004-01-02 | HLX | 0.116% | 8.3% | 690 |
| BXC@2004-12-14 | BXC | 0.104% | 7.4% | 59 |
| TMSTw@2014-06-19 | TMST | -0.102% | -7.3% | 209 |
| ZGNX@2010-11-23 | ZGNX | -0.096% | -6.9% | 305 |
| PENN@2004-01-02 | PENN | 0.095% | 6.8% | 567 |
| FOSL@2004-01-02 | FOSL | -0.091% | -6.5% | 333 |
| NVAX@2004-01-02 | NVAX | 0.083% | 5.9% | 145 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00724 | 172.2% | -1.2462% | -8.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00971 | 87.7% | -0.8517% | -6.1% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.01357 | -57.8% | -0.7843% | -5.6% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.01364 | 50.6% | -0.6897% | -4.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00544 | 112.4% | 0.6117% | 4.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00675 | 84.4% | 0.5695% | 4.1% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | 0.00856 | 59.0% | 0.5052% | 3.6% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.00926 | -53.5% | -0.4955% | -3.6% |  |
| 2015-01-13 | ASPS@2009-08-10 | ASPS | -0.01236 | -38.8% | 0.4795% | 3.4% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00558 | 81.4% | 0.4538% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.17 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **15,794**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
