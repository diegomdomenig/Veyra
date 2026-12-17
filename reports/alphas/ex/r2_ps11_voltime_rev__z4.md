# r2_ps11_voltime_rev__z4

Control: -Z_4 to t-1 (the median volume-clock span on the close panel is 4.7 sessions).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.73 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.56 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 14.9% |
| cost-model cost a year | 4.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 0.81% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.74 |
| residual Sharpe after momentum and reversal | 0.54 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.78 |
| rank IC x 100 | 0.11 | 0.27 |
| IC t-stat | 0.73 | 1.37 |
| P&L t-stat, gross, unsmoothed | 2.22 | 2.11 |
| Sharpe, gross, best-net half-life | 0.52 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.00 |
| best-net half-life | 20 | 20 |
| style R² | 0.61 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.54** | -0.01 | 0.88 | 0.89 |
| unsmoothed (h0) | 0.88 | 0.54 | -0.01 | 0.88 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.37 | 0.01 | -0.11 | 0.05 | 0.21 | -0.47 | -0.51 | -0.16 | -0.30 | 0.19 | 0.32 | 0.23 | 0.10 | -0.11 | 0.61 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.56 | 0.88 | -5.46% | 8.30% | 65.8% |
| 2 | -0.58 | 0.79 | -2.13% | 4.78% | 38.0% |
| 5 | -0.21 | 0.75 | -0.81% | 3.40% | 27.0% |
| 10 | -0.01 | 0.70 | -0.05% | 2.54% | 20.2% |
| 20 | -0.00 | 0.52 | -0.01% | 1.88% | 14.9% |
| 40 | -0.12 | 0.25 | -0.54% | 1.41% | 11.2% |
| 60 | -0.21 | 0.11 | -0.96% | 1.21% | 9.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.01 | 0.01 | -0.12 | -0.02 | -0.06 | -0.17 | -0.08 | -0.04 | 0.14 | 0.12 | -0.01 | -0.03 | -0.09 | -0.01 | 0.04 | 0.04 | -0.06 | -0.12 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 2.93 | -2.39 | 2.93 | -2.39 | 1.98 | 1.18 |
| 2013 | 0.43 | 2.50 | -4.07 | 2.50 | -4.07 | -0.09 | -1.08 |
| 2014 | -0.10 | -0.31 | -4.39 | -0.31 | -4.39 | -0.82 | -1.47 |
| 2015 | 0.20 | 1.01 | -2.46 | 1.01 | -2.46 | -0.98 | -1.51 |
| 2016 | -0.51 | -0.42 | -4.04 | -0.42 | -4.04 | 1.30 | 0.56 |
| 2017 | 0.21 | 0.46 | -3.90 | 0.46 | -3.90 | 0.60 | -0.21 |
| 2018 | 0.26 | 1.46 | -2.81 | 1.46 | -2.81 | -0.23 | -0.96 |
| 2019 | -0.63 | -0.74 | -4.69 | -0.74 | -4.69 | 1.84 | 1.11 |
| 2020 | 0.82 | 2.17 | 1.11 | 2.17 | 1.11 | 0.81 | 0.56 |
| 2021 | -0.05 | 0.41 | -1.52 | 0.41 | -1.52 | 1.16 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.09% against 3.08%).
- Against the market: long side 1.72% a year (Sharpe 0.92), short side 1.37% (Sharpe 0.80; positive = its names lagged the market); long share 56%. Raw: long 9.57%, short -6.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.86% | 0.66 | 0.34 |
| mid | 39% | 1.21% | 0.85 | 0.34 |
| high | 33% | 1.02% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -1.9% | 2285 |
| GCO@2004-01-02 | GCO | 0.038% | 1.2% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.035% | 1.1% | 1740 |
| CWEI@2004-01-02 |  | -0.027% | -0.9% | 1338 |
| INSM@2004-01-02 | INSM | 0.027% | 0.9% | 2054 |
| CHRS@2014-11-06 | CHRS | 0.025% | 0.8% | 1491 |
| MXWL@2004-01-02 | MXWL | -0.025% | -0.8% | 901 |
| KOP@2006-02-01 | KOP | 0.024% | 0.8% | 2496 |
| CSTM@2013-05-23 | CSTM | 0.024% | 0.8% | 1702 |
| NAHC@2005-04-21 | HOLI | 0.024% | 0.8% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00072 | 281.1% | -0.2011% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00118 | 134.8% | -0.1593% | -0.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00068 | 229.0% | -0.1562% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00050 | 295.4% | 0.1474% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00076 | 193.5% | 0.1465% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00143 | 95.2% | -0.1357% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00077 | 171.6% | 0.1317% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00087 | 145.0% | 0.1268% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00111 | 108.0% | -0.1200% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1159% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.06 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **4,258**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
