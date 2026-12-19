# r2_pa50_share_class_z__1530_m126

__1530 with the mean and sd of the close ratio over 126 sessions.

Family PX-A, catalogue idea PA50; neutralisation: market; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 10% / 91% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0177 / 2.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -1.96 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 32.3% |
| cost-model cost a year | 24.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.04% / 2.68% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 0% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.48.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.34 |
| residual Sharpe after momentum and reversal | 0.42 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.34 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | 1.44 | 1.15 |
| Sharpe, gross, best-net half-life | 0.46 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.19 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.42** | 0.08 | 0.08 | 0.01 |
| unsmoothed (h0) | 0.46 | 0.42 | 0.08 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | -0.01 | 0.01 | 0.02 | -0.02 | 0.09 | -0.07 | 0.06 | -0.02 | 0.02 | 0.01 | 0.01 | 0.00 | 0.02 | 0.02 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.46 | 0.43% | 4.07% | 32.3% |
| 2 | -0.17 | 0.01 | -1.78% | 1.60% | 12.7% |
| 5 | -0.28 | -0.16 | -2.96% | 1.02% | 8.1% |
| 10 | -0.31 | -0.21 | -3.22% | 0.75% | 6.0% |
| 20 | -0.29 | -0.21 | -3.01% | 0.58% | 4.6% |
| 40 | -0.25 | -0.18 | -2.57% | 0.48% | 3.8% |
| 60 | -0.29 | -0.23 | -3.05% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 0.45 | -0.03 | 0.45 | -0.03 | 0.45 | -0.03 |
| 2013 | nan | -0.38 | -0.79 | -0.38 | -0.79 | -0.38 | -0.79 |
| 2014 | nan | -0.36 | -0.89 | -0.36 | -0.89 | -0.36 | -0.89 |
| 2015 | nan | -0.20 | -0.59 | -0.20 | -0.59 | -0.20 | -0.59 |
| 2016 | nan | -0.71 | -1.17 | -0.71 | -1.17 | -0.71 | -1.17 |
| 2017 | nan | 1.45 | 0.85 | 1.45 | 0.85 | 1.45 | 0.85 |
| 2018 | nan | 1.83 | 1.37 | 1.83 | 1.37 | 1.83 | 1.37 |
| 2019 | nan | 0.94 | 0.50 | 0.94 | 0.50 | 0.94 | 0.50 |
| 2020 | nan | 1.24 | 0.91 | 1.24 | 0.91 | 1.24 | 0.91 |
| 2021 | nan | 0.11 | -0.15 | 0.11 | -0.15 | 0.11 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 47% of the gross P&L (10% of the absolute contributions); top 10 names: 91%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 4.79% against 4.76%).
- Against the market: long side 2.04% a year (Sharpe 0.27), short side 2.68% (Sharpe 0.33; positive = its names lagged the market); long share 43%. Raw: long 9.92%, short -5.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.24% | 0.06 | 0.07 |
| mid | -2% | -0.08% | -0.02 | 0.23 |
| high | 97% | 4.60% | 0.51 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | 2.158% | 45.4% | 1365 |
| LBTYA@2004-06-08 | LBTYA | 1.249% | 26.3% | 693 |
| BRK.B@2004-01-02 | BRK.B | 1.134% | 23.9% | 2517 |
| CMCSA@2004-01-02 | CMCSA | -0.871% | -18.3% | 994 |
| LBRDK@2014-11-05 | LBRDK | -0.775% | -16.3% | 1491 |
| UAA@2016-12-07 | UAA | 0.542% | 11.4% | 1027 |
| LILAK@2015-07-02 | LILAK | 0.523% | 11.0% | 1221 |
| MOLX@2004-01-02 |  | -0.515% | -10.8% | 487 |
| HEI@2004-01-02 | HEI | 0.479% | 10.1% | 656 |
| LMC.B@2004-01-02 |  | 0.407% | 8.6% | 224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.22984 | 31.7% | -7.2774% | -15.3% |  |
| 2016-11-04 | LILAK@2015-07-02 | LILAK | 0.16854 | -26.9% | -4.5299% | -9.5% |  |
| 2021-11-03 | Z@2011-07-20 | Z | -0.16442 | -24.9% | 4.0973% | 8.6% |  |
| 2015-07-17 | GOOGL@2014-04-03 | GOOGL | -0.19663 | 16.3% | -3.1969% | -6.7% |  |
| 2017-07-31 | DISCA@2005-07-21 | DISCA | -0.33599 | -8.2% | 2.7582% | 5.8% |  |
| 2020-02-11 | UAA@2016-12-07 | UAA | -0.13900 | -18.9% | 2.6236% | 5.5% |  |
| 2012-06-26 | NWS.A@2004-11-12 | NWSA | -0.31084 | 8.3% | -2.5923% | -5.5% |  |
| 2015-08-05 | DISCA@2005-07-21 | DISCA | -0.20846 | -12.1% | 2.5312% | 5.3% |  |
| 2020-03-16 | HEI@2004-01-02 | HEI | 0.15179 | -16.4% | -2.4860% | -5.2% |  |
| 2019-08-08 | Z@2011-07-20 | Z | 0.16091 | -15.3% | -2.4614% | -5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **84,590**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
