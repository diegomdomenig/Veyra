# r2_fl28_rare_item_reaction_drift__univ

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; rarity from the universe's base rate of the item only (the firm's own habit ignored); held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.13 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.02 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 275% / 15% / 185% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.25 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | -0.0009 / -1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.00% / 0.17% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.11 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.10 | 0.01 |
| residual Sharpe after momentum and reversal | 0.13 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | -0.05 |
| rank IC x 100 | 0.11 | 0.03 |
| IC t-stat | 1.25 | 0.36 |
| P&L t-stat, gross, unsmoothed | 0.33 | 0.03 |
| Sharpe, gross, best-net half-life | 0.13 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.62 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.16 | **0.13** | -0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.10 | 0.12 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.02 | 0.00 | -0.03 | 0.00 | -0.01 | -0.03 | -0.05 | -0.04 | -0.00 | 0.02 | 0.04 | 0.02 | 0.06 | 0.01 | 0.01 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.57 | 0.10 | -3.50% | 3.39% | 26.9% |
| 2 | -2.05 | 0.07 | -2.64% | 2.49% | 19.8% |
| 5 | -1.83 | 0.02 | -2.16% | 1.93% | 15.3% |
| 10 | -1.46 | 0.07 | -1.59% | 1.42% | 11.2% |
| 20 | -1.03 | 0.15 | -1.09% | 1.00% | 8.0% |
| 40 | -0.74 | 0.16 | -0.81% | 0.73% | 5.8% |
| 60 | -0.65 | 0.13 | -0.73% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | -0.08 | -0.00 | -0.03 | -0.01 | -0.07 | -0.03 | 0.01 | 0.05 | 0.04 | 0.01 | 0.07 | 0.10 | 0.08 | 0.08 | 0.13 | 0.03 | 0.05 | 0.11 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -1.18 | -2.30 | -0.90 | -3.90 | -1.22 | -2.22 |
| 2013 | 0.23 | -0.08 | -1.18 | -0.27 | -3.42 | -0.39 | -1.34 |
| 2014 | 0.26 | 0.93 | -0.11 | 2.48 | -0.66 | 0.79 | -0.10 |
| 2015 | -0.20 | 0.63 | -0.29 | -1.64 | -4.45 | 0.83 | 0.03 |
| 2016 | 0.31 | 0.51 | -0.46 | 2.27 | -0.69 | 0.34 | -0.51 |
| 2017 | 0.09 | 0.39 | -0.62 | -0.69 | -3.57 | 0.40 | -0.47 |
| 2018 | 0.07 | 1.02 | 0.13 | 0.35 | -2.40 | 0.87 | 0.09 |
| 2019 | 0.41 | -1.93 | -2.85 | -1.87 | -4.43 | -2.10 | -2.93 |
| 2020 | -0.09 | 1.09 | 0.45 | 0.13 | -1.89 | 1.16 | 0.61 |
| 2021 | 0.08 | -0.42 | -1.29 | 1.37 | -0.99 | -0.30 | -1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.16

- Top 1% of name-days: 275% of the gross P&L (15% of the absolute contributions); top 10 names: 185%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.02% against 0.18%).
- Against the market: long side -0.08% a year (Sharpe -0.10), short side 0.26% (Sharpe 0.34; positive = its names lagged the market); long share -42%. Raw: long 7.77%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 0.16% | 0.22 | 0.31 |
| mid | 107% | 0.19% | 0.22 | 0.32 |
| high | -98% | -0.17% | -0.24 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.088% | 50.0% | 985 |
| GME@2004-01-02 | GME | 0.078% | 44.2% | 2285 |
| ITCI@2014-01-31 | ITCI | 0.058% | 33.0% | 1595 |
| ARRY@2004-01-02 |  | -0.042% | -23.7% | 1023 |
| NAV@2004-01-02 |  | 0.040% | 22.4% | 2411 |
| SRNE@2013-10-25 | SRNE | 0.037% | 20.8% | 885 |
| STRP@2013-08-01 |  | 0.037% | 20.7% | 565 |
| AXSM@2015-11-19 | AXSM | -0.036% | -20.4% | 695 |
| CWEI@2004-01-02 |  | 0.035% | 19.5% | 1340 |
| BOFI@2005-03-15 | AX | 0.033% | 18.6% | 2098 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00138 | 295.4% | 0.4076% | 23.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00425 | 86.9% | 0.3695% | 20.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00197 | 134.8% | 0.2655% | 15.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00203 | 92.6% | -0.1882% | -10.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00215 | -81.2% | 0.1749% | 9.9% | yes |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.00467 | 37.5% | 0.1749% | 9.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00189 | 92.7% | 0.1748% | 9.9% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | 0.00377 | 42.4% | 0.1600% | 9.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 130.4% | 0.1568% | 8.9% |  |
| 2020-08-10 | SRNE@2013-10-25 | SRNE | 0.00492 | 30.5% | 0.1501% | 8.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: 330% of the gross P&L (19% of the absolute contributions); top 10 names: 122%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.07% against 0.14%).
- Against the market: long side -0.28% a year (Sharpe -0.24), short side 0.41% (Sharpe 0.35; positive = its names lagged the market); long share -213%. Raw: long 7.57%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -66% | -0.09% | -0.10 | 0.30 |
| mid | 164% | 0.23% | 0.24 | 0.32 |
| high | 1% | 0.00% | 0.00 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.090% | 65.7% | 2285 |
| MGNX@2013-10-10 | MGNX | 0.065% | 47.6% | 1742 |
| NVAX@2004-01-02 | NVAX | 0.051% | 37.3% | 985 |
| PATK@2004-01-02 | PATK | -0.047% | -34.0% | 1491 |
| CWEI@2004-01-02 |  | 0.047% | 34.0% | 1340 |
| AAOI@2013-09-26 | AAOI | 0.046% | 33.4% | 1553 |
| SRNE@2013-10-25 | SRNE | 0.044% | 32.1% | 885 |
| PCG@2004-01-02 | PCG | -0.043% | -31.6% | 2517 |
| OCN@2004-01-02 | OCN | -0.043% | -31.6% | 1125 |
| FCX@2004-01-02 | FCX | -0.042% | -30.7% | 2497 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00164 | 230.9% | 0.3797% | 27.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00212 | 172.2% | -0.3656% | -26.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00218 | 130.4% | 0.2839% | 20.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00198 | 134.8% | 0.2672% | 19.4% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00275 | 81.4% | -0.2238% | -16.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00240 | 92.7% | 0.2227% | 16.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00209 | 103.9% | -0.2170% | -15.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00253 | -81.2% | 0.2057% | 15.0% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00214 | 96.0% | -0.2056% | -15.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00209 | 87.7% | -0.1833% | -13.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.15 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **22,220**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
