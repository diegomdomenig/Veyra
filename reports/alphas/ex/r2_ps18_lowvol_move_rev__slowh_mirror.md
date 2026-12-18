# r2_ps18_lowvol_move_rev__slowh_mirror

Mirror, k = 3, slower half of slow (slow >= 1/2).

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.33** |
| Sharpe, gross, unsmoothed | 1.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.16 / 1.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.33 / 1.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.41 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.56 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.99 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 11.7% |
| cost-model cost a year | 3.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.21% / 0.38% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.33 | 1.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.33 | 1.17 |
| residual Sharpe after momentum and reversal | 1.16 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 1.33 | 1.17 |
| rank IC x 100 | 0.20 | 0.28 |
| IC t-stat | 2.41 | 2.58 |
| P&L t-stat, gross, unsmoothed | 3.56 | 3.29 |
| Sharpe, gross, best-net half-life | 0.60 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.08 |
| best-net half-life | 40 | 40 |
| style R² | 0.64 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.33 | **1.16** | 0.00 | 0.49 | 0.62 |
| unsmoothed (h0) | 1.33 | 1.16 | 0.00 | 0.49 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.28 | -0.13 | -0.11 | 0.09 | 0.13 | -0.61 | -0.36 | -0.26 | -0.25 | 0.32 | 0.37 | 0.31 | 0.27 | -0.19 | 0.64 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.99 | 1.33 | -6.90% | 9.72% | 77.1% |
| 2 | -1.22 | 1.19 | -3.03% | 5.73% | 45.5% |
| 5 | -0.62 | 1.07 | -1.55% | 3.96% | 31.4% |
| 10 | -0.26 | 1.01 | -0.64% | 2.88% | 22.9% |
| 20 | -0.07 | 0.85 | -0.18% | 2.06% | 16.3% |
| 40 | -0.05 | 0.60 | -0.14% | 1.47% | 11.7% |
| 60 | -0.09 | 0.45 | -0.24% | 1.22% | 9.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.12 | 0.03 | -0.05 | 0.01 | 0.07 | -0.06 | -0.08 | -0.08 | 0.07 | 0.14 | 0.08 | -0.00 | 0.03 | 0.02 | 0.10 | -0.00 | 0.02 | -0.08 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 4.15 | -3.91 | 4.15 | -3.91 | 1.60 | 0.65 |
| 2013 | 0.16 | 2.27 | -7.33 | 2.27 | -7.33 | 0.87 | -0.35 |
| 2014 | 0.22 | 0.47 | -6.70 | 0.47 | -6.70 | 0.25 | -0.82 |
| 2015 | 0.20 | 2.05 | -5.22 | 2.05 | -5.22 | -0.66 | -1.38 |
| 2016 | -0.14 | 0.19 | -6.05 | 0.19 | -6.05 | 1.30 | 0.25 |
| 2017 | 0.26 | 1.97 | -6.22 | 1.97 | -6.22 | 0.05 | -0.87 |
| 2018 | 0.17 | 1.02 | -5.22 | 1.02 | -5.22 | -0.30 | -1.05 |
| 2019 | 0.12 | 1.21 | -6.17 | 1.21 | -6.17 | 2.47 | 1.67 |
| 2020 | 0.41 | 2.13 | 0.33 | 2.13 | 0.33 | 0.44 | 0.14 |
| 2021 | 0.07 | 0.73 | -3.38 | 0.73 | -3.38 | 1.30 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.33

- Top 1% of name-days: 40% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 3.08% against 3.07%).
- Against the market: long side 1.69% a year (Sharpe 0.71), short side 1.39% (Sharpe 0.46; positive = its names lagged the market); long share 55%. Raw: long 9.56%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.16% | 1.00 | 0.39 |
| mid | 35% | 1.07% | 1.04 | 0.29 |
| high | 28% | 0.85% | 0.88 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBCT@2007-05-14 | PBCT | 0.038% | 1.2% | 2351 |
| UHS@2004-01-02 | UHS | 0.037% | 1.2% | 1700 |
| CVI@2007-10-23 | CVI | -0.037% | -1.2% | 1200 |
| COKE@2004-01-02 | COKE | -0.037% | -1.2% | 1799 |
| SBCF@2004-01-02 | SBCF | 0.034% | 1.1% | 1161 |
| USM@2004-01-02 | USM | 0.034% | 1.1% | 2517 |
| AMG@2004-01-02 | AMG | 0.033% | 1.1% | 1907 |
| ROLL@2005-08-10 | ROLL | 0.032% | 1.0% | 2391 |
| HOLI@2008-08-01 | HOLI | 0.030% | 1.0% | 1717 |
| NPO@2004-01-02 | NPO | 0.030% | 1.0% | 1994 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00220 | 92.6% | 0.2037% | 0.7% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00180 | 71.5% | 0.1287% | 0.4% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00197 | 62.9% | -0.1242% | -0.4% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00169 | -62.3% | -0.1052% | -0.3% |  |
| 2019-06-27 | HHCw@2010-11-05 | HHC | 0.00229 | 41.8% | 0.0956% | 0.3% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00143 | 65.4% | 0.0935% | 0.3% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00197 | 47.2% | -0.0931% | -0.3% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00183 | -48.9% | 0.0896% | 0.3% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00264 | 33.8% | -0.0892% | -0.3% |  |
| 2020-03-12 | AER@2006-11-21 | AER | -0.00269 | -32.9% | 0.0886% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.20 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **20,540**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
