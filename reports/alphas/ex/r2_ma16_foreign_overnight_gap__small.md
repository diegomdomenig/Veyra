# r2_ma16_foreign_overnight_gap__small

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: main in half S only (the less liquid half).

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.18 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.92 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.62 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -3.30 |
| annual return, net of 5 bps | -1.72% |
| daily turnover | 13.3% |
| cost-model cost a year | 6.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / -0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.64 |
| residual Sharpe after momentum and reversal | 0.66 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.66 |
| rank IC x 100 | 0.06 | 0.10 |
| IC t-stat | 1.18 | 1.55 |
| P&L t-stat, gross, unsmoothed | 2.03 | 2.20 |
| Sharpe, gross, best-net half-life | 0.11 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.92 | -0.66 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.66** | 0.00 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.62 | 0.66 | 0.00 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.12 | 0.05 | 0.06 | -0.05 | 0.01 | 0.12 | 0.19 | 0.08 | 0.01 | -0.07 | -0.13 | -0.18 | -0.11 | 0.05 | 0.08 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.62 | 0.62 | -15.15% | 15.96% | 126.7% |
| 2 | -5.15 | 0.48 | -9.37% | 9.97% | 79.1% |
| 5 | -3.42 | 0.40 | -6.18% | 6.65% | 52.8% |
| 10 | -2.41 | 0.26 | -4.40% | 4.63% | 36.7% |
| 20 | -1.70 | 0.16 | -3.11% | 3.15% | 25.0% |
| 40 | -1.16 | 0.12 | -2.14% | 2.12% | 16.8% |
| 60 | -0.92 | 0.11 | -1.72% | 1.68% | 13.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.12 | 0.04 | 0.02 | -0.08 | 0.01 | 0.06 | 0.01 | -0.06 | 0.12 | 0.08 | -0.05 | 0.02 | -0.07 | 0.00 | 0.02 | -0.02 | -0.10 | 0.05 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 1.16 | -10.76 | 1.16 | -10.76 | -0.36 | -1.70 |
| 2013 | 0.03 | 0.84 | -13.66 | 0.84 | -13.66 | 0.03 | -1.78 |
| 2014 | 0.03 | 0.20 | -12.89 | 0.20 | -12.89 | 0.39 | -1.13 |
| 2015 | -0.10 | -0.86 | -11.33 | -0.86 | -11.33 | -0.00 | -1.18 |
| 2016 | -0.01 | -0.14 | -9.41 | -0.14 | -9.41 | -2.59 | -4.19 |
| 2017 | 0.16 | 0.40 | -10.90 | 0.40 | -10.90 | -1.34 | -2.56 |
| 2018 | 0.42 | 2.50 | -8.29 | 2.50 | -8.29 | 1.58 | 0.55 |
| 2019 | 0.32 | 1.49 | -8.53 | 1.49 | -8.53 | -1.11 | -2.31 |
| 2020 | 0.07 | 1.08 | -4.33 | 1.08 | -4.33 | 1.22 | 0.73 |
| 2021 | -0.38 | -0.24 | -7.34 | -0.24 | -7.34 | 1.53 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 54% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.04% against 1.06%).
- Against the market: long side 1.37% a year (Sharpe 0.60), short side -0.31% (Sharpe -0.13; positive = its names lagged the market); long share 129%. Raw: long 9.25%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.40% | 0.29 | 0.66 |
| mid | 63% | 0.66% | 0.67 | 0.34 |
| high | 0% | 0.00% | 0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BKE@2004-01-02 | BKE | 0.063% | 5.9% | 2422 |
| AIR@2004-01-02 | AIR | -0.057% | -5.4% | 2517 |
| STGS@2004-01-02 | SSI | -0.056% | -5.3% | 1132 |
| LE@2014-04-07 | LE | -0.054% | -5.1% | 1383 |
| WD@2010-12-15 | WD | 0.054% | 5.1% | 1299 |
| AIMT@2015-08-06 | AIMT | 0.054% | 5.0% | 510 |
| PVAC@2016-12-28 | PVAC | -0.053% | -5.0% | 122 |
| LXU@2004-01-02 | LXU | 0.050% | 4.7% | 1592 |
| MANT@2004-01-02 | MANT | 0.050% | 4.7% | 2517 |
| CENX@2004-01-02 | CENX | 0.049% | 4.6% | 1423 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00262 | 171.6% | 0.4504% | 4.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00212 | 146.0% | -0.3092% | -2.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00213 | 121.7% | -0.2592% | -2.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00186 | 119.6% | 0.2226% | 2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00146 | 130.4% | -0.1904% | -1.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00153 | 120.1% | -0.1843% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00107 | 170.8% | -0.1823% | -1.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00221 | -75.9% | -0.1673% | -1.6% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00257 | 65.0% | -0.1667% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1660% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.17 | 2.02 |

## Trials

Trials in this window, every evaluation counted: **33,252**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
