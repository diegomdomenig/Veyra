# r2_fl28_rare_item_reaction_drift__late

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; only sessions with an 8-K accepted after the previous session's 15:30 cut-off (after-hours news); held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.63 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.67 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 136% / 21% / 13% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.38 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.32 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.41 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / 0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.56 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.41 | 0.35 |
| residual Sharpe after momentum and reversal | 0.63 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.64 |
| rank IC x 100 | 0.14 | 0.10 |
| IC t-stat | 1.38 | 1.03 |
| P&L t-stat, gross, unsmoothed | 1.27 | 1.07 |
| Sharpe, gross, best-net half-life | 0.10 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.69 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.58 | **0.63** | -0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.41 | 0.48 | 0.00 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.00 | 0.02 | 0.00 | -0.03 | -0.06 | 0.07 | 0.04 | 0.00 | -0.00 | -0.01 | -0.02 | -0.00 | -0.04 | 0.01 | 0.01 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.99 | 0.41 | -3.06% | 3.45% | 27.4% |
| 2 | -1.32 | 0.58 | -1.92% | 2.52% | 20.0% |
| 5 | -1.06 | 0.57 | -1.42% | 1.93% | 15.3% |
| 10 | -0.85 | 0.49 | -1.04% | 1.39% | 11.1% |
| 20 | -0.72 | 0.34 | -0.83% | 0.96% | 7.7% |
| 40 | -0.67 | 0.17 | -0.76% | 0.69% | 5.5% |
| 60 | -0.65 | 0.10 | -0.73% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.07 | 0.16 | 0.12 | 0.18 | 0.09 | 0.02 | 0.03 | 0.01 | -0.05 | -0.09 | -0.05 | -0.02 | -0.01 | -0.03 | 0.05 | 0.02 | 0.07 | 0.13 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -0.48 | -2.49 | -0.65 | -3.23 | -1.86 | -2.74 |
| 2013 | 0.45 | 1.32 | -0.87 | 1.81 | -1.03 | -0.39 | -1.30 |
| 2014 | -0.10 | 1.92 | -0.24 | 2.08 | -0.68 | 1.13 | 0.34 |
| 2015 | -0.26 | -1.61 | -3.63 | -2.31 | -4.90 | -0.85 | -1.67 |
| 2016 | 0.44 | 1.49 | -0.54 | 1.65 | -0.86 | -0.09 | -0.82 |
| 2017 | -0.12 | 1.42 | -0.62 | 0.90 | -1.70 | 1.27 | 0.48 |
| 2018 | 0.28 | 2.96 | 1.09 | 1.89 | -0.51 | 1.57 | 0.83 |
| 2019 | 0.48 | -0.18 | -2.09 | -0.53 | -2.96 | -1.11 | -1.86 |
| 2020 | 0.35 | 0.57 | -0.87 | 0.78 | -1.01 | 0.83 | 0.25 |
| 2021 | 0.19 | -1.25 | -3.01 | -1.15 | -3.33 | -0.19 | -0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.58

- Top 1% of name-days: 136% of the gross P&L (21% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 0.94% against 0.84%).
- Against the market: long side 0.08% a year (Sharpe 0.07), short side 0.75% (Sharpe 0.62; positive = its names lagged the market); long share 10%. Raw: long 7.94%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.02 | 0.30 |
| mid | 74% | 0.63% | 0.64 | 0.32 |
| high | 23% | 0.20% | 0.22 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GEB@2004-01-02 | INO | 0.058% | 6.9% | 1305 |
| LCI@2004-01-02 | LCI | 0.057% | 6.7% | 1639 |
| FOLD@2007-05-31 | FOLD | 0.053% | 6.3% | 1783 |
| CHGO@2004-01-02 | BJRI | -0.051% | -6.1% | 2517 |
| CD@2004-01-02 | CAR | -0.051% | -6.1% | 2517 |
| CWEI@2004-01-02 |  | 0.051% | 6.1% | 1340 |
| ELY@2004-01-02 | ELY | -0.050% | -6.0% | 2517 |
| FOSL@2004-01-02 | FOSL | -0.050% | -5.9% | 2053 |
| PLT@2004-01-02 | POLY | 0.048% | 5.7% | 2517 |
| OII@2004-01-02 | OII | 0.048% | 5.7% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00177 | 230.9% | 0.4095% | 4.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00273 | 130.4% | -0.3563% | -4.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00200 | 172.2% | -0.3437% | -4.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00341 | 87.7% | -0.2993% | -3.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00261 | 103.9% | -0.2708% | -3.2% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00379 | -69.4% | -0.2631% | -3.1% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00283 | 81.4% | -0.2302% | -2.7% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | -0.00401 | 50.1% | -0.2008% | -2.4% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00269 | 71.5% | -0.1925% | -2.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00222 | -85.4% | -0.1892% | -2.2% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 120% of the gross P&L (23% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.76% against 0.64%).
- Against the market: long side 0.13% a year (Sharpe 0.10), short side 0.51% (Sharpe 0.39; positive = its names lagged the market); long share 20%. Raw: long 7.98%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.08% | -0.07 | 0.30 |
| mid | 45% | 0.29% | 0.28 | 0.32 |
| high | 67% | 0.43% | 0.45 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | 0.062% | 9.8% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.061% | -9.6% | 1574 |
| FOSL@2004-01-02 | FOSL | -0.054% | -8.5% | 2053 |
| LCI@2004-01-02 | LCI | 0.053% | 8.3% | 1639 |
| OII@2004-01-02 | OII | 0.053% | 8.3% | 2075 |
| CWEI@2004-01-02 |  | 0.053% | 8.3% | 1340 |
| MRVL@2004-01-02 | MRVL | -0.050% | -7.8% | 2517 |
| PLT@2004-01-02 | POLY | 0.049% | 7.7% | 2517 |
| CDIS@2004-01-02 | HLX | -0.049% | -7.7% | 1968 |
| VVUS@2004-01-02 | VVUS | 0.047% | 7.4% | 628 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00275 | 172.2% | -0.4738% | -7.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00202 | 230.9% | 0.4666% | 7.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00279 | 130.4% | -0.3638% | -5.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00270 | 103.9% | -0.2807% | -4.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00313 | 87.7% | -0.2745% | -4.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00302 | 81.4% | -0.2461% | -3.9% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00342 | -69.4% | -0.2370% | -3.7% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00356 | 66.3% | -0.2361% | -3.7% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00328 | 64.9% | -0.2125% | -3.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00272 | 77.5% | 0.2107% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.04 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **22,402**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
