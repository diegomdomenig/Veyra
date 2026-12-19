# r2_fc31_cfo_resid_10q__h2_n20

__h2 with the count rule at 20 live names.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.87** |
| Sharpe, gross, unsmoothed | 1.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.85 / 1.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.86 / 1.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 24% / 19% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 4.10 |
| IC t-stat (Newey-West, 10 lags) | 7.17 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0298 / 6.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.08 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -4.72 |
| annual return, net of 5 bps | 1.25% |
| daily turnover | 29.2% |
| cost-model cost a year | 23.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.26% / 2.83% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.87 | 1.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.87 | 1.84 |
| residual Sharpe after momentum and reversal | 1.85 | 1.84 |
| Sharpe, gross, returns clipped at ±30% | 1.86 | 1.83 |
| rank IC x 100 | 0.56 | 0.56 |
| IC t-stat | 7.17 | 7.58 |
| P&L t-stat, gross, unsmoothed | 5.08 | 5.51 |
| Sharpe, gross, best-net half-life | 1.68 | 1.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.29 |
| best-net half-life | 2 | 2 |
| style R² | 0.04 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.87 | **1.85** | -0.01 | 0.04 | 0.00 |
| unsmoothed (h0) | 1.87 | 1.85 | -0.01 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | 0.07 | -0.04 | 0.04 | -0.02 | 0.02 | -0.12 | 0.01 | 0.05 | -0.05 | -0.04 | -0.04 | -0.09 | 0.08 | 0.04 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 1.87 | 0.48% | 7.21% | 57.2% |
| 2 | 0.41 | 1.68 | 1.25% | 3.68% | 29.2% |
| 5 | -0.20 | 1.05 | -0.40% | 2.40% | 19.0% |
| 10 | -0.35 | 0.83 | -0.54% | 1.58% | 12.5% |
| 20 | 0.11 | 0.81 | 0.14% | 0.68% | 5.4% |
| 40 | 0.12 | 0.66 | 0.17% | 0.50% | 4.0% |
| 60 | 0.14 | 0.63 | 0.21% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.25 | 0.11 | 0.05 | 0.18 | 0.10 | 0.02 | 0.14 | 0.08 | 0.18 | 0.17 | -0.01 | 0.01 | 0.08 | 0.05 | 0.07 | 0.04 | 0.01 | -0.01 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 2.74 | 0.53 | 2.74 | 0.53 | 3.00 | 1.65 |
| 2013 | 0.58 | 3.09 | 0.39 | 3.09 | 0.39 | 1.11 | -0.58 |
| 2014 | 0.26 | 1.19 | -1.21 | 1.19 | -1.21 | 0.13 | -1.58 |
| 2015 | 0.35 | 2.35 | 0.03 | 2.35 | 0.03 | 1.11 | -0.54 |
| 2016 | 1.02 | 3.51 | 1.93 | 3.51 | 1.93 | 3.94 | 2.56 |
| 2017 | 1.13 | 2.71 | 0.19 | 2.71 | 0.19 | 3.12 | 1.52 |
| 2018 | 1.11 | 2.19 | 0.50 | 2.19 | 0.50 | 2.39 | 1.04 |
| 2019 | 0.22 | -0.13 | -2.35 | -0.13 | -2.35 | 0.16 | -1.31 |
| 2020 | 0.23 | 1.55 | 0.48 | 1.55 | 0.48 | 1.92 | 1.15 |
| 2021 | 0.39 | 1.41 | -0.25 | 1.41 | -0.25 | 0.81 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.87

- Top 1% of name-days: 37% of the gross P&L (24% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 1.86 (return a year 7.74% against 7.79%).
- Against the market: long side 3.78% a year (Sharpe 1.16), short side 4.01% (Sharpe 1.18; positive = its names lagged the market); long share 49%. Raw: long 3.78%, short 4.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 3.76% | 1.19 | 0.11 |
| mid | 39% | 3.03% | 1.13 | 0.12 |
| high | 13% | 0.99% | 0.45 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLXN@2014-02-12 | FLXN | 0.319% | 4.1% | 38 |
| DOMO@2018-06-29 | DOMO | 0.273% | 3.5% | 10 |
| CRUS@2004-01-02 | CRUS | 0.262% | 3.4% | 57 |
| SCMP@2007-08-02 | SCMP | 0.252% | 3.2% | 18 |
| GIII@2004-01-02 | GIII | -0.229% | -2.9% | 40 |
| AXSM@2015-11-19 | AXSM | -0.222% | -2.9% | 21 |
| DDS@2004-01-02 | DDS | 0.207% | 2.7% | 42 |
| GCO@2004-01-02 | GCO | 0.204% | 2.6% | 41 |
| TRMR@2013-06-27 | TLRA | 0.204% | 2.6% | 4 |
| CTRN@2005-05-18 | CTRN | 0.200% | 2.6% | 25 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.09159 | -32.2% | 2.9528% | 3.8% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | 0.12573 | 20.8% | 2.6197% | 3.4% |  |
| 2020-03-18 | TRMR@2013-06-27 | TLRA | -0.11168 | -20.7% | 2.3107% | 3.0% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.07148 | -29.9% | -2.1360% | -2.7% |  |
| 2020-03-18 | STML@2013-01-29 | STML | 0.09894 | -19.6% | -1.9369% | -2.5% |  |
| 2020-03-16 | LORL@2005-12-08 | LORL | -0.11204 | -15.5% | 1.7377% | 2.2% |  |
| 2020-03-16 | PLAB@2004-01-02 | PLAB | 0.13185 | -12.5% | -1.6433% | -2.1% |  |
| 2020-04-01 | GIII@2004-01-02 | GIII | 0.09293 | -16.9% | -1.5689% | -2.0% |  |
| 2020-03-19 | STML@2013-01-29 | STML | 0.06780 | 22.9% | 1.5509% | 2.0% |  |
| 2016-03-15 | SCMP@2007-08-02 | SCMP | -0.15862 | -9.2% | 1.4562% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.88 | 0.48 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **74,671**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
