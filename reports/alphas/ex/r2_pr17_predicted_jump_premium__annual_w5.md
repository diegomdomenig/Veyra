# r2_pr17_predicted_jump_premium__annual_w5

As __annual with a tighter window, -5..+2.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 221% / 23% / 21% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.66 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -1.44 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.66 |
| residual Sharpe after momentum and reversal | 0.66 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.60 |
| rank IC x 100 | -0.04 | -0.10 |
| IC t-stat | -0.28 | -0.83 |
| P&L t-stat, gross, unsmoothed | 2.17 | 1.90 |
| Sharpe, gross, best-net half-life | 0.05 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.66** | 0.02 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.74 | 0.66 | 0.02 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.11 | -0.07 | -0.01 | 0.01 | 0.09 | -0.13 | -0.02 | -0.26 | 0.10 | 0.05 | 0.06 | 0.15 | 0.11 | -0.11 | 0.12 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | 0.74 | -3.13% | 4.26% | 33.8% |
| 2 | -1.37 | 0.41 | -2.45% | 2.94% | 23.3% |
| 5 | -1.44 | 0.08 | -2.24% | 2.12% | 16.8% |
| 10 | -1.42 | -0.13 | -2.01% | 1.58% | 12.6% |
| 20 | -1.24 | -0.19 | -1.71% | 1.19% | 9.5% |
| 40 | -0.84 | -0.04 | -1.20% | 0.90% | 7.1% |
| 60 | -0.62 | 0.05 | -0.93% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.12 | -0.07 | -0.13 | -0.20 | -0.17 | -0.12 | -0.23 | -0.26 | -0.16 | 0.00 | -0.07 | -0.08 | -0.12 | -0.08 | -0.04 | -0.17 | -0.09 | -0.08 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 2.18 | -0.64 | 2.18 | -0.64 | -0.74 | -1.59 |
| 2013 | 0.21 | -0.70 | -4.06 | -0.70 | -4.06 | 1.11 | 0.25 |
| 2014 | 0.30 | 1.22 | -1.80 | 1.22 | -1.80 | -0.35 | -1.28 |
| 2015 | 0.10 | 0.19 | -2.39 | 0.19 | -2.39 | 0.20 | -0.46 |
| 2016 | 0.26 | 2.23 | -0.51 | 2.23 | -0.51 | 1.41 | 0.77 |
| 2017 | -0.35 | 1.67 | -0.87 | 1.67 | -0.87 | -0.15 | -0.95 |
| 2018 | -0.51 | -0.39 | -2.89 | -0.39 | -2.89 | -1.83 | -2.59 |
| 2019 | -0.52 | -0.06 | -2.57 | -0.06 | -2.57 | -1.01 | -1.77 |
| 2020 | 0.02 | 1.59 | 0.03 | 1.59 | 0.03 | -0.73 | -1.21 |
| 2021 | -0.20 | -0.65 | -2.81 | -0.65 | -2.81 | 2.06 | 1.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: 221% of the gross P&L (23% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.20% against 1.38%).
- Against the market: long side 1.72% a year (Sharpe 0.84), short side -0.30% (Sharpe -0.31; positive = its names lagged the market); long share 121%. Raw: long 9.55%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.74% | 0.53 | 0.32 |
| mid | 28% | 0.38% | 0.34 | 0.33 |
| high | 19% | 0.26% | 0.25 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOV@2004-01-02 | MOV | 0.123% | 8.9% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.074% | -5.4% | 1730 |
| SGMS@2004-01-02 | SGMS | -0.071% | -5.2% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.067% | 4.9% | 379 |
| SAVE@2011-05-26 | SAVE | 0.066% | 4.8% | 2229 |
| BBBY@2004-01-02 | BBBY | -0.062% | -4.5% | 2496 |
| FLXN@2014-02-12 |  | 0.062% | 4.5% | 1054 |
| DY@2004-01-02 | DY | 0.062% | 4.5% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.061% | 4.4% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.059% | 4.3% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00507 | 146.0% | 0.7406% | 5.4% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.01112 | 53.7% | 0.5972% | 4.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00453 | 121.7% | 0.5509% | 4.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00402 | 124.5% | 0.5001% | 3.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00352 | 114.4% | 0.4022% | 2.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00392 | 92.4% | 0.3626% | 2.6% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00586 | 58.7% | 0.3436% | 2.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00412 | 78.7% | 0.3242% | 2.4% |  |
| 2018-12-26 | LE@2014-04-07 | LE | 0.02277 | 13.7% | 0.3120% | 2.3% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00437 | -69.6% | -0.3038% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.14 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **7,044**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
