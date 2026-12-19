# r2_nw78_same_article_laggard__wide_strict

As __wide at the catalogue's thresholds (1.5 / 1.5).

Family NW, catalogue idea NW78; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 266% / 51% / 117% |
| rank IC (1 session ahead), mean | -0.0040 |
| IC information ratio, annualised | -0.57 |
| IC t-stat (Newey-West, 10 lags) | -0.88 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0042 / 0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.04 |
| Sharpe, net, traded one session later | -1.00 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -1.79% |
| daily turnover | 6.4% |
| cost-model cost a year | 1.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.37% / 1.65% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.31 | 0.53 |
| residual Sharpe after momentum and reversal | 0.33 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.60 |
| rank IC x 100 | -0.40 | -0.16 |
| IC t-stat | -0.88 | -0.39 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.73 |
| Sharpe, gross, best-net half-life | -0.31 | -0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 | -0.81 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.33** | -0.08 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.31 | 0.33 | -0.08 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.04 | 0.01 | -0.11 | 0.20 | 0.08 | -0.08 | 0.14 | -0.11 | -0.10 | 0.18 | 0.03 | -0.09 | -0.10 | -0.05 | 0.13 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.04 | 0.31 | -8.92% | 10.02% | 79.5% |
| 2 | -1.65 | -0.08 | -5.84% | 5.30% | 42.1% |
| 5 | -1.45 | -0.27 | -4.27% | 3.22% | 25.5% |
| 10 | -1.33 | -0.44 | -3.48% | 2.09% | 16.6% |
| 20 | -1.10 | -0.44 | -2.71% | 1.37% | 10.9% |
| 40 | -0.85 | -0.34 | -2.02% | 0.95% | 7.6% |
| 60 | -0.76 | -0.31 | -1.79% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.40 | -0.77 | -0.43 | -0.83 | -0.03 | -0.60 | -0.40 | -0.52 | -0.36 | -0.14 | 0.47 | 0.15 | 0.22 | -0.27 | -0.08 | -0.57 | -0.15 | -0.49 | -0.25 | -0.75 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.29 | 0.31 | -1.81 | 0.31 | -1.81 | 0.40 | -0.02 |
| 2023 | 0.50 | 0.32 | -2.35 | 0.32 | -2.35 | -1.24 | -1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: 266% of the gross P&L (51% of the absolute contributions); top 10 names: 117%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.52% against 1.35%).
- Against the market: long side -1.94% a year (Sharpe -0.45), short side 3.10% (Sharpe 0.83; positive = its names lagged the market); long share -167%. Raw: long -0.82%, short 2.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -54% | -0.74% | -0.33 | 0.20 |
| mid | 136% | 1.84% | 0.76 | 0.21 |
| high | 18% | 0.25% | 0.06 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | 1.000% | 73.9% | 190 |
| GME@2004-01-02 | GME | -0.894% | -66.1% | 501 |
| AMC@2013-12-18 | AMC | -0.852% | -63.0% | 417 |
| FATE@2013-10-01 | FATE | 0.818% | 60.5% | 376 |
| GOOGL@2014-04-03 | GOOGL | 0.818% | 60.5% | 501 |
| SI@2019-11-07 | SI | 0.805% | 59.5% | 314 |
| NFLX@2004-01-02 | NFLX | -0.727% | -53.8% | 501 |
| SHOP@2015-05-21 | SHOP | 0.644% | 47.6% | 501 |
| TWTR@2013-11-07 |  | -0.620% | -45.8% | 210 |
| VIA.B@2004-01-02 | PARA | 0.590% | 43.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-04 | FATE@2013-10-01 | FATE | 0.17378 | 9.3% | 1.6234% | 60.4% |  |
| 2022-08-22 | AMC@2013-12-18 | AMC | 0.03718 | -42.0% | -1.5596% | -58.0% |  |
| 2022-09-01 | OKTA@2017-04-07 | OKTA | -0.02741 | -33.7% | 0.9236% | 34.3% |  |
| 2022-08-18 | AMC@2013-12-18 | AMC | 0.08916 | -9.7% | -0.8640% | -32.1% |  |
| 2022-07-12 | BA@2004-01-02 | BA | 0.11173 | 7.4% | 0.8286% | 30.8% |  |
| 2022-10-21 | SNAP@2017-03-02 | SNAP | 0.02695 | -28.1% | -0.7569% | -28.1% |  |
| 2022-11-16 | DWAC@2021-09-30 | DWAC | 0.04516 | -16.1% | -0.7263% | -27.0% |  |
| 2023-09-05 | HE@2004-01-02 | HE | 0.03965 | -17.5% | -0.6929% | -25.8% |  |
| 2022-04-04 | TWTR@2013-11-07 | TWTR | -0.02469 | 27.1% | -0.6695% | -24.9% |  |
| 2022-02-03 | FB@2012-05-18 | FB | 0.02296 | -26.4% | -0.6058% | -22.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.51 | -0.80 |

## Trials

Trials in this window, every evaluation counted: **6,658**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
