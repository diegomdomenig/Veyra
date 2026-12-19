# r2_fq83_knn_peer_value_gap__plag21

Doubt test: the main score with market cap 21 sessions old in every multiple: is the gap a slow value signal or a recent-price reversal?.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.09** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.11 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -298% / 12% / 284% |
| rank IC (1 session ahead), mean | -0.0048 |
| IC information ratio, annualised | -1.02 |
| IC t-stat (Newey-West, 10 lags) | -2.95 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0048 / -2.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.96% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.09 | 0.01 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | -0.11 | 0.01 |
| residual Sharpe after momentum and reversal | 0.26 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | -0.02 |
| rank IC x 100 | -0.48 | -0.65 |
| IC t-stat | -2.95 | -3.22 |
| P&L t-stat, gross, unsmoothed | -0.33 | 0.03 |
| Sharpe, gross, best-net half-life | -0.09 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.68 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.09 | **0.26** | -0.45 | -0.03 | 0.46 |
| unsmoothed (h0) | -0.11 | 0.26 | -0.47 | -0.04 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.05 | -0.34 | -0.03 | 0.07 | -0.07 | -0.66 | 0.05 | -0.52 | 0.02 | 0.40 | 0.43 | 0.46 | 0.41 | -0.36 | 0.68 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | -0.11 | -1.25% | 0.67% | 5.3% |
| 2 | -0.34 | -0.13 | -1.04% | 0.41% | 3.3% |
| 5 | -0.33 | -0.13 | -0.99% | 0.35% | 2.8% |
| 10 | -0.31 | -0.12 | -0.94% | 0.32% | 2.5% |
| 20 | -0.27 | -0.09 | -0.83% | 0.30% | 2.4% |
| 40 | -0.27 | -0.09 | -0.80% | 0.29% | 2.3% |
| 60 | -0.28 | -0.10 | -0.82% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.48 | -0.50 | -0.50 | -0.51 | -0.51 | -0.52 | -0.52 | -0.51 | -0.52 | -0.52 | -0.52 | -0.52 | -0.52 | -0.52 | -0.52 | -0.52 | -0.53 | -0.53 | -0.53 | -0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.06 | -0.21 | 0.43 | -0.03 | 0.06 | -0.21 |
| 2013 | 0.32 | 1.09 | 0.79 | 1.11 | 0.61 | 1.09 | 0.79 |
| 2014 | 0.22 | 0.82 | 0.57 | 0.39 | -0.04 | 0.82 | 0.57 |
| 2015 | -1.06 | -0.72 | -0.93 | -0.56 | -0.91 | -0.72 | -0.93 |
| 2016 | 0.52 | 1.98 | 1.78 | 1.74 | 1.39 | 1.98 | 1.78 |
| 2017 | -0.78 | -1.31 | -1.53 | -0.96 | -1.33 | -1.31 | -1.53 |
| 2018 | -1.30 | -1.17 | -1.37 | -1.47 | -1.79 | -1.17 | -1.37 |
| 2019 | -1.27 | -0.69 | -0.85 | -0.54 | -0.81 | -0.69 | -0.85 |
| 2020 | -1.47 | -1.44 | -1.57 | -1.52 | -1.74 | -1.44 | -1.57 |
| 2021 | 0.11 | 1.37 | 1.24 | 1.29 | 1.08 | 1.37 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.09

- Top 1% of name-days: -298% of the gross P&L (12% of the absolute contributions); top 10 names: 284%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.31% against -0.26%).
- Against the market: long side 0.71% a year (Sharpe 0.47), short side -0.96% (Sharpe -0.39; positive = its names lagged the market); long share -282%. Raw: long 8.57%, short -8.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -279% | 0.73% | 0.68 | 0.32 |
| mid | 228% | -0.60% | -0.38 | 0.33 |
| high | 151% | -0.40% | -0.25 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.127% | 48.5% | 544 |
| EXAS@2004-01-02 | EXAS | -0.074% | 28.4% | 2109 |
| TSLA@2010-06-29 | TSLA | -0.074% | 28.3% | 2477 |
| IMMU@2004-01-02 | IMMU | -0.070% | 26.6% | 800 |
| POOL@2004-01-02 | POOL | -0.069% | 26.1% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.068% | 26.0% | 883 |
| DXCM@2005-04-14 | DXCM | -0.068% | 25.8% | 2477 |
| UBNT@2011-10-14 | UI | -0.066% | 25.3% | 2287 |
| AAON@2004-01-02 | AAON | -0.065% | 24.8% | 2455 |
| MPWR@2004-11-19 | MPWR | -0.064% | 24.4% | 2455 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00336 | 151.2% | -0.5079% | 19.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00229 | 172.2% | -0.3948% | 15.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00279 | 85.3% | 0.2376% | -9.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00225 | 99.8% | -0.2247% | 8.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00199 | 97.6% | -0.1943% | 7.4% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00485 | 38.4% | -0.1866% | 7.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00198 | 87.7% | 0.1741% | -6.6% |  |
| 2019-02-22 | DPLO@2014-10-10 | DPLO | -0.00277 | -56.4% | 0.1564% | -6.0% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | -0.00300 | -51.0% | 0.1529% | -5.8% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00187 | -73.9% | 0.1381% | -5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: -157% of the gross P&L (12% of the absolute contributions); top 10 names: 227%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.37% against -0.33%).
- Against the market: long side 0.85% a year (Sharpe 0.55), short side -1.18% (Sharpe -0.46; positive = its names lagged the market); long share -259%. Raw: long 8.71%, short -9.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -212% | 0.71% | 0.64 | 0.32 |
| mid | 137% | -0.46% | -0.28 | 0.33 |
| high | 175% | -0.58% | -0.36 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.126% | 37.8% | 544 |
| TSLA@2010-06-29 | TSLA | -0.074% | 22.2% | 2477 |
| UBNT@2011-10-14 | UI | -0.074% | 22.1% | 2287 |
| ENPH@2012-03-30 | ENPH | -0.073% | 21.9% | 907 |
| CVNA@2017-04-28 | CVNA | -0.073% | 21.7% | 883 |
| DXCM@2005-04-14 | DXCM | -0.070% | 21.0% | 2476 |
| EXAS@2004-01-02 | EXAS | -0.069% | 20.6% | 1868 |
| POOL@2004-01-02 | POOL | -0.069% | 20.5% | 2517 |
| MPWR@2004-11-19 | MPWR | -0.066% | 19.8% | 2455 |
| AAON@2004-01-02 | AAON | -0.065% | 19.4% | 2455 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00331 | 151.2% | -0.5003% | 15.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00218 | 172.2% | -0.3751% | 11.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00234 | 99.8% | -0.2331% | 7.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00236 | 85.3% | 0.2016% | -6.0% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00476 | 38.4% | -0.1829% | 5.5% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00236 | -73.5% | 0.1735% | -5.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00190 | 87.7% | 0.1664% | -5.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00165 | 97.6% | -0.1609% | 4.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00173 | 92.5% | 0.1603% | -4.8% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | -0.00302 | -51.0% | 0.1543% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.54 | -0.70 |

## Trials

Trials in this window, every evaluation counted: **80,852**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
