# r2_pa50_share_class_z__m21

PA50 with the mean and sd of the ratio over 21 sessions.

Family PX-A, catalogue idea PA50; neutralisation: market; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 9% / 86% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0158 / 1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -1.60% |
| daily turnover | 7.6% |
| cost-model cost a year | 4.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.51% / 1.14% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 0% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.15.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.32 |
| residual Sharpe after momentum and reversal | 0.59 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.32 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | 2.07 | 1.10 |
| Sharpe, gross, best-net half-life | -0.03 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.03 |
| best-net half-life | 60 | 0 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.59** | 0.02 | 0.10 | 0.01 |
| unsmoothed (h0) | 0.63 | 0.59 | 0.02 | 0.10 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.06 | 0.02 | 0.01 | -0.02 | 0.07 | 0.07 | -0.07 | 0.05 | -0.03 | 0.03 | 0.01 | 0.01 | -0.01 | 0.05 | 0.02 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.63 | -2.82% | 8.59% | 68.2% |
| 2 | -0.37 | 0.02 | -3.62% | 3.60% | 28.5% |
| 5 | -0.48 | -0.21 | -4.75% | 2.40% | 19.0% |
| 10 | -0.47 | -0.27 | -4.92% | 1.84% | 14.6% |
| 20 | -0.41 | -0.26 | -4.57% | 1.43% | 11.3% |
| 40 | -0.17 | -0.05 | -1.91% | 1.11% | 8.8% |
| 60 | -0.14 | -0.03 | -1.60% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 1.04 | -0.17 | 1.04 | -0.17 | -0.90 | -0.99 |
| 2013 | nan | 0.31 | -1.01 | 0.31 | -1.01 | -0.56 | -0.70 |
| 2014 | nan | -0.38 | -1.59 | -0.38 | -1.59 | -0.68 | -0.82 |
| 2015 | nan | 0.60 | -0.55 | 0.60 | -0.55 | -1.51 | -1.61 |
| 2016 | nan | -0.88 | -1.95 | -0.88 | -1.95 | -0.93 | -1.04 |
| 2017 | nan | 1.26 | 0.23 | 1.26 | 0.23 | 1.20 | 1.07 |
| 2018 | nan | 1.57 | 0.78 | 1.57 | 0.78 | 1.40 | 1.30 |
| 2019 | nan | 1.79 | 1.05 | 1.79 | 1.05 | 0.58 | 0.46 |
| 2020 | nan | 0.77 | 0.02 | 0.77 | 0.02 | 0.47 | 0.38 |
| 2021 | nan | -0.20 | -0.90 | -0.20 | -0.90 | -0.31 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: -11% of the gross P&L (9% of the absolute contributions); top 10 names: 86%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 6.03% against 6.02%).
- Against the market: long side 2.62% a year (Sharpe 0.35), short side 3.43% (Sharpe 0.45; positive = its names lagged the market); long share 43%. Raw: long 10.49%, short -4.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.71% | 0.17 | 0.07 |
| mid | 32% | 1.92% | 0.39 | 0.23 |
| high | 56% | 3.39% | 0.40 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | 2.396% | 39.8% | 1365 |
| LILAK@2015-07-02 | LILAK | 1.083% | 18.0% | 1238 |
| LBTYK@2005-09-07 | LBTYK | -0.736% | -12.2% | 1824 |
| HEI@2004-01-02 | HEI | -0.629% | -10.4% | 760 |
| LEN@2004-01-02 | LEN | 0.587% | 9.7% | 442 |
| LBRDK@2014-11-05 | LBRDK | 0.584% | 9.7% | 1491 |
| UAA@2016-12-07 | UAA | 0.503% | 8.4% | 1027 |
| MOLX@2004-01-02 |  | 0.482% | 8.0% | 488 |
| LMC.B@2004-01-02 |  | 0.450% | 7.5% | 225 |
| NYLD@2013-07-17 | CWEN | 0.446% | 7.4% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-07 | Z@2011-07-20 | Z | 0.19779 | -26.9% | -5.3255% | -8.9% |  |
| 2019-02-22 | Z@2011-07-20 | Z | 0.17923 | 26.4% | 4.7262% | 7.9% |  |
| 2016-11-04 | LILAK@2015-07-02 | LILAK | 0.13600 | -26.9% | -3.6555% | -6.1% |  |
| 2019-11-04 | UAA@2016-12-07 | UAA | -0.19291 | -18.9% | 3.6502% | 6.1% |  |
| 2020-08-06 | LILAK@2015-07-02 | LILAK | -0.23000 | -15.5% | 3.5588% | 5.9% |  |
| 2018-10-30 | UAA@2016-12-07 | UAA | 0.12033 | 27.7% | 3.3342% | 5.5% |  |
| 2014-11-04 | DISCA@2005-07-21 | DISCA | 0.40884 | -6.6% | -2.7050% | -4.5% |  |
| 2021-01-28 | LGF@2004-01-02 | LGF.A | -0.18847 | -13.8% | 2.5960% | 4.3% |  |
| 2020-03-16 | Z@2011-07-20 | Z | -0.10879 | -21.1% | 2.2962% | 3.8% |  |
| 2015-08-05 | DISCA@2005-07-21 | DISCA | -0.17430 | -12.1% | 2.1164% | 3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **84,261**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
