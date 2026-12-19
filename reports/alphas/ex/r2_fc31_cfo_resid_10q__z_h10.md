# r2_fc31_cfo_resid_10q__z_h10

__h10 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.77** |
| Sharpe, gross, unsmoothed | 1.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.72 / 1.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.84 / 1.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 26% / 7% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 3.24 |
| IC t-stat (Newey-West, 10 lags) | 7.95 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0154 / 7.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.32 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -5.72 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 35.9% |
| cost-model cost a year | 26.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.98% / 2.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.77 | 1.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.77 | 1.58 |
| residual Sharpe after momentum and reversal | 1.72 | 1.58 |
| Sharpe, gross, returns clipped at ±30% | 1.84 | 1.65 |
| rank IC x 100 | 0.45 | 0.44 |
| IC t-stat | 7.95 | 7.83 |
| P&L t-stat, gross, unsmoothed | 5.32 | 4.70 |
| Sharpe, gross, best-net half-life | 1.77 | 1.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.22 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.77 | **1.72** | 0.06 | 0.03 | 0.01 |
| unsmoothed (h0) | 1.77 | 1.72 | 0.06 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | 0.05 | -0.03 | 0.01 | -0.05 | 0.07 | -0.08 | 0.03 | 0.04 | -0.06 | -0.05 | -0.06 | -0.07 | 0.09 | 0.03 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 1.77 | 0.89% | 4.53% | 35.9% |
| 2 | 0.14 | 1.28 | 0.35% | 2.56% | 20.3% |
| 5 | -0.10 | 1.02 | -0.18% | 1.72% | 13.6% |
| 10 | -0.22 | 0.80 | -0.34% | 1.34% | 10.6% |
| 20 | 0.22 | 0.84 | 0.31% | 0.65% | 5.1% |
| 40 | 0.26 | 0.75 | 0.40% | 0.48% | 3.8% |
| 60 | 0.24 | 0.68 | 0.37% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.37 | 0.26 | 0.24 | 0.23 | 0.23 | 0.21 | 0.19 | 0.16 | 0.11 | 0.08 | 0.06 | 0.08 | 0.07 | 0.11 | 0.11 | 0.09 | 0.12 | 0.17 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.66 | 2.88 | 0.96 | 2.88 | 0.96 | 2.88 | 0.96 |
| 2013 | 0.38 | 1.71 | -0.88 | 1.71 | -0.88 | 1.71 | -0.88 |
| 2014 | 0.38 | 2.32 | 0.13 | 2.32 | 0.13 | 2.32 | 0.13 |
| 2015 | 0.36 | 2.98 | 1.10 | 2.98 | 1.10 | 2.98 | 1.10 |
| 2016 | 0.77 | 3.47 | 1.88 | 3.47 | 1.88 | 3.47 | 1.88 |
| 2017 | 0.78 | 3.06 | 0.93 | 3.06 | 0.93 | 3.06 | 0.93 |
| 2018 | 0.55 | 2.93 | 1.41 | 2.93 | 1.41 | 2.93 | 1.41 |
| 2019 | 0.50 | 1.13 | -0.34 | 1.13 | -0.34 | 1.13 | -0.34 |
| 2020 | 0.02 | 0.51 | -0.32 | 0.51 | -0.32 | 0.51 | -0.32 |
| 2021 | 0.22 | 0.34 | -1.01 | 0.34 | -1.01 | 0.34 | -1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.77

- Top 1% of name-days: 39% of the gross P&L (26% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.84 (return a year 5.71% against 5.59%).
- Against the market: long side 2.98% a year (Sharpe 1.00), short side 2.58% (Sharpe 0.89; positive = its names lagged the market); long share 54%. Raw: long 8.43%, short -2.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 2.80% | 1.27 | 0.20 |
| mid | 19% | 1.04% | 0.53 | 0.21 |
| high | 31% | 1.75% | 0.91 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.284% | 5.1% | 372 |
| GIII@2004-01-02 | GIII | 0.237% | 4.2% | 326 |
| LE@2014-04-07 | LE | -0.234% | -4.2% | 246 |
| FRAN@2011-07-22 | FRAN | -0.223% | -4.0% | 197 |
| CONN@2004-01-02 | CONN | 0.222% | 4.0% | 227 |
| CTRN@2005-05-18 | CTRN | 0.213% | 3.8% | 239 |
| PLCE@2004-01-02 | PLCE | -0.206% | -3.7% | 366 |
| GCO@2004-01-02 | GCO | -0.201% | -3.6% | 308 |
| FL@2004-01-02 | FL | 0.156% | 2.8% | 347 |
| DOMO@2018-06-29 | DOMO | 0.155% | 2.8% | 52 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01998 | 81.1% | -1.6199% | -2.9% |  |
| 2020-04-08 | GCO@2004-01-02 | GCO | -0.05766 | 23.9% | -1.3755% | -2.5% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.03447 | 38.4% | 1.3226% | 2.4% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.04141 | 27.9% | 1.1547% | 2.1% |  |
| 2016-09-21 | CONN@2004-01-02 | CONN | 0.06219 | 16.9% | 1.0529% | 1.9% |  |
| 2018-12-07 | MOV@2004-01-02 | MOV | 0.06323 | -13.9% | -0.8804% | -1.6% |  |
| 2020-04-07 | GCO@2004-01-02 | GCO | -0.05614 | 15.6% | -0.8738% | -1.6% |  |
| 2020-04-06 | GIII@2004-01-02 | GIII | 0.02679 | 30.8% | 0.8255% | 1.5% |  |
| 2020-04-07 | GIII@2004-01-02 | GIII | 0.03487 | 23.3% | 0.8119% | 1.5% |  |
| 2020-03-24 | FIVE@2012-07-19 | FIVE | -0.03550 | 22.5% | -0.7975% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.35 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **74,643**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
