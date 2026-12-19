# r2_fc31_cfo_resid_10q__h10

r = SUR(cfo_q / assets[1]) minus its cross-sectional OLS fit on SUR(net_income_q / assets[1]), each session over names whose 10-Q became usable in the last 63 sessions; DECAY(r, 10) from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.77** |
| Sharpe, gross, unsmoothed | 1.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.74 / 1.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.84 / 1.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 23% / 12% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 3.49 |
| IC t-stat (Newey-West, 10 lags) | 8.66 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0166 / 8.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.24 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -5.75 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 33.4% |
| cost-model cost a year | 23.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.64% / 2.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.77 | 1.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.77 | 1.61 |
| residual Sharpe after momentum and reversal | 1.74 | 1.65 |
| Sharpe, gross, returns clipped at ±30% | 1.84 | 1.66 |
| rank IC x 100 | 0.48 | 0.44 |
| IC t-stat | 8.66 | 7.50 |
| P&L t-stat, gross, unsmoothed | 5.24 | 4.70 |
| Sharpe, gross, best-net half-life | 1.77 | 1.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.12 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.77 | **1.74** | 0.04 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.77 | 1.74 | 0.04 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | 0.05 | -0.02 | -0.01 | -0.05 | 0.05 | -0.05 | 0.02 | 0.04 | -0.06 | -0.06 | -0.07 | -0.08 | 0.10 | 0.03 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 1.77 | 0.44% | 4.21% | 33.4% |
| 2 | -0.13 | 1.10 | -0.28% | 2.44% | 19.3% |
| 5 | -0.38 | 0.86 | -0.57% | 1.65% | 13.1% |
| 10 | -0.54 | 0.59 | -0.73% | 1.29% | 10.2% |
| 20 | -0.03 | 0.67 | -0.04% | 0.63% | 5.0% |
| 40 | 0.10 | 0.64 | 0.13% | 0.48% | 3.8% |
| 60 | 0.11 | 0.60 | 0.16% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.31 | 0.25 | 0.21 | 0.22 | 0.17 | 0.14 | 0.20 | 0.14 | 0.12 | 0.12 | 0.08 | 0.12 | 0.06 | 0.07 | 0.08 | 0.08 | 0.08 | 0.14 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 3.13 | 1.01 | 3.13 | 1.01 | 3.13 | 1.01 |
| 2013 | 0.61 | 2.23 | -0.45 | 2.23 | -0.45 | 2.23 | -0.45 |
| 2014 | 0.53 | 2.44 | 0.07 | 2.44 | 0.07 | 2.44 | 0.07 |
| 2015 | 0.56 | 3.06 | 0.94 | 3.06 | 0.94 | 3.06 | 0.94 |
| 2016 | 0.63 | 3.38 | 1.70 | 3.38 | 1.70 | 3.38 | 1.70 |
| 2017 | 0.75 | 2.32 | 0.13 | 2.32 | 0.13 | 2.32 | 0.13 |
| 2018 | 0.54 | 2.41 | 0.67 | 2.41 | 0.67 | 2.41 | 0.67 |
| 2019 | 0.44 | 0.49 | -1.06 | 0.49 | -1.06 | 0.49 | -1.06 |
| 2020 | 0.14 | 1.05 | 0.17 | 1.05 | 0.17 | 1.05 | 0.17 |
| 2021 | 0.16 | 0.59 | -0.96 | 0.59 | -0.96 | 0.59 | -0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.77

- Top 1% of name-days: 37% of the gross P&L (23% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.84 (return a year 4.90% against 4.82%).
- Against the market: long side 2.64% a year (Sharpe 0.97), short side 2.16% (Sharpe 0.82; positive = its names lagged the market); long share 55%. Raw: long 8.10%, short -3.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 2.21% | 1.15 | 0.20 |
| mid | 16% | 0.78% | 0.44 | 0.21 |
| high | 38% | 1.83% | 1.10 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRAN@2011-07-22 | FRAN | -0.201% | -4.2% | 197 |
| GIII@2004-01-02 | GIII | 0.191% | 4.0% | 326 |
| PLCE@2004-01-02 | PLCE | -0.186% | -3.9% | 366 |
| DDS@2004-01-02 | DDS | 0.174% | 3.6% | 372 |
| JWN@2004-01-02 | JWN | 0.174% | 3.6% | 369 |
| LE@2014-04-07 | LE | -0.159% | -3.3% | 246 |
| CONN@2004-01-02 | CONN | 0.150% | 3.1% | 227 |
| KMRT@2004-01-02 | SHLD | 0.150% | 3.1% | 197 |
| CTRN@2005-05-18 | CTRN | 0.150% | 3.1% | 239 |
| DOMO@2018-06-29 | DOMO | 0.143% | 3.0% | 52 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01840 | 81.1% | -1.4921% | -3.1% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.04457 | 27.9% | 1.2427% | 2.6% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.03214 | 38.4% | 1.2335% | 2.6% |  |
| 2016-09-21 | CONN@2004-01-02 | CONN | 0.05320 | 16.9% | 0.9007% | 1.9% |  |
| 2020-06-01 | MYOV@2016-10-27 | MYOV | 0.02290 | 38.2% | 0.8748% | 1.8% |  |
| 2018-10-24 | CE@2005-01-21 | CE | 0.11784 | -6.7% | -0.7924% | -1.6% |  |
| 2020-03-24 | FLXN@2014-02-12 | FLXN | -0.02219 | 30.9% | -0.6861% | -1.4% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.01173 | 58.4% | -0.6851% | -1.4% |  |
| 2020-04-07 | GIII@2004-01-02 | GIII | 0.02876 | 23.3% | 0.6698% | 1.4% |  |
| 2020-04-06 | GIII@2004-01-02 | GIII | 0.02114 | 30.8% | 0.6514% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.32 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **74,461**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
