# r2_fl28_rare_item_reaction_drift__z

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; held sessions t0+1 .. t0+10; z-transformed (the weight sizes the bet).

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.22 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.29 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 19% / 32% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 2.03 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.99 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / 0.35% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.10 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | 0.11 | -0.03 |
| residual Sharpe after momentum and reversal | 0.22 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.20 |
| rank IC x 100 | 0.19 | 0.07 |
| IC t-stat | 2.03 | 0.81 |
| P&L t-stat, gross, unsmoothed | 0.35 | -0.08 |
| Sharpe, gross, best-net half-life | -0.00 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.76 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.21 | **0.22** | 0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.11 | 0.19 | 0.00 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | 0.00 | 0.01 | -0.02 | -0.03 | 0.00 | -0.01 | 0.02 | -0.04 | 0.01 | 0.02 | 0.01 | 0.02 | 0.01 | 0.01 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.14 | 0.11 | -3.71% | 3.65% | 28.9% |
| 2 | -1.55 | 0.20 | -2.48% | 2.55% | 20.2% |
| 5 | -1.28 | 0.19 | -1.89% | 1.92% | 15.2% |
| 10 | -0.99 | 0.21 | -1.34% | 1.38% | 10.9% |
| 20 | -0.76 | 0.18 | -0.97% | 0.94% | 7.5% |
| 40 | -0.69 | 0.06 | -0.84% | 0.67% | 5.3% |
| 60 | -0.67 | -0.00 | -0.82% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.07 | 0.13 | 0.11 | 0.09 | 0.05 | 0.09 | 0.16 | 0.10 | 0.07 | 0.03 | 0.08 | 0.09 | 0.11 | 0.12 | 0.14 | 0.06 | 0.10 | 0.15 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | -0.68 | -2.03 | -0.47 | -2.97 | -2.31 | -3.09 |
| 2013 | 0.38 | 0.65 | -0.70 | -0.13 | -2.75 | 0.18 | -0.59 |
| 2014 | 0.22 | 0.15 | -1.27 | 1.11 | -1.85 | 0.67 | -0.10 |
| 2015 | -0.14 | -0.36 | -1.67 | -1.09 | -3.55 | -0.17 | -0.93 |
| 2016 | 0.43 | 1.22 | 0.08 | 1.58 | -0.72 | 0.45 | -0.19 |
| 2017 | -0.06 | 0.48 | -0.90 | -0.07 | -2.47 | 1.42 | 0.70 |
| 2018 | 0.23 | 2.99 | 1.75 | 2.11 | -0.24 | 1.51 | 0.78 |
| 2019 | 1.04 | -1.00 | -2.24 | -0.20 | -2.42 | -1.93 | -2.60 |
| 2020 | 0.22 | 0.03 | -0.80 | -0.41 | -1.99 | 0.43 | -0.08 |
| 2021 | -0.48 | -1.30 | -2.46 | -0.87 | -2.95 | -0.48 | -1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.21

- Top 1% of name-days: 7% of the gross P&L (19% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.38% against 0.28%).
- Against the market: long side -0.29% a year (Sharpe -0.26), short side 0.57% (Sharpe 0.49; positive = its names lagged the market); long share -107%. Raw: long 7.56%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -79% | -0.22% | -0.26 | 0.30 |
| mid | 247% | 0.70% | 0.80 | 0.32 |
| high | -69% | -0.19% | -0.23 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -0.073% | -25.8% | 695 |
| LCC@2005-09-27 | AAL | 0.062% | 21.9% | 2516 |
| LC@2014-12-11 | LC | 0.060% | 21.1% | 819 |
| CD@2004-01-02 | CAR | -0.059% | -20.7% | 2517 |
| ADS@2004-01-02 | ADS | -0.052% | -18.2% | 2517 |
| CWEI@2004-01-02 |  | 0.052% | 18.2% | 1340 |
| TDW@2004-01-02 | TDW | 0.051% | 18.0% | 1465 |
| LXU@2004-01-02 | LXU | -0.050% | -17.4% | 1592 |
| NVAX@2004-01-02 | NVAX | 0.049% | 17.4% | 985 |
| RPTP@2009-10-27 | RPTP | 0.049% | 17.2% | 587 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00415 | -85.4% | -0.3539% | -12.5% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00339 | 87.7% | -0.2976% | -10.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00302 | 92.6% | -0.2793% | -9.8% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.00522 | -44.4% | -0.2320% | -8.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00322 | 70.5% | -0.2268% | -8.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00222 | 98.0% | -0.2176% | -7.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00254 | -81.2% | 0.2058% | 7.3% | yes |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00326 | -62.3% | -0.2032% | -7.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00187 | 108.3% | -0.2030% | -7.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00177 | 103.9% | -0.1835% | -6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -4% of the gross P&L (27% of the absolute contributions); top 10 names: -138%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.36% against 0.19%).
- Against the market: long side -0.32% a year (Sharpe -0.22), short side 0.51% (Sharpe 0.33; positive = its names lagged the market); long share -166%. Raw: long 7.51%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -164% | -0.31% | -0.27 | 0.30 |
| mid | 283% | 0.53% | 0.46 | 0.32 |
| high | -19% | -0.04% | -0.04 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.074% | 39.5% | 1340 |
| ZGNX@2010-11-23 | ZGNX | -0.071% | -37.5% | 1574 |
| DK@2006-05-04 | DK | -0.070% | -37.1% | 2517 |
| CHGO@2004-01-02 | BJRI | -0.067% | -35.7% | 2517 |
| ADS@2004-01-02 | ADS | -0.067% | -35.5% | 2517 |
| VVUS@2004-01-02 | VVUS | 0.060% | 31.8% | 628 |
| BLUE@2013-06-19 | BLUE | -0.059% | -31.3% | 1868 |
| NXST@2004-01-02 | NXST | -0.058% | -30.7% | 2162 |
| THRX@2004-10-05 | INVA | -0.058% | -30.7% | 2517 |
| TDW@2004-01-02 | TDW | 0.056% | 29.8% | 1465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00403 | 172.2% | -0.6934% | -36.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00487 | -85.4% | -0.4158% | -22.1% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00453 | 87.7% | -0.3970% | -21.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00507 | 74.6% | -0.3778% | -20.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00453 | 76.3% | -0.3457% | -18.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00380 | 87.0% | 0.3310% | 17.6% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00462 | 70.5% | -0.3260% | -17.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00391 | -81.2% | 0.3171% | 16.9% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00298 | 103.9% | -0.3098% | -16.5% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00509 | -57.8% | 0.2942% | 15.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.17 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **21,968**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
