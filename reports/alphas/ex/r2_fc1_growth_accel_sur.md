# r2_fc1_growth_accel_sur

Revenue acceleration G4(rev) - G4(rev)[1] over the sd of its previous 8 quarterly values (at least 4, floored), clipped +-6; held 60 sessions from the release (FC1 a).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 11% / -1% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 4.32 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 4.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / -0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.35 |
| residual Sharpe after momentum and reversal | 0.48 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.37 |
| rank IC x 100 | 0.33 | 0.36 |
| IC t-stat | 4.32 | 4.10 |
| P&L t-stat, gross, unsmoothed | 1.59 | 1.01 |
| Sharpe, gross, best-net half-life | 0.48 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.48** | 0.14 | -0.02 | 0.20 |
| unsmoothed (h0) | 0.55 | 0.48 | 0.14 | -0.02 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.11 | 0.05 | -0.02 | 0.01 | -0.07 | 0.59 | -0.03 | 0.08 | 0.18 | -0.18 | -0.19 | -0.13 | -0.07 | 0.18 | 0.42 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.55 | -0.46% | 0.96% | 7.7% |
| 2 | -0.36 | 0.30 | -0.51% | 0.69% | 5.5% |
| 5 | -0.34 | 0.20 | -0.52% | 0.58% | 4.6% |
| 10 | -0.21 | 0.24 | -0.35% | 0.49% | 3.9% |
| 20 | -0.03 | 0.37 | -0.05% | 0.45% | 3.5% |
| 40 | 0.11 | 0.46 | 0.20% | 0.41% | 3.2% |
| 60 | 0.15 | 0.48 | 0.28% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.30 | 0.29 | 0.29 | 0.28 | 0.30 | 0.28 | 0.28 | 0.27 | 0.27 | 0.28 | 0.27 | 0.28 | 0.26 | 0.27 | 0.28 | 0.26 | 0.28 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.42 | -0.59 | 0.42 | -0.59 | 2.15 | 1.73 |
| 2013 | 0.44 | 0.94 | -0.32 | 0.94 | -0.32 | 0.42 | -0.10 |
| 2014 | 0.26 | 0.50 | -0.78 | 0.50 | -0.78 | 1.40 | 0.89 |
| 2015 | 0.46 | 1.46 | 0.54 | 1.46 | 0.54 | 0.77 | 0.44 |
| 2016 | 0.36 | -0.05 | -1.22 | -0.05 | -1.22 | -0.78 | -1.17 |
| 2017 | 0.24 | 1.26 | 0.15 | 1.26 | 0.15 | 1.49 | 1.08 |
| 2018 | 0.54 | 1.36 | 0.34 | 1.36 | 0.34 | -0.75 | -1.19 |
| 2019 | 0.20 | 0.33 | -0.63 | 0.33 | -0.63 | -0.44 | -0.78 |
| 2020 | 0.10 | -0.43 | -0.98 | -0.43 | -0.98 | -0.41 | -0.61 |
| 2021 | 0.63 | 1.00 | 0.24 | 1.00 | 0.24 | 2.26 | 1.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: -50% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.75% against 0.76%).
- Against the market: long side 1.00% a year (Sharpe 0.99), short side -0.23% (Sharpe -0.24; positive = its names lagged the market); long share 130%. Raw: long 8.86%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.43% | 0.60 | 0.30 |
| mid | 39% | 0.30% | 0.41 | 0.33 |
| high | 4% | 0.03% | 0.04 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | -0.033% | -4.4% | 2327 |
| W@2014-10-02 | W | -0.033% | -4.3% | 1353 |
| SIG@2004-11-16 | SIG | 0.032% | 4.3% | 2267 |
| AIR@2004-01-02 | AIR | -0.032% | -4.2% | 2280 |
| CWEI@2004-01-02 |  | 0.032% | 4.2% | 988 |
| BLNK@2018-02-14 | BLNK | -0.032% | -4.2% | 295 |
| BE@2018-07-25 | BE | -0.030% | -3.9% | 486 |
| EDMC@2009-10-02 | EDMC | 0.030% | 3.9% | 120 |
| RUBI@2014-04-02 | MGNI | 0.029% | 3.8% | 842 |
| MRO@2004-01-02 | MRO | 0.029% | 3.8% | 2293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00141 | 151.2% | 0.2139% | 2.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00178 | 98.0% | 0.1741% | 2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00098 | 168.1% | -0.1651% | -2.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00133 | 114.4% | 0.1517% | 2.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00154 | 83.0% | -0.1279% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00090 | 134.8% | -0.1207% | -1.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00120 | 95.1% | -0.1144% | -1.5% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | 0.00205 | 55.5% | 0.1138% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00046 | 230.9% | 0.1068% | 1.4% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00125 | 85.2% | -0.1067% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.37 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **10,712**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
