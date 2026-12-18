# r2_fl34_nt_late_filing_drift__pre_dn

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; only notices after a fall: industry-adjusted return over the 63 sessions before the notice below 0; half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -102% / 47% / -39% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.59 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0034 / -0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 1.84% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / 2.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.60 |
| residual Sharpe after momentum and reversal | 0.53 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.59 |
| rank IC x 100 | -0.31 | 0.37 |
| IC t-stat | -1.59 | 2.58 |
| P&L t-stat, gross, unsmoothed | 2.00 | 1.82 |
| Sharpe, gross, best-net half-life | 0.62 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.47 |
| best-net half-life | 0 | 0 |
| style R² | 0.12 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.53** | 0.30 | 0.00 | 0.10 |
| unsmoothed (h0) | 0.62 | 0.53 | 0.30 | 0.00 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.01 | 0.03 | -0.01 | -0.05 | 0.29 | 0.01 | 0.11 | 0.12 | -0.15 | -0.14 | -0.09 | -0.15 | 0.05 | 0.12 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 0.62 | 1.84% | 0.54% | 4.3% |
| 2 | 0.43 | 0.59 | 1.79% | 0.45% | 3.5% |
| 5 | 0.42 | 0.58 | 1.77% | 0.41% | 3.3% |
| 10 | 0.40 | 0.56 | 1.66% | 0.39% | 3.1% |
| 20 | 0.35 | 0.51 | 1.39% | 0.37% | 2.9% |
| 40 | 0.28 | 0.44 | 1.04% | 0.35% | 2.8% |
| 60 | 0.23 | 0.39 | 0.80% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.33 | -0.32 | -0.31 | -0.29 | -0.29 | -0.28 | -0.28 | -0.29 | -0.29 | -0.29 | -0.27 | -0.28 | -0.28 | -0.29 | -0.29 | -0.31 | -0.32 | -0.32 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.63 | -0.93 | -1.13 | -0.93 | -1.13 | -0.93 | -1.13 |
| 2013 | 0.12 | 0.44 | 0.21 | 0.44 | 0.21 | 0.44 | 0.21 |
| 2014 | -1.25 | 0.72 | 0.47 | 0.72 | 0.47 | 0.72 | 0.47 |
| 2015 | -0.53 | 0.80 | 0.61 | 0.80 | 0.61 | 0.80 | 0.61 |
| 2016 | 0.21 | -0.64 | -0.85 | -0.64 | -0.85 | -0.64 | -0.85 |
| 2017 | 0.06 | 1.23 | 1.03 | 1.23 | 1.03 | 1.23 | 1.03 |
| 2018 | 0.77 | 3.04 | 2.87 | 3.04 | 2.87 | 3.04 | 2.87 |
| 2019 | 0.69 | 0.68 | 0.49 | 0.68 | 0.49 | 0.68 | 0.49 |
| 2020 | -0.27 | 1.12 | 0.95 | 1.12 | 0.95 | 1.12 | 0.95 |
| 2021 | -2.31 | -0.36 | -0.51 | -0.36 | -0.51 | -0.36 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: -102% of the gross P&L (47% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 2.32% against 2.63%).
- Against the market: long side 0.12% a year (Sharpe 0.07), short side 2.50% (Sharpe 0.55; positive = its names lagged the market); long share 4%. Raw: long 7.99%, short -5.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 1.88% | 0.62 | 0.44 |
| mid | 4% | 0.11% | 0.04 | 0.31 |
| high | 25% | 0.65% | 0.30 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.433% | -16.5% | 985 |
| CWEI@2004-01-02 |  | -0.397% | -15.1% | 1340 |
| IRTC@2016-10-20 | IRTC | -0.365% | -13.8% | 1048 |
| TSLA@2010-06-29 | TSLA | -0.326% | -12.4% | 2517 |
| FLR@2004-01-02 | FLR | -0.254% | -9.6% | 2517 |
| XON@2013-08-08 |  | 0.252% | 9.6% | 1343 |
| DXC@2017-04-03 | DXC | 0.250% | 9.5% | 946 |
| AEGR@2010-10-22 | AEGR | 0.239% | 9.1% | 817 |
| ESI@2004-01-02 | ESI | 0.232% | 8.8% | 691 |
| CRS@2004-01-02 | CRS | -0.230% | -8.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.03677 | 64.9% | -2.3855% | -9.1% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.03233 | -36.9% | 1.1931% | 4.5% |  |
| 2019-03-01 | XON@2013-08-08 | XON | -0.03152 | -36.5% | 1.1508% | 4.4% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.02378 | -48.0% | 1.1414% | 4.3% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.02005 | 52.4% | -1.0503% | -4.0% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.01357 | 76.2% | -1.0335% | -3.9% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.02009 | -49.9% | 1.0030% | 3.8% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.02295 | -41.2% | 0.9444% | 3.6% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | -0.02160 | -42.6% | 0.9197% | 3.5% |  |
| 2021-09-14 | MWK@2019-06-12 | ATER | -0.02278 | -39.0% | 0.8896% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.24 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **40,728**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
