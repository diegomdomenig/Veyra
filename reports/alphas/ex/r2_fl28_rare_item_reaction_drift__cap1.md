# r2_fl28_rare_item_reaction_drift__cap1

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; z0 clipped at +-1 instead of 3; held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.61 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.61 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 18% / -12% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.72 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.64 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -1.47 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / 0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.50 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.49 | 0.40 |
| residual Sharpe after momentum and reversal | 0.61 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.56 |
| rank IC x 100 | 0.22 | 0.14 |
| IC t-stat | 2.72 | 1.78 |
| P&L t-stat, gross, unsmoothed | 1.49 | 1.19 |
| Sharpe, gross, best-net half-life | 0.09 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 | -0.72 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.54 | **0.61** | -0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.49 | 0.55 | -0.00 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.01 | -0.00 | -0.03 | -0.06 | 0.00 | 0.04 | -0.02 | -0.02 | 0.00 | 0.01 | 0.00 | 0.01 | -0.02 | 0.01 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.25 | 0.49 | -3.00% | 3.40% | 27.0% |
| 2 | -1.64 | 0.54 | -2.07% | 2.50% | 19.8% |
| 5 | -1.40 | 0.46 | -1.64% | 1.93% | 15.3% |
| 10 | -1.10 | 0.41 | -1.22% | 1.42% | 11.3% |
| 20 | -0.84 | 0.32 | -0.90% | 1.00% | 8.0% |
| 40 | -0.72 | 0.17 | -0.80% | 0.74% | 5.8% |
| 60 | -0.69 | 0.09 | -0.78% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.07 | 0.09 | -0.00 | 0.09 | 0.04 | 0.04 | 0.07 | 0.02 | -0.03 | -0.07 | -0.07 | -0.03 | -0.03 | 0.01 | 0.05 | 0.06 | 0.11 | 0.17 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | -0.90 | -3.41 | -0.91 | -4.04 | -2.42 | -3.35 |
| 2013 | 0.18 | 0.98 | -1.66 | 1.07 | -2.35 | 0.55 | -0.41 |
| 2014 | 0.21 | 0.49 | -2.27 | 0.45 | -3.10 | 0.72 | -0.18 |
| 2015 | -0.10 | -0.74 | -3.00 | -0.64 | -3.48 | -0.41 | -1.24 |
| 2016 | 0.57 | 1.21 | -0.97 | 1.48 | -1.32 | -0.14 | -0.93 |
| 2017 | 0.14 | 0.66 | -1.68 | 0.15 | -2.84 | 0.53 | -0.31 |
| 2018 | 0.03 | 2.77 | 0.66 | 2.02 | -0.64 | 1.12 | 0.28 |
| 2019 | 0.53 | -0.18 | -2.21 | 0.07 | -2.53 | -0.90 | -1.68 |
| 2020 | 0.47 | 0.66 | -0.99 | 0.77 | -1.26 | 0.76 | 0.21 |
| 2021 | 0.12 | 0.27 | -1.77 | 0.30 | -2.18 | 0.49 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.54

- Top 1% of name-days: 80% of the gross P&L (18% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 0.74% against 0.68%).
- Against the market: long side -0.12% a year (Sharpe -0.11), short side 0.79% (Sharpe 0.73; positive = its names lagged the market); long share -18%. Raw: long 7.73%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.04% | -0.05 | 0.30 |
| mid | 95% | 0.64% | 0.76 | 0.32 |
| high | 11% | 0.08% | 0.10 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.053% | 7.8% | 1340 |
| LXU@2004-01-02 | LXU | -0.049% | -7.3% | 1592 |
| ADS@2004-01-02 | ADS | -0.045% | -6.6% | 2517 |
| TRN@2004-01-02 | TRN | 0.041% | 6.1% | 2517 |
| CHGO@2004-01-02 | BJRI | -0.041% | -6.0% | 2517 |
| GEB@2004-01-02 | INO | 0.040% | 6.0% | 1305 |
| TDSC@2004-01-02 | DDD | -0.040% | -5.9% | 2434 |
| HAL@2004-01-02 | HAL | 0.040% | 5.8% | 2517 |
| HOC@2004-01-02 | HFC | -0.039% | -5.8% | 2517 |
| ARIA@2004-01-02 |  | -0.039% | -5.8% | 1257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00122 | 230.9% | 0.2808% | 4.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00200 | 130.4% | -0.2610% | -3.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00150 | 172.2% | -0.2584% | -3.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00214 | 103.9% | -0.2219% | -3.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00212 | 96.0% | -0.2031% | -3.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00230 | 87.7% | -0.2021% | -3.0% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00284 | -69.4% | -0.1973% | -2.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00237 | -81.2% | 0.1925% | 2.9% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00220 | -85.4% | -0.1881% | -2.8% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00137 | 134.8% | 0.1853% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 57% of the gross P&L (19% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.71% against 0.65%).
- Against the market: long side -0.03% a year (Sharpe -0.03), short side 0.69% (Sharpe 0.59; positive = its names lagged the market); long share -5%. Raw: long 7.81%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | -0.10% | -0.11 | 0.30 |
| mid | 84% | 0.55% | 0.61 | 0.32 |
| high | 31% | 0.20% | 0.25 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| THRX@2004-10-05 | INVA | -0.049% | -7.5% | 2517 |
| CWEI@2004-01-02 |  | 0.046% | 7.1% | 1340 |
| TDW@2004-01-02 | TDW | 0.044% | 6.8% | 1465 |
| PATK@2004-01-02 | PATK | -0.044% | -6.7% | 1491 |
| PCG@2004-01-02 | PCG | 0.042% | 6.5% | 2517 |
| LXU@2004-01-02 | LXU | -0.042% | -6.4% | 1592 |
| MU@2004-01-02 | MU | 0.042% | 6.4% | 2517 |
| MNTA@2004-06-22 |  | 0.042% | 6.4% | 2224 |
| CHGO@2004-01-02 | BJRI | -0.042% | -6.4% | 2517 |
| NXST@2004-01-02 | NXST | -0.041% | -6.2% | 2162 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00199 | 172.2% | -0.3432% | -5.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00138 | 230.9% | 0.3195% | 4.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00194 | 130.4% | -0.2528% | -3.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00206 | 103.9% | -0.2139% | -3.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00242 | 81.4% | -0.1972% | -3.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00198 | 96.0% | -0.1902% | -2.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00231 | -81.2% | 0.1873% | 2.9% | yes |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00261 | -69.4% | -0.1810% | -2.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00202 | 87.7% | -0.1769% | -2.7% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00204 | 81.6% | 0.1666% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.18 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **22,962**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
