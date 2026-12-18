# r2_ps18_lowvol_move_rev__mid_mirror

Mirror, k = 3, mid third of slow.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.48 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.39 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.30 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 15.6% |
| cost-model cost a year | 5.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 1.15% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.89 |
| residual Sharpe after momentum and reversal | 0.48 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.91 |
| rank IC x 100 | 0.12 | 0.19 |
| IC t-stat | 1.48 | 1.91 |
| P&L t-stat, gross, unsmoothed | 2.39 | 2.55 |
| Sharpe, gross, best-net half-life | 0.61 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.56 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.48** | -0.01 | 0.67 | 0.62 |
| unsmoothed (h0) | 0.91 | 0.48 | -0.01 | 0.67 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.33 | -0.06 | -0.11 | 0.08 | 0.14 | -0.45 | -0.48 | -0.18 | -0.27 | 0.25 | 0.33 | 0.28 | 0.24 | -0.13 | 0.56 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.30 | 0.91 | -7.33% | 9.97% | 79.1% |
| 2 | -1.01 | 0.82 | -3.32% | 5.78% | 45.8% |
| 5 | -0.51 | 0.78 | -1.65% | 3.92% | 31.1% |
| 10 | -0.23 | 0.74 | -0.72% | 2.80% | 22.2% |
| 20 | -0.10 | 0.61 | -0.32% | 1.96% | 15.6% |
| 40 | -0.12 | 0.40 | -0.38% | 1.39% | 11.1% |
| 60 | -0.17 | 0.27 | -0.56% | 1.17% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.07 | -0.00 | -0.02 | 0.00 | 0.04 | -0.04 | -0.09 | -0.11 | 0.03 | 0.22 | 0.07 | 0.01 | -0.08 | 0.02 | 0.06 | 0.01 | 0.04 | -0.07 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 3.73 | -2.11 | 3.73 | -2.11 | 1.42 | 0.40 |
| 2013 | 0.07 | 1.03 | -5.81 | 1.03 | -5.81 | 0.66 | -0.64 |
| 2014 | 0.06 | -0.44 | -5.98 | -0.44 | -5.98 | -0.83 | -1.72 |
| 2015 | 0.47 | 2.17 | -2.55 | 2.17 | -2.55 | -0.52 | -1.33 |
| 2016 | -0.35 | -0.30 | -5.13 | -0.30 | -5.13 | 1.51 | 0.45 |
| 2017 | 0.17 | 0.42 | -4.82 | 0.42 | -4.82 | 0.10 | -0.91 |
| 2018 | 0.05 | 0.23 | -4.26 | 0.23 | -4.26 | -0.00 | -0.85 |
| 2019 | -0.25 | -1.02 | -5.58 | -1.02 | -5.58 | 2.00 | 1.05 |
| 2020 | 0.45 | 2.07 | 0.62 | 2.07 | 0.62 | 0.71 | 0.37 |
| 2021 | 0.08 | 0.88 | -1.75 | 0.88 | -1.75 | 1.70 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 43% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.94% against 2.89%).
- Against the market: long side 1.12% a year (Sharpe 0.63), short side 1.76% (Sharpe 0.83; positive = its names lagged the market); long share 39%. Raw: long 9.01%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.66% | 0.47 | 0.35 |
| mid | 46% | 1.33% | 0.90 | 0.33 |
| high | 31% | 0.91% | 0.71 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | -0.068% | -2.3% | 482 |
| CSTM@2013-05-23 | CSTM | 0.054% | 1.9% | 1527 |
| PBCT@2007-05-14 | PBCT | 0.053% | 1.8% | 1184 |
| HOLI@2008-08-01 | HOLI | 0.051% | 1.8% | 1847 |
| AMG@2004-01-02 | AMG | 0.049% | 1.7% | 1342 |
| DCPH@2017-09-28 | DCPH | 0.048% | 1.7% | 307 |
| KBH@2004-01-02 | KBH | 0.045% | 1.5% | 1100 |
| WYNw@2006-07-19 | TNL | 0.044% | 1.5% | 1853 |
| TGH@2007-10-10 | TGH | 0.043% | 1.5% | 1876 |
| AMAT@2004-01-02 | AMAT | -0.042% | -1.5% | 1741 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00334 | -89.9% | -0.3002% | -1.0% | yes |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00371 | 71.6% | -0.2655% | -0.9% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00384 | 62.4% | 0.2393% | 0.8% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00290 | 80.4% | -0.2333% | -0.8% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00336 | 66.0% | 0.2218% | 0.8% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00270 | -75.5% | 0.2039% | 0.7% |  |
| 2013-04-05 | RIGL@2004-01-02 | RIGL | -0.00426 | -40.2% | 0.1714% | 0.6% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00206 | -82.8% | -0.1709% | -0.6% | yes |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00276 | -58.4% | -0.1610% | -0.6% |  |
| 2020-03-18 | CZR@2012-02-08 | CZR | 0.00504 | -31.0% | -0.1560% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.21 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **20,442**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
