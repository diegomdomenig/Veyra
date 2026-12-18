# r2_fc10_cash_vs_accrual_growth__h5

The main score held 5 sessions from the 10-Q.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.06 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.14 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 30% / -1% |
| rank IC (1 session ahead), mean | 0.0183 |
| IC information ratio, annualised | 3.33 |
| IC t-stat (Newey-West, 10 lags) | 6.85 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0147 / 4.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.29 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 6% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.06.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 1.59 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.01 | 1.59 |
| residual Sharpe after momentum and reversal | 1.06 | 1.56 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 1.61 |
| rank IC x 100 | 1.83 | 1.85 |
| IC t-stat | 6.85 | 6.51 |
| P&L t-stat, gross, unsmoothed | 3.29 | 4.95 |
| Sharpe, gross, best-net half-life | 0.64 | 1.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.35 |
| best-net half-life | 40 | 0 |
| style R² | 0.06 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.11 | **1.06** | 0.03 | 0.06 | 0.00 |
| unsmoothed (h0) | 1.01 | 0.96 | 0.06 | 0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.01 | -0.00 | -0.01 | -0.10 | 0.18 | 0.01 | 0.07 | 0.01 | -0.05 | -0.08 | -0.06 | -0.10 | 0.10 | 0.06 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 1.01 | -3.68% | 9.37% | 74.4% |
| 2 | -0.33 | 1.11 | -1.61% | 6.71% | 53.3% |
| 5 | -0.68 | 0.74 | -2.35% | 4.63% | 36.7% |
| 10 | -0.61 | 0.84 | -1.52% | 3.35% | 26.6% |
| 20 | -0.85 | 0.34 | -1.51% | 1.87% | 14.8% |
| 40 | 0.23 | 0.64 | 0.39% | 0.44% | 3.5% |
| 60 | 0.10 | 0.48 | 0.19% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.83 | 1.15 | 0.78 | 0.66 | 0.54 | 0.73 | 0.45 | 0.32 | 0.47 | 0.27 | 0.23 | 0.03 | 0.25 | -0.22 | -0.03 | -0.31 | -0.30 | 0.04 | -0.07 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.96 | 1.38 | -0.04 | 2.52 | 0.89 | 1.74 | 1.18 |
| 2013 | 2.27 | -0.78 | -2.78 | 0.80 | -1.44 | 0.86 | 0.28 |
| 2014 | 1.80 | 1.72 | 0.11 | 0.64 | -1.39 | 0.18 | -0.32 |
| 2015 | 2.54 | 2.67 | 0.70 | 0.84 | -1.07 | 1.72 | 1.22 |
| 2016 | 2.69 | 2.42 | 0.83 | 2.63 | 0.66 | 1.23 | 0.78 |
| 2017 | 3.99 | 2.82 | 1.16 | 3.88 | 1.92 | 0.94 | 0.56 |
| 2018 | 2.37 | 1.04 | -0.55 | 0.66 | -0.99 | 0.77 | 0.38 |
| 2019 | 0.37 | 0.06 | -1.14 | -0.03 | -1.92 | 1.46 | 1.07 |
| 2020 | 0.03 | 1.21 | 0.19 | 0.87 | -0.16 | -2.25 | -2.58 |
| 2021 | 0.47 | -0.50 | -1.87 | -1.09 | -2.47 | 1.31 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.11

- Top 1% of name-days: 42% of the gross P&L (30% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 5.45% against 5.34%).
- Against the market: long side 2.44% a year (Sharpe 0.55), short side 2.94% (Sharpe 0.68; positive = its names lagged the market); long share 45%. Raw: long 9.85%, short -4.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 4.36% | 1.33 | 0.25 |
| mid | -16% | -0.85% | -0.26 | 0.29 |
| high | 34% | 1.83% | 0.63 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KBH@2004-01-02 | KBH | 0.390% | 7.3% | 247 |
| LEN@2004-01-02 | LEN | -0.380% | -7.1% | 253 |
| CMC@2004-01-02 | CMC | -0.306% | -5.7% | 159 |
| DOMO@2018-06-29 | DOMO | 0.263% | 4.9% | 54 |
| AZZ@2004-01-02 | AZZ | -0.256% | -4.8% | 267 |
| PDCO@2004-01-02 | PDCO | 0.245% | 4.6% | 288 |
| HELE@2004-01-02 | HELE | 0.241% | 4.5% | 259 |
| SLP@2004-03-17 | SLP | 0.240% | 4.5% | 53 |
| RAD@2004-01-02 | RAD | -0.236% | -4.4% | 108 |
| PLCE@2004-01-02 | PLCE | -0.235% | -4.4% | 349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-03-29 | PSS@2004-01-02 | PSS | -0.23069 | 8.4% | -1.9391% | -3.6% |  |
| 2020-06-01 | MYOV@2016-10-27 | MYOV | 0.04692 | 38.2% | 1.7924% | 3.4% |  |
| 2016-06-27 | FNSR@2004-01-02 | FNSR | -0.33040 | -5.3% | 1.7527% | 3.3% |  |
| 2012-10-17 | KBH@2004-01-02 | KBH | 0.19125 | 8.7% | 1.6619% | 3.1% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.06213 | 24.8% | 1.5416% | 2.9% |  |
| 2020-06-26 | VVI@2004-01-02 | VVI | -0.21797 | -7.1% | 1.5391% | 2.9% |  |
| 2020-04-23 | POL@2004-01-02 | POL | 0.18099 | 8.1% | 1.4658% | 2.7% |  |
| 2016-06-28 | METH@2004-01-09 | MEI | 0.28573 | 4.9% | 1.3988% | 2.6% |  |
| 2016-06-27 | METH@2004-01-09 | MEI | 0.33040 | -4.1% | -1.3448% | -2.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01612 | 81.1% | -1.3068% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.01

- Top 1% of name-days: 27% of the gross P&L (30% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 6.05% against 5.91%).
- Against the market: long side 3.31% a year (Sharpe 0.68), short side 2.47% (Sharpe 0.49; positive = its names lagged the market); long share 57%. Raw: long 9.84%, short -3.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 3.71% | 0.92 | 0.23 |
| mid | 9% | 0.55% | 0.14 | 0.25 |
| high | 28% | 1.65% | 0.46 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VVI@2004-01-02 | VVI | 0.454% | 7.7% | 170 |
| AIR@2004-01-02 | AIR | 0.412% | 7.0% | 132 |
| SNX@2004-01-02 | SNX | 0.394% | 6.7% | 101 |
| AYI@2004-01-02 | AYI | 0.389% | 6.6% | 175 |
| THO@2004-01-02 | THO | -0.385% | -6.5% | 121 |
| BONT@2004-01-02 | BONT | -0.345% | -5.8% | 33 |
| LE@2014-04-07 | LE | -0.342% | -5.8% | 124 |
| KMRT@2004-01-02 | SHLD | 0.339% | 5.7% | 102 |
| LEN@2004-01-02 | LEN | -0.327% | -5.5% | 105 |
| HPQ@2004-01-02 | HPQ | 0.307% | 5.2% | 180 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-24 | VVI@2004-01-02 | VVI | -0.26402 | -14.1% | 3.7353% | 6.3% |  |
| 2021-10-04 | GWRE@2012-01-25 | GWRE | 0.50000 | -4.5% | -2.2580% | -3.8% |  |
| 2020-10-02 | NEOG@2004-01-02 | NEOG | 0.19598 | -11.5% | -2.2508% | -3.8% |  |
| 2015-04-21 | BONT@2004-01-02 | BONT | 0.50000 | -4.2% | -2.1220% | -3.6% |  |
| 2020-04-14 | WDFC@2004-01-02 | WDFC | -0.18202 | 11.5% | -2.0921% | -3.5% |  |
| 2012-03-29 | PSS@2004-01-02 | PSS | -0.23821 | 8.4% | -2.0023% | -3.4% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.04039 | 46.8% | -1.8915% | -3.2% |  |
| 2021-09-30 | THO@2004-01-02 | THO | 0.50000 | -3.7% | -1.8362% | -3.1% |  |
| 2020-06-24 | ABM@2004-01-02 | ABM | 0.28452 | -6.4% | -1.8265% | -3.1% |  |
| 2012-08-20 | KMRT@2004-01-02 | SHLD | -0.50000 | -3.6% | 1.8238% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.74 | 0.84 | 1.33 |

## Trials

Trials in this window, every evaluation counted: **48,596**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
