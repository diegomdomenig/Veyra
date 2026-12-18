# r2_fl28_rare_item_reaction_drift__z1

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; only reactions with |z0| >= 1; held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.10 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.10 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -365% / 18% / 136% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -1.31 |
| annual return, net of 5 bps | -0.85% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / 0.30% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | -0.05 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.26 | -0.40 |
| residual Sharpe after momentum and reversal | 0.10 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | -0.01 |
| rank IC x 100 | 0.14 | -0.06 |
| IC t-stat | 1.11 | -0.45 |
| P&L t-stat, gross, unsmoothed | -0.84 | -1.31 |
| Sharpe, gross, best-net half-life | -0.06 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 | -0.74 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.06 | **0.10** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | -0.26 | -0.18 | 0.00 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.03 | -0.00 | -0.00 | -0.03 | -0.01 | -0.06 | 0.02 | -0.07 | -0.03 | 0.05 | 0.04 | 0.03 | 0.05 | -0.03 | 0.01 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.11 | -0.26 | -4.39% | 3.61% | 28.6% |
| 2 | -1.59 | -0.14 | -3.06% | 2.55% | 20.2% |
| 5 | -1.34 | -0.06 | -2.27% | 1.92% | 15.2% |
| 10 | -1.06 | 0.02 | -1.58% | 1.36% | 10.8% |
| 20 | -0.81 | 0.06 | -1.08% | 0.91% | 7.2% |
| 40 | -0.72 | -0.01 | -0.89% | 0.63% | 5.0% |
| 60 | -0.69 | -0.06 | -0.85% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | -0.04 | 0.01 | 0.04 | 0.08 | 0.02 | -0.05 | 0.04 | 0.02 | 0.02 | -0.02 | 0.04 | 0.05 | 0.06 | 0.07 | 0.10 | 0.11 | 0.17 | 0.34 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.55 | -1.52 | 0.24 | -1.65 | -1.68 | -2.39 |
| 2013 | 0.29 | 1.35 | 0.34 | -0.27 | -2.43 | 1.41 | 0.67 |
| 2014 | 0.11 | -1.05 | -2.10 | -0.30 | -2.78 | -0.63 | -1.39 |
| 2015 | -0.35 | -1.29 | -2.22 | -1.40 | -3.43 | -1.27 | -1.94 |
| 2016 | 0.38 | 0.59 | -0.19 | 0.49 | -1.37 | 0.21 | -0.41 |
| 2017 | -0.08 | 0.90 | -0.06 | -0.11 | -2.05 | 1.15 | 0.48 |
| 2018 | -0.02 | 2.01 | 1.01 | 1.15 | -0.86 | 1.24 | 0.49 |
| 2019 | 1.17 | -1.01 | -1.81 | -0.34 | -2.02 | -1.43 | -2.02 |
| 2020 | 0.31 | 0.60 | -0.06 | -0.54 | -1.98 | 0.45 | -0.03 |
| 2021 | -0.20 | -0.93 | -1.77 | -1.29 | -2.99 | -0.03 | -0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.06

- Top 1% of name-days: -365% of the gross P&L (18% of the absolute contributions); top 10 names: 136%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.13% against 0.08%).
- Against the market: long side -0.43% a year (Sharpe -0.40), short side 0.52% (Sharpe 0.49; positive = its names lagged the market); long share -502%. Raw: long 7.42%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -427% | -0.33% | -0.39 | 0.30 |
| mid | 478% | 0.37% | 0.44 | 0.32 |
| high | 49% | 0.04% | 0.05 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -0.085% | -108.8% | 695 |
| GME@2004-01-02 | GME | 0.079% | 100.5% | 2285 |
| LCC@2005-09-27 | AAL | 0.057% | 73.5% | 2516 |
| NVAX@2004-01-02 | NVAX | 0.052% | 66.1% | 985 |
| SPB@2010-03-18 | SPB | 0.050% | 63.5% | 2517 |
| PACB@2010-10-27 | PACB | -0.048% | -61.4% | 881 |
| CWEI@2004-01-02 |  | 0.046% | 58.5% | 1340 |
| AUXL@2004-07-23 |  | -0.044% | -56.4% | 775 |
| TDW@2004-01-02 | TDW | 0.044% | 56.3% | 1465 |
| TGTX@2013-05-30 | TGTX | -0.044% | -56.2% | 1579 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00221 | 134.8% | 0.2983% | 38.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00348 | -81.2% | 0.2827% | 36.2% | yes |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00338 | 70.5% | -0.2385% | -30.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00275 | -85.4% | -0.2344% | -30.0% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00210 | 92.7% | 0.1946% | 24.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00082 | 230.9% | -0.1893% | -24.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00215 | 87.7% | -0.1882% | -24.1% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.00464 | 37.5% | 0.1739% | 22.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00178 | 96.0% | -0.1708% | -21.9% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.00361 | -44.4% | -0.1606% | -20.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.26

- Top 1% of name-days: 117% of the gross P&L (32% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.43% against -0.53%).
- Against the market: long side -0.74% a year (Sharpe -0.44), short side 0.21% (Sharpe 0.12; positive = its names lagged the market); long share 140%. Raw: long 7.09%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | -0.56% | -0.41 | 0.30 |
| mid | -49% | 0.26% | 0.18 | 0.32 |
| high | 45% | -0.24% | -0.19 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.126% | -23.7% | 2285 |
| VVUS@2004-01-02 | VVUS | 0.094% | -17.8% | 628 |
| UAUA@2006-02-02 | UAL | 0.073% | -13.7% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.072% | 13.5% | 695 |
| LNG@2004-01-02 | LNG | 0.071% | -13.3% | 2517 |
| CWEI@2004-01-02 |  | 0.068% | -12.8% | 1340 |
| NBR@2004-01-02 | NBR | -0.067% | 12.6% | 2078 |
| CHGO@2004-01-02 | BJRI | -0.064% | 12.1% | 2517 |
| ATRA@2014-10-16 | ATRA | 0.062% | -11.6% | 1574 |
| RIG@2004-01-02 | RIG | 0.060% | -11.3% | 1950 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00397 | 172.2% | -0.6840% | 12.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00669 | -81.2% | 0.5427% | -10.2% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00597 | 74.6% | -0.4456% | 8.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00330 | 134.8% | 0.4454% | -8.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00489 | -85.4% | -0.4171% | 7.9% | yes |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00521 | 77.5% | 0.4042% | -7.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00419 | 96.0% | -0.4018% | 7.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00458 | 87.0% | 0.3988% | -7.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00438 | 87.7% | -0.3844% | 7.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00406 | 92.7% | 0.3761% | -7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.05 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **22,332**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
