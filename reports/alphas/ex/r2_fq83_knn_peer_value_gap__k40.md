# r2_fq83_knn_peer_value_gap__k40

As the main score with the 40 nearest firms (variant b).

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 223% / 12% / -177% |
| rank IC (1 session ahead), mean | -0.0044 |
| IC information ratio, annualised | -0.88 |
| IC t-stat (Newey-West, 10 lags) | -2.49 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0044 / -2.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / -0.89% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.18 |
| residual Sharpe after momentum and reversal | 0.45 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.17 |
| rank IC x 100 | -0.44 | -0.61 |
| IC t-stat | -2.49 | -2.82 |
| P&L t-stat, gross, unsmoothed | 0.39 | 0.56 |
| Sharpe, gross, best-net half-life | 0.13 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.70 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **0.45** | -0.50 | 0.08 | 0.50 |
| unsmoothed (h0) | 0.13 | 0.45 | -0.50 | 0.08 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.10 | -0.32 | -0.06 | 0.08 | -0.02 | -0.68 | -0.08 | -0.50 | -0.04 | 0.39 | 0.44 | 0.47 | 0.41 | -0.33 | 0.70 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.13 | -0.42% | 0.60% | 4.8% |
| 2 | -0.13 | 0.06 | -0.44% | 0.38% | 3.0% |
| 5 | -0.17 | 0.00 | -0.56% | 0.33% | 2.6% |
| 10 | -0.21 | -0.04 | -0.68% | 0.31% | 2.4% |
| 20 | -0.22 | -0.05 | -0.71% | 0.29% | 2.3% |
| 40 | -0.24 | -0.08 | -0.78% | 0.28% | 2.3% |
| 60 | -0.26 | -0.09 | -0.82% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.44 | -0.46 | -0.48 | -0.49 | -0.50 | -0.50 | -0.51 | -0.51 | -0.52 | -0.52 | -0.52 | -0.53 | -0.54 | -0.55 | -0.56 | -0.56 | -0.57 | -0.58 | -0.58 | -0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.63 | 0.24 | 0.63 | 0.24 | 0.63 | 0.24 |
| 2013 | 0.40 | 1.16 | 0.72 | 1.16 | 0.72 | 1.16 | 0.72 |
| 2014 | 0.32 | 0.67 | 0.29 | 0.67 | 0.29 | 0.67 | 0.29 |
| 2015 | -1.14 | -0.52 | -0.83 | -0.52 | -0.83 | -0.52 | -0.83 |
| 2016 | 0.65 | 2.13 | 1.81 | 2.13 | 1.81 | 2.13 | 1.81 |
| 2017 | -0.85 | -0.99 | -1.31 | -0.99 | -1.31 | -0.99 | -1.31 |
| 2018 | -1.16 | -0.99 | -1.27 | -0.99 | -1.27 | -0.99 | -1.27 |
| 2019 | -1.32 | -0.46 | -0.70 | -0.46 | -0.70 | -0.46 | -0.70 |
| 2020 | -1.47 | -0.90 | -1.07 | -0.90 | -1.07 | -0.90 | -1.07 |
| 2021 | 0.16 | 1.64 | 1.45 | 1.64 | 1.45 | 1.64 | 1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: 223% of the gross P&L (12% of the absolute contributions); top 10 names: -177%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.43% against 0.43%).
- Against the market: long side 1.33% a year (Sharpe 0.84), short side -0.89% (Sharpe -0.33; positive = its names lagged the market); long share 307%. Raw: long 9.21%, short -8.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 232% | 1.00% | 0.89 | 0.32 |
| mid | -38% | -0.16% | -0.10 | 0.33 |
| high | -95% | -0.41% | -0.23 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.129% | -30.1% | 544 |
| CVNA@2017-04-28 | CVNA | -0.076% | -17.7% | 883 |
| TSLA@2010-06-29 | TSLA | -0.073% | -17.1% | 2477 |
| DXCM@2005-04-14 | DXCM | -0.071% | -16.6% | 2476 |
| POOL@2004-01-02 | POOL | -0.070% | -16.3% | 2517 |
| WING@2015-06-12 | WING | -0.070% | -16.3% | 1386 |
| LULU@2007-07-30 | LULU | -0.068% | -15.9% | 2517 |
| AAON@2004-01-02 | AAON | -0.068% | -15.8% | 2455 |
| UBNT@2011-10-14 | UI | -0.067% | -15.6% | 2287 |
| MPWR@2004-11-19 | MPWR | -0.066% | -15.4% | 2455 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00335 | 151.2% | -0.5065% | -11.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00231 | 172.2% | -0.3980% | -9.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00247 | 99.8% | -0.2469% | -5.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00220 | 97.6% | -0.2147% | -5.0% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00249 | -73.5% | 0.1833% | 4.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00201 | 87.7% | 0.1766% | 4.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00190 | 92.5% | 0.1753% | 4.1% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00449 | 38.4% | -0.1726% | -4.0% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00221 | -73.9% | 0.1632% | 3.8% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | -0.00308 | -51.0% | 0.1573% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.53 | -0.69 |

## Trials

Trials in this window, every evaluation counted: **80,222**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
