# r2_pr17_predicted_jump_premium__annual_w5

As __annual with a tighter window, -5..+2.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 234% / 23% / 22% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.68 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -1.26 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / -0.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.66 |
| residual Sharpe after momentum and reversal | 0.64 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.59 |
| rank IC x 100 | -0.05 | -0.12 |
| IC t-stat | -0.36 | -0.98 |
| P&L t-stat, gross, unsmoothed | 2.09 | 1.88 |
| Sharpe, gross, best-net half-life | 0.18 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.64** | 0.02 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.72 | 0.64 | 0.02 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.11 | -0.05 | 0.00 | 0.01 | 0.10 | -0.12 | -0.05 | -0.25 | 0.08 | 0.04 | 0.04 | 0.16 | 0.05 | -0.10 | 0.12 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.68 | 0.72 | -3.17% | 4.26% | 33.8% |
| 2 | -1.36 | 0.43 | -2.42% | 2.94% | 23.3% |
| 5 | -1.40 | 0.13 | -2.16% | 2.12% | 16.8% |
| 10 | -1.36 | -0.06 | -1.91% | 1.58% | 12.6% |
| 20 | -1.14 | -0.09 | -1.57% | 1.19% | 9.5% |
| 40 | -0.72 | 0.07 | -1.04% | 0.90% | 7.1% |
| 60 | -0.48 | 0.18 | -0.73% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.08 | -0.06 | -0.13 | -0.19 | -0.17 | -0.14 | -0.20 | -0.24 | -0.16 | -0.00 | -0.08 | -0.08 | -0.14 | -0.09 | -0.05 | -0.18 | -0.10 | -0.08 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.93 | -0.94 | 1.93 | -0.94 | -0.55 | -1.33 |
| 2013 | 0.14 | -1.28 | -4.56 | -1.28 | -4.56 | 0.71 | -0.18 |
| 2014 | 0.29 | 1.16 | -1.77 | 1.16 | -1.77 | -0.10 | -0.92 |
| 2015 | 0.12 | 0.43 | -2.11 | 0.43 | -2.11 | 0.46 | -0.16 |
| 2016 | 0.33 | 2.53 | -0.23 | 2.53 | -0.23 | 1.43 | 0.80 |
| 2017 | -0.49 | 1.50 | -0.95 | 1.50 | -0.95 | 0.15 | -0.64 |
| 2018 | -0.49 | -0.53 | -3.06 | -0.53 | -3.06 | -1.39 | -2.15 |
| 2019 | -0.52 | -0.07 | -2.63 | -0.07 | -2.63 | -0.84 | -1.61 |
| 2020 | -0.06 | 1.68 | 0.12 | 1.68 | 0.12 | -0.65 | -1.12 |
| 2021 | -0.12 | -0.52 | -2.65 | -0.52 | -2.65 | 2.19 | 1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 234% of the gross P&L (23% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.15% against 1.34%).
- Against the market: long side 1.76% a year (Sharpe 0.86), short side -0.37% (Sharpe -0.38; positive = its names lagged the market); long share 127%. Raw: long 9.55%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.68% | 0.50 | 0.31 |
| mid | 31% | 0.41% | 0.37 | 0.33 |
| high | 19% | 0.25% | 0.24 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOV@2004-01-02 | MOV | 0.124% | 9.2% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.075% | -5.6% | 1730 |
| SGMS@2004-01-02 | SGMS | -0.075% | -5.6% | 2517 |
| BBBY@2004-01-02 | BBBY | -0.072% | -5.4% | 2496 |
| PLUG@2004-01-02 | PLUG | 0.072% | 5.3% | 442 |
| SAVE@2011-05-26 | SAVE | 0.066% | 4.9% | 2229 |
| BWS@2004-01-02 | CAL | 0.065% | 4.9% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.063% | 4.7% | 2517 |
| DY@2004-01-02 | DY | 0.062% | 4.6% | 2517 |
| FLXN@2014-02-12 |  | 0.061% | 4.6% | 1054 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00517 | 146.0% | 0.7555% | 5.6% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.01091 | 53.7% | 0.5862% | 4.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00465 | 121.7% | 0.5652% | 4.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00409 | 124.5% | 0.5091% | 3.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00364 | 114.4% | 0.4164% | 3.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00403 | 92.4% | 0.3727% | 2.8% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00592 | 58.7% | 0.3473% | 2.6% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00457 | -69.6% | -0.3177% | -2.4% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00403 | 78.7% | 0.3174% | 2.4% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.00524 | 60.2% | 0.3158% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.17 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **3,712**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
