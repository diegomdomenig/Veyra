# r2_ow23_forced_vs_chosen_selling__nomf

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); control: ACT filers that are not mutual-fund advisers.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.32** |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.37 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.31 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 18% / -40% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.76 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.07 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.01 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | -1.24% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.44% / -0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.32 | -0.12 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | -0.32 | -0.15 |
| residual Sharpe after momentum and reversal | -0.37 | -0.26 |
| Sharpe, gross, returns clipped at ±30% | -0.31 | -0.13 |
| rank IC x 100 | 0.04 | -0.12 |
| IC t-stat | 0.76 | -1.68 |
| P&L t-stat, gross, unsmoothed | -1.07 | -0.46 |
| Sharpe, gross, best-net half-life | -0.35 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 | -0.45 |
| best-net half-life | 20 | 60 |
| style R² | 0.11 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.32 | **-0.37** | 0.07 | -0.02 | 0.04 |
| unsmoothed (h0) | -0.32 | -0.37 | 0.07 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.03 | 0.03 | 0.03 | -0.07 | 0.15 | 0.22 | -0.06 | 0.06 | 0.07 | -0.09 | 0.00 | -0.01 | 0.11 | 0.04 | 0.11 | -1.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | -0.32 | -1.61% | 0.86% | 6.8% |
| 2 | -0.91 | -0.35 | -1.43% | 0.63% | 5.0% |
| 5 | -0.84 | -0.34 | -1.33% | 0.54% | 4.3% |
| 10 | -0.80 | -0.33 | -1.26% | 0.48% | 3.8% |
| 20 | -0.78 | -0.35 | -1.24% | 0.43% | 3.4% |
| 40 | -0.79 | -0.40 | -1.26% | 0.37% | 3.0% |
| 60 | -0.82 | -0.44 | -1.30% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.04 | 0.05 | 0.06 | 0.06 | 0.06 | 0.07 | 0.08 | 0.09 | 0.11 | 0.10 | 0.11 | 0.11 | 0.10 | 0.10 | 0.09 | 0.08 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -0.59 | -1.45 | -0.59 | -1.45 | -0.90 | -1.41 |
| 2013 | 0.13 | 0.61 | -0.39 | 0.61 | -0.39 | -0.11 | -0.68 |
| 2014 | 0.11 | -0.51 | -1.28 | -0.51 | -1.28 | -0.61 | -1.09 |
| 2015 | 0.35 | 0.71 | -0.05 | 0.71 | -0.05 | 0.12 | -0.35 |
| 2016 | -0.38 | -1.57 | -2.25 | -1.57 | -2.25 | -1.68 | -2.10 |
| 2017 | 0.25 | -0.91 | -1.66 | -0.91 | -1.66 | -0.74 | -1.20 |
| 2018 | -0.20 | 0.44 | -0.35 | 0.44 | -0.35 | -0.21 | -0.73 |
| 2019 | 0.16 | -0.28 | -0.99 | -0.28 | -0.99 | -0.16 | -0.61 |
| 2020 | 0.11 | -0.10 | -0.57 | -0.10 | -0.57 | 0.50 | 0.19 |
| 2021 | -0.13 | -0.86 | -1.52 | -0.86 | -1.52 | -0.36 | -0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.32

- Top 1% of name-days: 11% of the gross P&L (18% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.47% against -0.50%).
- Against the market: long side -0.28% a year (Sharpe -0.20), short side -0.24% (Sharpe -0.20; positive = its names lagged the market); long share 53%. Raw: long 7.58%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | -0.53% | -0.46 | 0.32 |
| mid | -64% | 0.32% | 0.25 | 0.36 |
| high | 58% | -0.29% | -0.32 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.068% | -13.4% | 2181 |
| ZGNX@2010-11-23 | ZGNX | 0.054% | -10.7% | 1574 |
| NNBR@2004-02-06 | NNBR | 0.048% | -9.6% | 1153 |
| X@2004-01-02 | X | 0.046% | -9.2% | 2517 |
| ATI@2004-01-02 | ATI | -0.046% | 9.2% | 2517 |
| CCXI@2012-02-08 | CCXI | -0.045% | 9.0% | 483 |
| WVE@2015-11-11 | WVE | -0.042% | 8.4% | 632 |
| LCC@2005-09-27 | AAL | 0.041% | -8.1% | 2516 |
| P@2011-06-15 |  | 0.040% | -7.9% | 1635 |
| BOLD@2016-07-20 |  | 0.039% | -7.8% | 484 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00120 | 281.1% | -0.3366% | 6.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00169 | 172.2% | 0.2913% | -5.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00268 | 99.8% | 0.2678% | -5.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00231 | 106.0% | 0.2450% | -4.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00244 | -89.9% | 0.2192% | -4.4% | yes |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00226 | 92.5% | 0.2089% | -4.2% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00247 | 81.6% | -0.2014% | 4.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00230 | 87.3% | -0.2006% | 4.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00268 | 74.6% | -0.2003% | 4.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00204 | 96.0% | -0.1955% | 3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.00 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **26,756**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
