# r2_xs51_insider_vs_short__ctr_bear_flow_z_large

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored; w = 1, k = 2, H = 40; flow inputs throughout; traded in the more liquid half of the universe only (63-session dollar volume through t-1).

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.99 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 131% / 19% / 40% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0043 / -1.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.80% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.80 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.36 | 0.45 |
| residual Sharpe after momentum and reversal | 0.99 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.64 |
| rank IC x 100 | 0.19 | 0.17 |
| IC t-stat | 1.28 | 1.23 |
| P&L t-stat, gross, unsmoothed | 1.08 | 1.40 |
| Sharpe, gross, best-net half-life | 0.85 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.85 | **0.99** | -0.05 | -0.04 | 0.03 |
| unsmoothed (h0) | 0.36 | 0.50 | -0.05 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.01 | 0.08 | 0.01 | 0.01 | 0.07 | -0.15 | 0.11 | -0.08 | -0.02 | 0.01 | -0.04 | -0.11 | -0.10 | -0.07 | 0.09 | 0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.36 | -1.62% | 2.10% | 16.7% |
| 2 | -0.47 | 0.29 | -0.91% | 1.22% | 9.7% |
| 5 | -0.29 | 0.33 | -0.54% | 0.91% | 7.2% |
| 10 | -0.10 | 0.43 | -0.18% | 0.70% | 5.6% |
| 20 | 0.14 | 0.60 | 0.24% | 0.53% | 4.2% |
| 40 | 0.38 | 0.78 | 0.62% | 0.40% | 3.2% |
| 60 | 0.48 | 0.85 | 0.78% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.17 | 0.19 | 0.19 | 0.18 | 0.18 | 0.16 | 0.18 | 0.16 | 0.18 | 0.21 | 0.29 | 0.29 | 0.27 | 0.29 | 0.31 | 0.30 | 0.34 | 0.35 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.44 | 0.09 | 0.37 | -0.68 | 0.44 | 0.09 |
| 2013 | -0.34 | 1.02 | 0.50 | 1.41 | -0.38 | 1.02 | 0.50 |
| 2014 | 0.66 | 0.53 | 0.11 | 0.10 | -1.40 | 0.53 | 0.11 |
| 2015 | 0.23 | 0.44 | 0.07 | 0.97 | -0.23 | 0.44 | 0.07 |
| 2016 | -0.63 | 1.68 | 1.35 | -0.05 | -1.16 | 1.68 | 1.35 |
| 2017 | 0.61 | 1.82 | 1.38 | 1.90 | 0.49 | 1.82 | 1.38 |
| 2018 | -0.07 | 1.62 | 1.20 | -0.38 | -1.68 | 1.62 | 1.20 |
| 2019 | 0.74 | 2.03 | 1.64 | 2.12 | 0.89 | 2.03 | 1.64 |
| 2020 | 0.61 | 1.02 | 0.67 | 1.17 | 0.27 | 1.02 | 0.67 |
| 2021 | 0.02 | -1.16 | -1.47 | -2.64 | -3.55 | -1.16 | -1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.85

- Top 1% of name-days: 131% of the gross P&L (19% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.10% against 1.38%).
- Against the market: long side 0.60% a year (Sharpe 0.34), short side 0.80% (Sharpe 0.41; positive = its names lagged the market); long share 43%. Raw: long 8.46%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.06% | 0.55 | 0.01 |
| mid | 59% | 0.81% | 0.69 | 0.32 |
| high | 37% | 0.51% | 0.38 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.159% | 11.5% | 2327 |
| BLNK@2018-02-14 | BLNK | 0.154% | 11.2% | 335 |
| TDG@2006-03-15 | TDG | 0.109% | 7.9% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.101% | 7.3% | 2197 |
| MNK@2013-07-01 | MNK | 0.099% | 7.2% | 1301 |
| OPK@2007-06-13 | OPK | 0.098% | 7.1% | 1141 |
| URI@2004-01-02 | URI | -0.094% | -6.8% | 2517 |
| SGEN@2004-01-02 | SGEN | 0.088% | 6.4% | 2517 |
| FAST@2004-01-02 | FAST | -0.086% | -6.2% | 2517 |
| MARA@2014-07-28 | MARA | -0.082% | -6.0% | 250 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00556 | 199.7% | 1.1097% | 8.0% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.01027 | 61.9% | -0.6351% | -4.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00446 | 95.2% | -0.4249% | -3.1% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00674 | -50.5% | 0.3402% | 2.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00342 | 98.0% | 0.3353% | 2.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00510 | -64.1% | 0.3270% | 2.4% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00625 | 48.3% | 0.3018% | 2.2% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | -0.00914 | 31.8% | -0.2909% | -2.1% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.00718 | -39.2% | 0.2815% | 2.0% |  |
| 2016-12-30 | OPK@2007-06-13 | OPK | -0.01453 | -18.8% | 0.2739% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 159% of the gross P&L (24% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.60% against 0.73%).
- Against the market: long side -0.31% a year (Sharpe -0.15), short side 1.03% (Sharpe 0.40; positive = its names lagged the market); long share -42%. Raw: long 7.56%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 121% | 0.88% | 0.58 | 0.30 |
| high | -21% | -0.16% | -0.10 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.176% | 24.1% | 2225 |
| AMC@2013-12-18 | AMC | -0.148% | -20.3% | 559 |
| ENPH@2012-03-30 | ENPH | -0.108% | -14.8% | 653 |
| GME@2004-01-02 | GME | -0.098% | -13.5% | 2249 |
| NVTA@2015-02-12 | NVTA | -0.095% | -13.1% | 699 |
| ACAD@2004-05-27 | ACAD | 0.085% | 11.6% | 2007 |
| URI@2004-01-02 | URI | -0.079% | -10.8% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.078% | -10.7% | 282 |
| SGEN@2004-01-02 | SGEN | 0.078% | 10.7% | 2517 |
| FAST@2004-01-02 | FAST | -0.076% | -10.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00714 | 199.7% | 1.4256% | 19.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00778 | 103.9% | -0.8082% | -11.1% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00963 | 67.6% | 0.6511% | 9.0% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00820 | 61.9% | -0.5071% | -7.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00491 | 95.2% | -0.4674% | -6.4% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.01036 | -42.8% | 0.4440% | 6.1% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00762 | 54.5% | -0.4148% | -5.7% |  |
| 2017-11-02 | KEM@2010-06-22 | KEM | -0.01150 | -35.6% | 0.4098% | 5.6% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00926 | -44.1% | -0.4084% | -5.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00600 | -64.1% | 0.3846% | 5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.04 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **67,447**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
