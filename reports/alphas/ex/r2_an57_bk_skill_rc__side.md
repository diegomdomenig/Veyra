# r2_an57_bk_skill_rc__side

As main with the skill measured separately on the broker's upgrades and on its downgrades (an UP uses the upgrade skill, a DN the downgrade skill).

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -22% / 14% / 24% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 3.28 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 3.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.30% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.61 |
| residual Sharpe after momentum and reversal | 0.57 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.69 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 3.28 | 3.49 |
| P&L t-stat, gross, unsmoothed | 2.13 | 1.97 |
| Sharpe, gross, best-net half-life | 0.57 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.05 |
| best-net half-life | 5 | 2 |
| style R² | 0.11 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.57** | 0.12 | 0.02 | 0.04 |
| unsmoothed (h0) | 0.66 | 0.57 | 0.12 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.07 | 0.09 | -0.04 | 0.05 | -0.07 | 0.24 | -0.12 | 0.09 | -0.01 | -0.11 | -0.09 | -0.06 | -0.07 | 0.06 | 0.11 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.66 | -0.23% | 1.75% | 13.9% |
| 2 | 0.02 | 0.60 | 0.05% | 1.23% | 9.8% |
| 5 | 0.05 | 0.57 | 0.13% | 0.98% | 7.8% |
| 10 | -0.04 | 0.43 | -0.09% | 0.79% | 6.2% |
| 20 | -0.13 | 0.30 | -0.25% | 0.60% | 4.8% |
| 40 | -0.12 | 0.27 | -0.22% | 0.47% | 3.7% |
| 60 | -0.10 | 0.27 | -0.18% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.11 | 0.11 | 0.15 | 0.13 | 0.16 | 0.13 | 0.14 | 0.15 | 0.16 | 0.19 | 0.17 | 0.17 | 0.15 | 0.14 | 0.13 | 0.12 | 0.14 | 0.13 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.31 | 0.54 | 1.31 | 0.54 | 1.14 | 0.60 |
| 2013 | 0.15 | 2.15 | 1.19 | 2.15 | 1.19 | 1.51 | 0.85 |
| 2014 | 0.07 | 0.99 | 0.10 | 0.99 | 0.10 | 1.14 | 0.54 |
| 2015 | 0.31 | 3.69 | 2.86 | 3.69 | 2.86 | 2.20 | 1.65 |
| 2016 | 0.16 | -0.26 | -1.03 | -0.26 | -1.03 | -0.38 | -0.87 |
| 2017 | 0.15 | 0.48 | -0.39 | 0.48 | -0.39 | 0.26 | -0.33 |
| 2018 | -0.08 | -1.51 | -2.28 | -1.51 | -2.28 | -0.90 | -1.44 |
| 2019 | -0.12 | -0.54 | -1.28 | -0.54 | -1.28 | -0.00 | -0.55 |
| 2020 | 0.14 | 0.14 | -0.41 | 0.14 | -0.41 | -0.25 | -0.64 |
| 2021 | 0.42 | 1.02 | 0.40 | 1.02 | 0.40 | 1.64 | 1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: -22% of the gross P&L (14% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.87% against 1.77%).
- Against the market: long side 1.76% a year (Sharpe 0.87), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 9.64%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.52% | 0.40 | 0.16 |
| mid | 41% | 0.73% | 0.45 | 0.31 |
| high | 29% | 0.52% | 0.27 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| XEC@2004-01-02 |  | 0.134% | 7.6% | 1095 |
| FSLR@2006-11-17 | FSLR | 0.109% | 6.1% | 1282 |
| FOLD@2007-05-31 | FOLD | 0.108% | 6.1% | 364 |
| DK@2006-05-04 | DK | -0.090% | -5.1% | 1035 |
| GME@2004-01-02 | GME | -0.089% | -5.0% | 601 |
| BCEI@2011-12-15 | BCEI | 0.086% | 4.8% | 338 |
| ANF@2004-01-02 | ANF | 0.081% | 4.6% | 948 |
| SPWRA@2008-09-30 | SPWR | 0.079% | 4.5% | 746 |
| BOLD@2016-07-20 |  | 0.079% | 4.5% | 92 |
| INFN@2007-06-07 | INFN | -0.079% | -4.5% | 678 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01212 | 54.5% | -0.6599% | -3.7% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.01056 | -53.5% | 0.5655% | 3.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00526 | 106.0% | 0.5570% | 3.2% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00689 | 74.1% | 0.5108% | 2.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00529 | 85.8% | -0.4543% | -2.6% |  |
| 2020-10-05 | EIDX@2018-06-20 | EIDX | -0.01091 | 41.6% | -0.4537% | -2.6% |  |
| 2012-04-27 | MDRX@2004-01-02 | MDRX | -0.01253 | -35.7% | 0.4476% | 2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00331 | 134.8% | -0.4458% | -2.5% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00690 | 62.4% | 0.4305% | 2.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00453 | 92.7% | -0.4204% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.13 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **93,473**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
