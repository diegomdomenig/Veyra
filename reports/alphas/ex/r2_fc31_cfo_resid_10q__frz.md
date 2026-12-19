# r2_fc31_cfo_resid_10q__frz

r = SUR(cfo_q / assets[1]) minus its cross-sectional OLS fit on SUR(net_income_q / assets[1]), each session over names whose 10-Q became usable in the last 63 sessions, taken on the 10-Q's first session and kept (not re-fitted each session); DECAY 20; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.17** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.14 / 1.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 22% / 9% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 2.39 |
| IC t-stat (Newey-West, 10 lags) | 6.34 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 4.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.17 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.17 | 0.75 |
| residual Sharpe after momentum and reversal | 1.14 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.77 |
| rank IC x 100 | 0.33 | 0.33 |
| IC t-stat | 6.34 | 6.21 |
| P&L t-stat, gross, unsmoothed | 3.59 | 2.28 |
| Sharpe, gross, best-net half-life | 0.56 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.17 | **1.14** | 0.05 | -0.00 | 0.01 |
| unsmoothed (h0) | 1.17 | 1.14 | 0.05 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | 0.01 | -0.01 | -0.01 | -0.13 | 0.34 | 0.00 | 0.09 | 0.05 | -0.10 | -0.12 | -0.01 | -0.09 | 0.20 | 0.17 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 1.17 | -0.75% | 3.38% | 26.8% |
| 2 | -0.77 | 0.35 | -1.59% | 2.07% | 16.5% |
| 5 | -0.79 | 0.23 | -1.22% | 1.33% | 10.6% |
| 10 | -0.37 | 0.51 | -0.46% | 0.84% | 6.7% |
| 20 | -0.18 | 0.49 | -0.22% | 0.58% | 4.6% |
| 40 | 0.01 | 0.57 | 0.01% | 0.46% | 3.7% |
| 60 | 0.06 | 0.56 | 0.08% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.21 | 0.19 | 0.18 | 0.19 | 0.16 | 0.15 | 0.14 | 0.15 | 0.16 | 0.12 | 0.10 | 0.13 | 0.14 | 0.12 | 0.15 | 0.14 | 0.12 | 0.13 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 1.84 | 0.38 | 1.84 | 0.38 | 2.25 | 1.79 |
| 2013 | 0.39 | 0.55 | -1.43 | 0.55 | -1.43 | 0.85 | 0.12 |
| 2014 | 0.35 | 0.61 | -1.10 | 0.61 | -1.10 | 0.42 | -0.18 |
| 2015 | 0.34 | 1.57 | -0.25 | 1.57 | -0.25 | 2.37 | 1.73 |
| 2016 | 0.44 | 1.66 | 0.21 | 1.66 | 0.21 | -0.11 | -0.68 |
| 2017 | 0.49 | 2.55 | 0.95 | 2.55 | 0.95 | 0.09 | -0.42 |
| 2018 | 0.23 | 1.04 | -0.60 | 1.04 | -0.60 | 2.52 | 1.99 |
| 2019 | 0.33 | 0.81 | -0.78 | 0.81 | -0.78 | -0.65 | -1.20 |
| 2020 | 0.04 | 1.08 | 0.12 | 1.08 | 0.12 | -2.04 | -2.41 |
| 2021 | 0.35 | 0.35 | -1.11 | 0.35 | -1.11 | 1.74 | 1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.17

- Top 1% of name-days: 19% of the gross P&L (22% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 2.90% against 2.88%).
- Against the market: long side 0.55% a year (Sharpe 0.22), short side 2.29% (Sharpe 0.92; positive = its names lagged the market); long share 19%. Raw: long 7.64%, short -4.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.36% | 0.84 | 0.28 |
| mid | -2% | -0.06% | -0.04 | 0.30 |
| high | 55% | 1.57% | 1.01 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SFIX@2017-11-17 | SFIX | 0.150% | 5.2% | 171 |
| MU@2004-01-02 | MU | -0.122% | -4.2% | 740 |
| RAD@2004-01-02 | RAD | 0.122% | 4.2% | 376 |
| BKS@2004-01-02 | BKS | 0.114% | 4.0% | 479 |
| RH@2012-11-02 | RH | 0.112% | 3.9% | 552 |
| RSC@2004-01-02 | REX | -0.106% | -3.7% | 505 |
| PLCE@2004-01-02 | PLCE | -0.105% | -3.7% | 787 |
| EXPR@2010-05-13 | EXPR | -0.103% | -3.6% | 463 |
| DDS@2004-01-02 | DDS | 0.101% | 3.5% | 791 |
| JCP@2004-01-02 | JCP | 0.100% | 3.5% | 408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00968 | 81.1% | -0.7849% | -2.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00487 | 151.2% | 0.7357% | 2.6% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.01772 | 38.4% | 0.6801% | 2.4% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.02258 | 27.9% | 0.6295% | 2.2% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.02097 | 27.1% | 0.5682% | 2.0% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.02237 | 24.8% | 0.5551% | 1.9% |  |
| 2020-04-17 | LE@2014-04-07 | LE | 0.02931 | 18.8% | 0.5524% | 1.9% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.04323 | 12.2% | 0.5292% | 1.8% |  |
| 2013-01-23 | KBH@2004-01-02 | KBH | 0.05615 | 8.9% | 0.4988% | 1.7% |  |
| 2021-01-29 | AGYS@2004-01-02 | AGYS | 0.06255 | -7.4% | -0.4629% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.23 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **73,649**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
