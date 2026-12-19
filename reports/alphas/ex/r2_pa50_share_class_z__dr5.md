# r2_pa50_share_class_z__dr5

Minus the 5-session change of the ratio over its 63-session daily sd x sqrt 5 on A (plus on B): the recent move, not the level.

Family PX-A, catalogue idea PA50; neutralisation: market; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 11% / 73% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0120 / 1.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -2.68% |
| daily turnover | 12.8% |
| cost-model cost a year | 8.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.69% / 1.95% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 0% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.10.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.65 |
| residual Sharpe after momentum and reversal | 0.59 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.65 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | 2.02 | 1.94 |
| Sharpe, gross, best-net half-life | -0.07 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | 0.23 |
| best-net half-life | 60 | 0 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.59** | 0.07 | 0.07 | 0.01 |
| unsmoothed (h0) | 0.62 | 0.59 | 0.07 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | 0.02 | 0.02 | -0.03 | 0.06 | 0.10 | -0.09 | 0.07 | -0.01 | -0.01 | -0.02 | -0.01 | -0.03 | 0.06 | 0.03 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.62 | -4.20% | 10.47% | 83.1% |
| 2 | -0.29 | 0.27 | -2.92% | 5.40% | 42.9% |
| 5 | -0.49 | -0.08 | -4.97% | 3.95% | 31.4% |
| 10 | -0.53 | -0.21 | -5.56% | 3.07% | 24.4% |
| 20 | -0.48 | -0.25 | -5.34% | 2.36% | 18.7% |
| 40 | -0.26 | -0.08 | -3.01% | 1.85% | 14.7% |
| 60 | -0.23 | -0.07 | -2.68% | 1.61% | 12.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | -0.08 | -1.43 | -0.08 | -1.43 | -0.72 | -0.86 |
| 2013 | nan | -0.55 | -1.54 | -0.55 | -1.54 | 0.06 | -0.15 |
| 2014 | nan | -1.52 | -2.79 | -1.52 | -2.79 | -1.19 | -1.38 |
| 2015 | nan | 1.57 | 0.41 | 1.57 | 0.41 | -1.66 | -1.82 |
| 2016 | nan | -0.07 | -1.17 | -0.07 | -1.17 | -1.27 | -1.43 |
| 2017 | nan | 1.88 | 0.65 | 1.88 | 0.65 | 1.43 | 1.21 |
| 2018 | nan | 1.21 | 0.18 | 1.21 | 0.18 | 1.71 | 1.55 |
| 2019 | nan | 1.36 | 0.47 | 1.36 | 0.47 | 0.65 | 0.46 |
| 2020 | nan | 1.42 | 0.59 | 1.42 | 0.59 | 0.51 | 0.38 |
| 2021 | nan | 0.46 | -0.40 | 0.46 | -0.40 | -0.71 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 34% of the gross P&L (11% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 6.56% against 6.51%).
- Against the market: long side 5.23% a year (Sharpe 0.68), short side 1.34% (Sharpe 0.16; positive = its names lagged the market); long share 80%. Raw: long 13.08%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 1.08% | 0.25 | 0.07 |
| mid | 12% | 0.79% | 0.14 | 0.24 |
| high | 71% | 4.64% | 0.52 | 0.69 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | 2.070% | 31.8% | 1365 |
| GOOGL@2014-04-03 | GOOGL | 1.106% | 17.0% | 1534 |
| LBRDK@2014-11-05 | LBRDK | 0.976% | 15.0% | 1491 |
| LILAK@2015-07-02 | LILAK | 0.945% | 14.5% | 1238 |
| NWSA@2013-07-01 | NWSA | -0.900% | -13.8% | 1868 |
| LBTYA@2004-06-08 | LBTYA | -0.835% | -12.8% | 693 |
| CMCSA@2004-01-02 | CMCSA | 0.697% | 10.7% | 995 |
| UAA@2016-12-07 | UAA | 0.596% | 9.2% | 1027 |
| NYLD@2013-07-17 | CWEN | 0.572% | 8.8% | 756 |
| MOLX@2004-01-02 |  | -0.500% | -7.7% | 488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.25743 | 31.7% | -8.1512% | -12.5% |  |
| 2019-02-22 | Z@2011-07-20 | Z | 0.23542 | 26.4% | 6.2080% | 9.5% |  |
| 2020-08-06 | LILAK@2015-07-02 | LILAK | -0.26027 | -15.5% | 4.0271% | 6.2% |  |
| 2019-11-04 | UAA@2016-12-07 | UAA | -0.20832 | -18.9% | 3.9418% | 6.1% |  |
| 2018-11-26 | Z@2011-07-20 | Z | -0.28994 | 11.9% | -3.4528% | -5.3% |  |
| 2015-07-17 | GOOGL@2014-04-03 | GOOGL | 0.20909 | 16.3% | 3.3995% | 5.2% |  |
| 2020-03-16 | Z@2011-07-20 | Z | -0.15572 | -21.1% | 3.2866% | 5.1% |  |
| 2021-11-05 | LGF@2004-01-02 | LGF.A | -0.14557 | 22.1% | -3.2115% | -4.9% |  |
| 2021-02-11 | Z@2011-07-20 | Z | -0.18044 | 17.8% | -3.2099% | -4.9% |  |
| 2016-06-21 | LBTYK@2005-09-07 | LBTYK | -0.36454 | -8.8% | 3.2028% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **84,345**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
