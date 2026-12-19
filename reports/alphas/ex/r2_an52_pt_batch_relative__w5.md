# r2_an52_pt_batch_relative__w5

As main with rolling batches: the broker's target changes in the same 2-digit SIC known in the last 5 sessions (through k), at least 4.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.50 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 30% / 46% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.08 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0085 / 2.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.96% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 1.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 63% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.50 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.27 |
| residual Sharpe after momentum and reversal | 0.50 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.55 |
| rank IC x 100 | 0.21 | 0.15 |
| IC t-stat | 3.08 | 1.79 |
| P&L t-stat, gross, unsmoothed | 0.74 | 0.83 |
| Sharpe, gross, best-net half-life | 0.60 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.50** | 0.49 | -0.04 | 0.27 |
| unsmoothed (h0) | 0.24 | 0.18 | 0.35 | -0.09 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | 0.09 | 0.02 | -0.02 | -0.06 | 0.49 | 0.01 | 0.22 | 0.12 | -0.26 | -0.21 | -0.22 | -0.14 | 0.18 | 0.29 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.24 | -0.28% | 1.13% | 9.0% |
| 2 | 0.00 | 0.24 | 0.00% | 0.82% | 6.5% |
| 5 | 0.10 | 0.30 | 0.41% | 0.66% | 5.3% |
| 10 | 0.17 | 0.35 | 0.70% | 0.54% | 4.3% |
| 20 | 0.19 | 0.34 | 0.74% | 0.44% | 3.5% |
| 40 | 0.31 | 0.46 | 1.29% | 0.39% | 3.1% |
| 60 | 0.46 | 0.60 | 1.96% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.19 | 0.21 | 0.21 | 0.20 | 0.17 | 0.16 | 0.14 | 0.14 | 0.11 | 0.11 | 0.08 | 0.08 | 0.10 | 0.11 | 0.13 | 0.12 | 0.10 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | -0.46 | -0.70 | -0.61 | -1.17 | -0.46 | -0.70 |
| 2013 | 0.19 | 1.35 | 1.07 | -0.68 | -1.16 | 1.35 | 1.07 |
| 2014 | 0.53 | 0.80 | 0.68 | 1.51 | 1.34 | 0.80 | 0.68 |
| 2015 | 0.58 | 1.58 | 1.49 | 0.63 | 0.57 | 1.58 | 1.49 |
| 2016 | -0.28 | 0.35 | 0.20 | 0.16 | -0.07 | 0.35 | 0.20 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.08 | 0.69 | 0.51 | -0.16 | -0.55 | 0.69 | 0.51 |
| 2019 | 0.10 | -0.17 | -0.33 | -0.09 | -0.45 | -0.17 | -0.33 |
| 2020 | 0.28 | 0.30 | 0.15 | 0.69 | 0.30 | 0.30 | 0.15 |
| 2021 | 0.41 | 1.18 | 1.02 | -0.00 | -0.50 | 1.18 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: 42% of the gross P&L (30% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 2.71% against 2.55%).
- Against the market: long side 1.24% a year (Sharpe 0.23), short side 1.31% (Sharpe 0.23; positive = its names lagged the market); long share 49%. Raw: long 7.96%, short -5.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.88% | 0.35 | 0.07 |
| mid | 27% | 0.69% | 0.23 | 0.19 |
| high | 38% | 0.98% | 0.31 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOG@2008-03-26 | NOG | -0.467% | -18.3% | 855 |
| BCEI@2011-12-15 |  | 0.446% | 17.5% | 867 |
| SYRG@2011-07-27 | SYRG | 0.378% | 14.8% | 193 |
| BBG@2004-12-10 | BBG | 0.343% | 13.5% | 810 |
| TSO@2004-01-02 |  | 0.276% | 10.8% | 970 |
| KOG@2006-06-21 |  | 0.250% | 9.8% | 602 |
| HOC@2004-01-02 | HFC | -0.248% | -9.7% | 1766 |
| ESPR@2013-06-26 | ESPR | -0.245% | -9.6% | 1068 |
| NOW@2012-06-29 | NOW | 0.227% | 8.9% | 1078 |
| OPHT@2013-09-25 | OPHT | 0.208% | 8.2% | 162 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.14274 | -18.5% | -2.6437% | -10.4% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.17609 | 14.8% | 2.5993% | 10.2% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.16178 | 14.7% | 2.3786% | 9.3% |  |
| 2014-11-28 | BBG@2004-12-10 | BBG | -0.09015 | -24.1% | 2.1692% | 8.5% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.17847 | -11.6% | -2.0668% | -8.1% |  |
| 2014-12-16 | SYRG@2011-07-27 | SYRG | 0.17415 | 11.8% | 2.0558% | 8.1% |  |
| 2014-11-28 | NOG@2008-03-26 | NOG | 0.10027 | -19.4% | -1.9440% | -7.6% |  |
| 2014-11-28 | PETD@2004-01-02 | PDCE | -0.07505 | -23.4% | 1.7569% | 6.9% |  |
| 2014-12-19 | SYRG@2011-07-27 | SYRG | 0.18035 | 8.5% | 1.5390% | 6.0% |  |
| 2014-12-17 | BBG@2004-12-10 | BBG | -0.07733 | 19.1% | -1.4782% | -5.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 13% of the gross P&L (23% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.16% against 1.01%).
- Against the market: long side 0.22% a year (Sharpe 0.04), short side 0.78% (Sharpe 0.14; positive = its names lagged the market); long share 22%. Raw: long 6.57%, short -5.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.38% | 0.14 | 0.06 |
| mid | -16% | -0.16% | -0.05 | 0.15 |
| high | 78% | 0.79% | 0.26 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOG@2008-03-26 | NOG | -0.666% | -65.7% | 189 |
| BBG@2004-12-10 | BBG | 0.479% | 47.2% | 293 |
| SYRG@2011-07-27 | SYRG | 0.426% | 42.0% | 71 |
| LEAP@2005-06-29 | LEAP | -0.330% | -32.6% | 177 |
| REXX@2007-07-25 | REXX | -0.239% | -23.6% | 125 |
| KOG@2006-06-21 |  | 0.239% | 23.6% | 84 |
| TWTR@2013-11-07 | TWTR | 0.233% | 23.0% | 575 |
| BCEI@2011-12-15 |  | 0.213% | 21.0% | 457 |
| ABMD@2004-01-02 | ABMD | 0.210% | 20.7% | 527 |
| PETD@2004-01-02 | PDCE | 0.201% | 19.9% | 660 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.15688 | -18.5% | -2.9056% | -28.7% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.19520 | 14.7% | 2.8700% | 28.4% |  |
| 2014-11-28 | BBG@2004-12-10 | BBG | -0.10580 | -24.1% | 2.5458% | 25.2% |  |
| 2014-12-09 | PVA@2004-01-02 | PVA | -0.17391 | 14.4% | -2.5015% | -24.7% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.16003 | 14.8% | 2.3622% | 23.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01881 | 112.4% | -2.1140% | -20.9% |  |
| 2014-11-28 | PETD@2004-01-02 | PDCE | -0.08947 | -23.4% | 2.0944% | 20.7% |  |
| 2014-11-28 | NOG@2008-03-26 | NOG | 0.10647 | -19.4% | -2.0643% | -20.4% |  |
| 2014-12-19 | PVA@2004-01-02 | PVA | -0.10069 | 19.2% | -1.9285% | -19.1% |  |
| 2014-12-16 | SYRG@2011-07-27 | SYRG | 0.16252 | 11.8% | 1.9184% | 19.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.29 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **93,025**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
