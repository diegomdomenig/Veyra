# r2_fc6_sue_streak__l2

The main score where the run is 2 or longer (names outside at 0).

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -155% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 2.26 |
| IC t-stat (Newey-West, 10 lags) | 6.89 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0082 / 7.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / -0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.30 |
| residual Sharpe after momentum and reversal | 0.29 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.36 |
| rank IC x 100 | 0.56 | 0.67 |
| IC t-stat | 6.89 | 6.68 |
| P&L t-stat, gross, unsmoothed | 1.54 | 0.92 |
| Sharpe, gross, best-net half-life | 0.47 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.10 |
| best-net half-life | 0 | 0 |
| style R² | 0.49 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.29** | 0.33 | -0.00 | 0.46 |
| unsmoothed (h0) | 0.47 | 0.29 | 0.33 | -0.00 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.20 | -0.05 | 0.03 | -0.02 | -0.11 | 0.59 | -0.02 | 0.18 | 0.22 | -0.19 | -0.24 | 0.03 | -0.11 | 0.28 | 0.49 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.47 | -0.18% | 0.96% | 7.6% |
| 2 | -0.09 | 0.33 | -0.20% | 0.65% | 5.2% |
| 5 | -0.10 | 0.26 | -0.22% | 0.51% | 4.0% |
| 10 | -0.11 | 0.21 | -0.23% | 0.42% | 3.3% |
| 20 | -0.12 | 0.18 | -0.25% | 0.36% | 2.8% |
| 40 | -0.12 | 0.17 | -0.24% | 0.31% | 2.5% |
| 60 | -0.09 | 0.20 | -0.17% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.52 | 0.50 | 0.48 | 0.46 | 0.47 | 0.45 | 0.45 | 0.44 | 0.42 | 0.42 | 0.42 | 0.43 | 0.41 | 0.41 | 0.40 | 0.40 | 0.39 | 0.39 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.66 | 0.74 | -0.02 | 0.74 | -0.02 | 0.74 | -0.02 |
| 2013 | 0.36 | -0.40 | -1.29 | -0.40 | -1.29 | -0.40 | -1.29 |
| 2014 | 0.55 | 1.35 | 0.40 | 1.35 | 0.40 | 1.35 | 0.40 |
| 2015 | 1.14 | 1.65 | 1.08 | 1.65 | 1.08 | 1.65 | 1.08 |
| 2016 | 0.42 | -0.38 | -0.95 | -0.38 | -0.95 | -0.38 | -0.95 |
| 2017 | 1.09 | 1.90 | 1.23 | 1.90 | 1.23 | 1.90 | 1.23 |
| 2018 | 0.39 | 0.69 | -0.09 | 0.69 | -0.09 | 0.69 | -0.09 |
| 2019 | -0.05 | -1.32 | -1.97 | -1.32 | -1.97 | -1.32 | -1.97 |
| 2020 | 0.11 | -0.89 | -1.19 | -0.89 | -1.19 | -0.89 | -1.19 |
| 2021 | 0.94 | 2.99 | 2.48 | 2.99 | 2.48 | 2.99 | 2.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: -155% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.08% against 1.03%).
- Against the market: long side 1.23% a year (Sharpe 0.86), short side -0.21% (Sharpe -0.17; positive = its names lagged the market); long share 121%. Raw: long 9.10%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.35% | 0.33 | 0.30 |
| mid | 49% | 0.50% | 0.48 | 0.34 |
| high | 17% | 0.17% | 0.14 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | -0.071% | -6.9% | 1113 |
| AA@2016-11-01 | AA | 0.056% | 5.4% | 712 |
| NVAX@2004-01-02 | NVAX | -0.055% | -5.4% | 543 |
| PAYC@2014-04-15 | PAYC | 0.052% | 5.1% | 1465 |
| OSTK@2004-01-02 | OSTK | 0.050% | 4.9% | 1428 |
| PANW@2012-07-20 | PANW | -0.042% | -4.1% | 1570 |
| TWLO@2016-06-23 | TWLO | -0.041% | -4.0% | 868 |
| WTW@2004-01-02 | WW | 0.041% | 4.0% | 1563 |
| FLXN@2014-02-12 | FLXN | 0.041% | 4.0% | 893 |
| IDXX@2004-01-02 | IDXX | 0.041% | 4.0% | 2024 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00274 | 92.5% | 0.2531% | 2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00143 | 151.2% | -0.2159% | -2.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00192 | 112.2% | -0.2151% | -2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00162 | 130.0% | 0.2111% | 2.1% |  |
| 2012-02-02 | GMCR@2004-01-02 | GMCR | 0.00797 | 23.8% | 0.1900% | 1.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00162 | 108.0% | -0.1753% | -1.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00214 | -81.2% | -0.1739% | -1.7% | yes |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00287 | 58.7% | 0.1684% | 1.6% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00232 | 69.6% | 0.1616% | 1.6% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00225 | 71.5% | -0.1609% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.52 | 0.67 |

## Trials

Trials in this window, every evaluation counted: **47,728**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
