# r2_ps18_lowvol_move_rev__slow_mirror_nt

Mirror with the trade count weight, slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.40** |
| Sharpe, gross, unsmoothed | 1.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.22 / 1.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.39 / 1.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.76 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.47 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 11.2% |
| cost-model cost a year | 2.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 0.35% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.40 | 1.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.40 | 1.18 |
| residual Sharpe after momentum and reversal | 1.22 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 1.39 | 1.17 |
| rank IC x 100 | 0.14 | 0.21 |
| IC t-stat | 2.17 | 2.40 |
| P&L t-stat, gross, unsmoothed | 3.76 | 3.28 |
| Sharpe, gross, best-net half-life | 0.64 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.08 |
| best-net half-life | 40 | 40 |
| style R² | 0.58 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.40 | **1.22** | 0.00 | 0.42 | 0.55 |
| unsmoothed (h0) | 1.40 | 1.22 | 0.00 | 0.42 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.26 | -0.13 | -0.14 | 0.10 | 0.12 | -0.57 | -0.37 | -0.23 | -0.25 | 0.28 | 0.34 | 0.26 | 0.26 | -0.17 | 0.58 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.47 | 1.40 | -7.26% | 9.94% | 78.9% |
| 2 | -1.53 | 1.20 | -3.36% | 5.75% | 45.6% |
| 5 | -0.84 | 1.04 | -1.87% | 3.94% | 31.3% |
| 10 | -0.41 | 0.99 | -0.91% | 2.84% | 22.5% |
| 20 | -0.16 | 0.86 | -0.36% | 2.00% | 15.9% |
| 40 | -0.10 | 0.64 | -0.22% | 1.41% | 11.2% |
| 60 | -0.12 | 0.49 | -0.27% | 1.17% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.05 | -0.04 | -0.07 | 0.01 | 0.03 | -0.03 | -0.06 | -0.03 | 0.04 | 0.05 | 0.02 | -0.03 | 0.02 | 0.01 | 0.08 | 0.01 | 0.02 | -0.07 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 3.33 | -5.21 | 3.33 | -5.21 | 2.18 | 1.04 |
| 2013 | 0.20 | 3.62 | -6.60 | 3.62 | -6.60 | 1.50 | 0.20 |
| 2014 | 0.23 | 1.23 | -6.17 | 1.23 | -6.17 | 0.89 | -0.32 |
| 2015 | -0.00 | 1.52 | -6.54 | 1.52 | -6.54 | -0.99 | -1.82 |
| 2016 | -0.02 | 0.27 | -6.08 | 0.27 | -6.08 | 1.56 | 0.41 |
| 2017 | 0.17 | 1.35 | -7.15 | 1.35 | -7.15 | 0.20 | -0.87 |
| 2018 | 0.24 | 1.23 | -5.44 | 1.23 | -5.44 | -0.36 | -1.24 |
| 2019 | 0.09 | 1.60 | -6.35 | 1.60 | -6.35 | 2.06 | 1.17 |
| 2020 | 0.22 | 2.25 | 0.16 | 2.25 | 0.16 | 0.35 | 0.02 |
| 2021 | -0.07 | 0.45 | -4.24 | 0.45 | -4.24 | 1.02 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.40

- Top 1% of name-days: 53% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.39 (return a year 2.92% against 2.94%).
- Against the market: long side 1.65% a year (Sharpe 0.56), short side 1.30% (Sharpe 0.37; positive = its names lagged the market); long share 56%. Raw: long 9.52%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.35% | 1.16 | 0.41 |
| mid | 26% | 0.76% | 0.75 | 0.28 |
| high | 28% | 0.83% | 0.87 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROLL@2005-08-10 | ROLL | 0.048% | 1.6% | 2206 |
| SBCF@2004-01-02 | SBCF | 0.048% | 1.6% | 1078 |
| USM@2004-01-02 | USM | 0.045% | 1.5% | 1833 |
| CVI@2007-10-23 | CVI | -0.045% | -1.5% | 835 |
| FULT@2004-01-02 | FULT | 0.043% | 1.5% | 2454 |
| COKE@2004-01-02 | COKE | -0.043% | -1.5% | 1339 |
| ITT@2004-01-02 | ITT | 0.042% | 1.4% | 1363 |
| TCB@2004-01-02 |  | 0.040% | 1.4% | 1521 |
| HOMB@2006-06-23 | HOMB | 0.040% | 1.3% | 2410 |
| SLAB@2004-01-02 | SLAB | 0.037% | 1.3% | 999 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00323 | 92.6% | 0.2995% | 1.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00296 | 62.9% | -0.1864% | -0.6% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00245 | 71.5% | 0.1750% | 0.6% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00248 | 65.8% | 0.1632% | 0.6% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00318 | 47.2% | -0.1500% | -0.5% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00378 | 33.8% | -0.1279% | -0.4% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00284 | 42.1% | -0.1194% | -0.4% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00314 | 36.0% | -0.1129% | -0.4% |  |
| 2018-05-01 | COMM@2013-10-25 | COMM | 0.00398 | -27.8% | -0.1107% | -0.4% |  |
| 2020-03-18 | HAFC@2004-01-02 | HAFC | 0.00327 | -33.5% | -0.1097% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.13 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **20,120**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
