# r2_fq66_value_remeasured_composite__xold_mom

Rank of the main score less its fit on the ranks of the old composite and 12-1 momentum.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.00 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.30% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.42 |
| residual Sharpe after momentum and reversal | 1.00 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.46 |
| rank IC x 100 | 0.11 | 0.29 |
| IC t-stat | 1.21 | 2.43 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.18 |
| Sharpe, gross, best-net half-life | 0.53 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.06 |
| best-net half-life | 2 | 2 |
| style R² | 0.45 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **1.00** | -0.17 | -0.04 | 0.22 |
| unsmoothed (h0) | 0.63 | 1.00 | -0.17 | -0.04 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.01 | -0.27 | -0.04 | 0.08 | -0.19 | -0.45 | 0.16 | -0.44 | 0.00 | 0.38 | 0.20 | 0.28 | 0.11 | -0.40 | 0.45 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.63 | -0.02% | 0.84% | 6.7% |
| 2 | 0.14 | 0.53 | 0.24% | 0.42% | 3.4% |
| 5 | 0.14 | 0.48 | 0.25% | 0.34% | 2.7% |
| 10 | 0.12 | 0.43 | 0.21% | 0.30% | 2.4% |
| 20 | 0.09 | 0.39 | 0.16% | 0.28% | 2.2% |
| 40 | 0.06 | 0.35 | 0.11% | 0.26% | 2.1% |
| 60 | 0.05 | 0.34 | 0.09% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.08 | 0.08 | 0.07 | 0.07 | 0.07 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 | 0.04 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | -0.46 | -1.40 | -0.46 | -1.40 | -0.57 | -1.16 |
| 2013 | 0.25 | 0.87 | -0.18 | 0.87 | -0.18 | 0.62 | -0.01 |
| 2014 | 0.30 | 1.18 | 0.18 | 1.18 | 0.18 | 0.98 | 0.38 |
| 2015 | 0.13 | 1.00 | 0.31 | 1.00 | 0.31 | 0.84 | 0.41 |
| 2016 | 0.58 | 2.21 | 1.62 | 2.21 | 1.62 | 1.99 | 1.62 |
| 2017 | -0.04 | -0.14 | -0.78 | -0.14 | -0.78 | -0.25 | -0.64 |
| 2018 | 0.40 | 1.48 | 0.86 | 1.48 | 0.86 | 1.29 | 0.89 |
| 2019 | -0.50 | -0.18 | -0.86 | -0.18 | -0.86 | -0.19 | -0.61 |
| 2020 | -0.65 | -0.76 | -1.23 | -0.76 | -1.23 | -0.78 | -1.07 |
| 2021 | 0.50 | 1.82 | 1.27 | 1.82 | 1.27 | 1.93 | 1.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: 102% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.01% against 1.08%).
- Against the market: long side 0.72% a year (Sharpe 0.64), short side 0.36% (Sharpe 0.32; positive = its names lagged the market); long share 67%. Raw: long 8.60%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 0.92% | 0.97 | 0.32 |
| mid | -16% | -0.17% | -0.17 | 0.33 |
| high | 30% | 0.33% | 0.38 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.057% | 5.3% | 2327 |
| GES@2004-01-02 | GES | 0.042% | 3.9% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.042% | -3.9% | 1471 |
| MED@2004-01-02 | MED | 0.040% | 3.7% | 2465 |
| CD@2004-01-02 | CAR | 0.038% | 3.6% | 2517 |
| BYD@2004-01-02 | BYD | -0.037% | -3.4% | 2471 |
| TSLA@2010-06-29 | TSLA | -0.035% | -3.3% | 2478 |
| SKYW@2004-01-02 | SKYW | -0.035% | -3.3% | 2479 |
| QDEL@2004-01-02 | QDEL | -0.035% | -3.2% | 2473 |
| KLAC@2004-01-02 | KLAC | 0.035% | 3.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00128 | 193.5% | 0.2471% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00111 | 171.6% | 0.1910% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00090 | 199.7% | 0.1792% | 1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 230.9% | -0.1631% | -1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00052 | 281.1% | -0.1460% | -1.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00165 | 87.7% | 0.1444% | 1.3% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00161 | 83.9% | 0.1350% | 1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00080 | 168.1% | -0.1340% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00119 | 112.4% | -0.1337% | -1.2% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00176 | 75.0% | 0.1320% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.07 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **78,710**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
