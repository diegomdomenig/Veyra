# r2_xs51_insider_vs_short__ctr_bear_z_large

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored; w = 1, k = 2, H = 40; position inputs where at least half the universe has u (2018 on), flow inputs before; traded in the more liquid half of the universe only (63-session dollar volume through t-1).

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.08 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.79 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 126% / 20% / 46% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.42 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0041 / -1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.47 |
| annual return, net of 5 bps | 0.97% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.94% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.88 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.39 | 0.46 |
| residual Sharpe after momentum and reversal | 1.08 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.69 |
| rank IC x 100 | 0.21 | 0.21 |
| IC t-stat | 1.42 | 1.50 |
| P&L t-stat, gross, unsmoothed | 1.11 | 1.30 |
| Sharpe, gross, best-net half-life | 0.96 | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.96 | **1.08** | -0.03 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.39 | 0.52 | -0.04 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.00 | 0.07 | 0.03 | -0.00 | 0.04 | -0.12 | 0.10 | -0.06 | -0.02 | -0.02 | -0.05 | -0.13 | -0.11 | -0.06 | 0.08 | 0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.39 | -1.49% | 2.08% | 16.5% |
| 2 | -0.40 | 0.34 | -0.82% | 1.28% | 10.1% |
| 5 | -0.25 | 0.37 | -0.49% | 0.95% | 7.5% |
| 10 | -0.06 | 0.48 | -0.10% | 0.72% | 5.7% |
| 20 | 0.23 | 0.69 | 0.39% | 0.54% | 4.3% |
| 40 | 0.49 | 0.89 | 0.82% | 0.41% | 3.2% |
| 60 | 0.59 | 0.96 | 0.97% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.19 | 0.22 | 0.22 | 0.21 | 0.22 | 0.20 | 0.21 | 0.21 | 0.22 | 0.20 | 0.26 | 0.25 | 0.24 | 0.25 | 0.30 | 0.29 | 0.32 | 0.33 | 0.34 |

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
| 2018 | -0.03 | 2.12 | 1.72 | 0.10 | -1.09 | 2.12 | 1.72 |
| 2019 | 0.64 | 2.06 | 1.66 | 1.80 | 0.61 | 2.06 | 1.66 |
| 2020 | 0.78 | 1.19 | 0.86 | 1.71 | 0.97 | 1.19 | 0.86 |
| 2021 | 0.12 | -0.90 | -1.22 | -2.74 | -3.50 | -0.90 | -1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.96

- Top 1% of name-days: 126% of the gross P&L (20% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.24% against 1.57%).
- Against the market: long side 0.65% a year (Sharpe 0.36), short side 0.94% (Sharpe 0.47; positive = its names lagged the market); long share 41%. Raw: long 8.51%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.07% | 0.63 | 0.01 |
| mid | 61% | 0.96% | 0.82 | 0.32 |
| high | 35% | 0.55% | 0.39 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.168% | 10.7% | 335 |
| AVII@2004-01-02 | SRPT | 0.158% | 10.1% | 2327 |
| TDG@2006-03-15 | TDG | 0.115% | 7.3% | 2517 |
| MARA@2014-07-28 | MARA | -0.113% | -7.2% | 250 |
| MNK@2013-07-01 | MNK | 0.100% | 6.4% | 1301 |
| OPK@2007-06-13 | OPK | 0.099% | 6.3% | 1141 |
| SGEN@2004-01-02 | SGEN | 0.097% | 6.2% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.092% | 5.9% | 2197 |
| IMMU@2004-01-02 |  | 0.087% | 5.5% | 775 |
| FAST@2004-01-02 | FAST | -0.085% | -5.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00556 | 199.7% | 1.1097% | 7.1% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.01077 | 42.4% | -0.4565% | -2.9% |  |
| 2021-02-23 | WKHS@2016-01-07 | WKHS | -0.00936 | -47.5% | 0.4442% | 2.8% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00727 | -50.5% | 0.3669% | 2.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00374 | 98.0% | 0.3666% | 2.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00564 | -64.1% | 0.3619% | 2.3% |  |
| 2021-01-26 | WKHS@2016-01-07 | WKHS | -0.01161 | 30.2% | -0.3509% | -2.2% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00679 | 48.3% | 0.3280% | 2.1% |  |
| 2021-03-01 | MARA@2014-07-28 | MARA | -0.01183 | 27.7% | -0.3276% | -2.1% |  |
| 2021-02-23 | MARA@2014-07-28 | MARA | -0.01243 | -23.0% | 0.2864% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: 106% of the gross P&L (24% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.80% against 0.84%).
- Against the market: long side -0.06% a year (Sharpe -0.03), short side 0.90% (Sharpe 0.33; positive = its names lagged the market); long share -7%. Raw: long 7.81%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 143% | 1.20% | 0.77 | 0.30 |
| high | -43% | -0.36% | -0.20 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.218% | -25.9% | 2249 |
| AVII@2004-01-02 | SRPT | 0.174% | 20.7% | 2225 |
| Z@2011-07-20 | Z | -0.098% | -11.6% | 2390 |
| SGMS@2004-01-02 | SGMS | 0.095% | 11.3% | 735 |
| RUBI@2014-04-02 | MGNI | -0.095% | -11.3% | 272 |
| AMC@2013-12-18 | AMC | -0.094% | -11.2% | 559 |
| NVTA@2015-02-12 | NVTA | -0.094% | -11.2% | 699 |
| AM@2014-11-05 | AM | 0.093% | 11.1% | 275 |
| WKHS@2016-01-07 | WKHS | -0.091% | -10.9% | 356 |
| DAR@2004-01-02 | DAR | -0.088% | -10.4% | 628 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00714 | 199.7% | 1.4256% | 17.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01031 | 134.8% | -1.3895% | -16.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01036 | 92.7% | -0.9609% | -11.4% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00963 | 67.6% | 0.6511% | 7.8% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01044 | 51.1% | -0.5331% | -6.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00498 | 95.2% | -0.4745% | -5.6% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.01036 | -42.8% | 0.4440% | 5.3% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.00973 | -44.3% | 0.4310% | 5.1% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00762 | 54.5% | -0.4148% | -4.9% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00642 | -64.1% | 0.4115% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.02 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **67,139**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
