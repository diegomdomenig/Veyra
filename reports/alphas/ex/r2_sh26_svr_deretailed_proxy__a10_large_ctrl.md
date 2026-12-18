# r2_sh26_svr_deretailed_proxy__a10_large_ctrl

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; Control: -M_10(a) (SH9's form) in the more liquid half only.

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 11% / 24% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.99 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.02 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.60 |
| residual Sharpe after momentum and reversal | 0.49 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.68 |
| rank IC x 100 | 0.05 | 0.04 |
| IC t-stat | 0.99 | 0.89 |
| P&L t-stat, gross, unsmoothed | 1.86 | 1.95 |
| Sharpe, gross, best-net half-life | 0.59 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.49** | 0.01 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.59 | 0.49 | 0.01 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.20 | -0.08 | -0.06 | 0.05 | -0.04 | 0.08 | -0.10 | -0.08 | 0.18 | -0.03 | 0.00 | -0.03 | 0.00 | -0.01 | 0.12 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.02 | 0.59 | -2.50% | 2.98% | 23.7% |
| 2 | -1.33 | 0.35 | -1.68% | 1.87% | 14.8% |
| 5 | -0.96 | 0.34 | -1.25% | 1.44% | 11.4% |
| 10 | -0.68 | 0.38 | -0.91% | 1.16% | 9.2% |
| 20 | -0.45 | 0.42 | -0.62% | 0.96% | 7.6% |
| 40 | -0.22 | 0.50 | -0.32% | 0.81% | 6.4% |
| 60 | -0.06 | 0.59 | -0.09% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | 0.03 | -0.01 | -0.01 | -0.00 | 0.01 | 0.03 | 0.04 | 0.03 | -0.00 | 0.01 | 0.04 | 0.05 | 0.04 | 0.05 | 0.03 | 0.01 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.83 | -2.30 | 0.83 | -2.30 | 1.47 | 0.66 |
| 2013 | 0.61 | 3.99 | 0.28 | 3.99 | 0.28 | 2.26 | 1.38 |
| 2014 | 0.36 | 2.23 | -0.78 | 2.23 | -0.78 | 1.12 | 0.29 |
| 2015 | 0.08 | 0.96 | -2.07 | 0.96 | -2.07 | 0.20 | -0.57 |
| 2016 | -0.07 | 0.25 | -2.38 | 0.25 | -2.38 | 0.44 | -0.26 |
| 2017 | 0.07 | 0.70 | -2.17 | 0.70 | -2.17 | 1.07 | 0.26 |
| 2018 | -0.27 | -0.27 | -2.84 | -0.27 | -2.84 | 0.87 | 0.17 |
| 2019 | -0.19 | -0.99 | -3.46 | -0.99 | -3.46 | -0.13 | -0.75 |
| 2020 | 0.00 | 0.15 | -1.72 | 0.15 | -1.72 | -1.15 | -1.61 |
| 2021 | -0.15 | -0.46 | -2.45 | -0.46 | -2.45 | 1.21 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: -4% of the gross P&L (11% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 0.85% against 0.73%).
- Against the market: long side 0.55% a year (Sharpe 0.31), short side 0.18% (Sharpe 0.10; positive = its names lagged the market); long share 75%. Raw: long 8.42%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.29 | 0.00 |
| mid | 32% | 0.24% | 0.28 | 0.34 |
| high | 68% | 0.50% | 0.49 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.060% | 8.2% | 2255 |
| HP@2004-01-02 | HP | 0.054% | 7.3% | 2226 |
| IPOA@2017-09-29 | SPCE | -0.048% | -6.6% | 518 |
| ICPT@2012-10-11 | ICPT | 0.041% | 5.5% | 1721 |
| EQT@2004-01-02 | EQT | 0.040% | 5.5% | 2517 |
| MOS@2004-10-25 | MOS | -0.039% | -5.3% | 2517 |
| COTY@2013-06-13 | COTY | -0.039% | -5.3% | 1505 |
| NVAX@2004-01-02 | NVAX | 0.037% | 5.0% | 906 |
| FOSL@2004-01-02 | FOSL | 0.036% | 5.0% | 1612 |
| NFX@2004-01-02 |  | 0.036% | 5.0% | 1795 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00211 | 112.2% | -0.2368% | -3.2% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00228 | 81.6% | -0.1862% | -2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00117 | 134.8% | 0.1575% | 2.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00175 | 87.0% | 0.1522% | 2.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00174 | -86.4% | 0.1501% | 2.1% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00195 | 74.6% | -0.1453% | -2.0% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00211 | 68.7% | -0.1447% | -2.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00199 | 70.5% | -0.1407% | -1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00044 | 295.4% | -0.1305% | -1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00133 | 95.2% | -0.1266% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.50 | 0.04 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **64,598**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
