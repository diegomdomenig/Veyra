# r2_ps3_rev_open_to_open__k3

Minus the 3-day open-to-open residual move over sigma*sqrt(3).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.61 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.54 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.00 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 17.4% |
| cost-model cost a year | 5.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.53% / 0.90% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.79 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.99 | 0.68 |
| residual Sharpe after momentum and reversal | 0.66 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.83 |
| rank IC x 100 | 0.24 | 0.34 |
| IC t-stat | 1.61 | 1.82 |
| P&L t-stat, gross, unsmoothed | 2.54 | 2.11 |
| Sharpe, gross, best-net half-life | 0.58 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.64 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **0.66** | -0.01 | 0.75 | 0.70 |
| unsmoothed (h0) | 0.99 | 0.66 | -0.01 | 0.75 | 0.70 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.38 | 0.02 | -0.11 | 0.06 | 0.21 | -0.46 | -0.55 | -0.15 | -0.30 | 0.19 | 0.32 | 0.23 | 0.09 | -0.11 | 0.64 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.00 | 0.99 | -6.75% | 9.82% | 77.9% |
| 2 | -0.65 | 0.97 | -2.41% | 5.77% | 45.8% |
| 5 | -0.22 | 0.88 | -0.85% | 4.04% | 32.0% |
| 10 | -0.01 | 0.80 | -0.05% | 2.99% | 23.7% |
| 20 | -0.00 | 0.58 | -0.02% | 2.19% | 17.4% |
| 40 | -0.13 | 0.29 | -0.57% | 1.63% | 13.0% |
| 60 | -0.21 | 0.14 | -1.00% | 1.40% | 11.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.12 | 0.02 | -0.06 | -0.05 | 0.03 | -0.20 | -0.15 | -0.08 | 0.07 | 0.16 | 0.11 | -0.04 | -0.07 | -0.10 | 0.04 | -0.01 | 0.04 | -0.15 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 3.29 | -2.95 | 3.29 | -2.95 | 1.97 | 1.07 |
| 2013 | 0.30 | 1.71 | -6.14 | 1.71 | -6.14 | 0.10 | -1.04 |
| 2014 | 0.17 | 0.07 | -4.62 | 0.07 | -4.62 | -0.70 | -1.43 |
| 2015 | 0.49 | 1.18 | -3.18 | 1.18 | -3.18 | -0.88 | -1.49 |
| 2016 | -0.24 | 0.25 | -4.29 | 0.25 | -4.29 | 1.16 | 0.31 |
| 2017 | 0.44 | 1.34 | -4.13 | 1.34 | -4.13 | 0.68 | -0.24 |
| 2018 | 0.26 | 1.48 | -3.39 | 1.48 | -3.39 | -0.08 | -0.92 |
| 2019 | -0.46 | -0.59 | -5.15 | -0.59 | -5.15 | 1.79 | 0.96 |
| 2020 | 0.98 | 2.26 | 0.95 | 2.26 | 0.95 | 1.00 | 0.72 |
| 2021 | -0.21 | 0.05 | -2.30 | 0.05 | -2.30 | 1.12 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 3.30% against 3.32%).
- Against the market: long side 1.73% a year (Sharpe 0.96), short side 1.59% (Sharpe 0.96; positive = its names lagged the market); long share 52%. Raw: long 9.59%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.14% | 0.88 | 0.34 |
| mid | 41% | 1.36% | 0.97 | 0.34 |
| high | 25% | 0.83% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.056% | -1.7% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.035% | 1.1% | 1972 |
| SLCA@2012-02-01 | SLCA | 0.033% | 1.0% | 1740 |
| GCO@2004-01-02 | GCO | 0.028% | 0.8% | 2517 |
| AVII@2004-01-02 | SRPT | -0.028% | -0.8% | 2324 |
| CWEI@2004-01-02 |  | -0.028% | -0.8% | 1337 |
| CENX@2004-01-02 | CENX | 0.026% | 0.8% | 2078 |
| CRZO@2004-01-02 |  | 0.025% | 0.8% | 2008 |
| SPPI@2004-01-02 | SPPI | 0.025% | 0.8% | 1592 |
| AMC@2013-12-18 | AMC | -0.024% | -0.7% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00100 | 295.4% | 0.2952% | 0.9% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00062 | 281.1% | -0.1735% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00128 | 134.8% | -0.1724% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00088 | 193.5% | 0.1705% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00179 | 95.2% | -0.1701% | -0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1528% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00105 | 145.0% | 0.1521% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00080 | 168.1% | 0.1346% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00072 | 171.6% | 0.1243% | 0.4% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00062 | 188.8% | 0.1179% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.27 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **786**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
