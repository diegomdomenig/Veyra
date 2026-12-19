# r2_fq83_knn_peer_value_gap__ctrl_sic_mkt

__ctrl_sic neutralised to market and styles (compare with __mkt).

Family FU-Q, catalogue idea FQ83; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.14 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 161% / 12% / -119% |
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -2.16 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0041 / -2.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / -0.88% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 51% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.91.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.20 |
| residual Sharpe after momentum and reversal | 0.59 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.19 |
| rank IC x 100 | -0.41 | -0.54 |
| IC t-stat | -2.16 | -2.26 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.63 |
| Sharpe, gross, best-net half-life | 0.14 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.05 |
| best-net half-life | 0 | 0 |
| style R² | 0.71 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.59** | -0.42 | 0.01 | 0.45 |
| unsmoothed (h0) | 0.14 | 0.59 | -0.42 | 0.01 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | -0.38 | -0.06 | 0.10 | -0.08 | -0.66 | -0.01 | -0.50 | -0.02 | 0.40 | 0.41 | 0.49 | 0.39 | -0.38 | 0.71 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.14 | -0.28% | 0.53% | 4.2% |
| 2 | -0.10 | 0.07 | -0.35% | 0.35% | 2.7% |
| 5 | -0.14 | 0.02 | -0.49% | 0.31% | 2.4% |
| 10 | -0.15 | -0.00 | -0.55% | 0.29% | 2.3% |
| 20 | -0.18 | -0.03 | -0.62% | 0.28% | 2.2% |
| 40 | -0.19 | -0.04 | -0.67% | 0.27% | 2.2% |
| 60 | -0.20 | -0.05 | -0.69% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.43 | -0.44 | -0.46 | -0.47 | -0.47 | -0.47 | -0.49 | -0.50 | -0.49 | -0.49 | -0.50 | -0.51 | -0.51 | -0.51 | -0.51 | -0.51 | -0.51 | -0.51 | -0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.56 | 0.22 | 0.56 | 0.22 | 0.56 | 0.22 |
| 2013 | 0.46 | 1.05 | 0.67 | 1.05 | 0.67 | 1.05 | 0.67 |
| 2014 | 0.44 | 1.16 | 0.82 | 1.16 | 0.82 | 1.16 | 0.82 |
| 2015 | -0.91 | -0.13 | -0.40 | -0.13 | -0.40 | -0.13 | -0.40 |
| 2016 | 0.56 | 1.99 | 1.69 | 1.99 | 1.69 | 1.99 | 1.69 |
| 2017 | -0.87 | -0.99 | -1.25 | -0.99 | -1.25 | -0.99 | -1.25 |
| 2018 | -0.96 | -0.93 | -1.18 | -0.93 | -1.18 | -0.93 | -1.18 |
| 2019 | -0.99 | 0.14 | -0.07 | 0.14 | -0.07 | 0.14 | -0.07 |
| 2020 | -2.11 | -1.53 | -1.68 | -1.53 | -1.68 | -1.53 | -1.68 |
| 2021 | 0.34 | 1.71 | 1.56 | 1.71 | 1.56 | 1.71 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: 161% of the gross P&L (12% of the absolute contributions); top 10 names: -119%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.50% against 0.51%).
- Against the market: long side 1.39% a year (Sharpe 0.78), short side -0.88% (Sharpe -0.33; positive = its names lagged the market); long share 273%. Raw: long 9.27%, short -8.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 232% | 1.17% | 1.00 | 0.33 |
| mid | -46% | -0.23% | -0.14 | 0.34 |
| high | -86% | -0.43% | -0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.106% | -21.0% | 565 |
| TWP@2004-01-02 | TREX | -0.076% | -15.0% | 2471 |
| DXCM@2005-04-14 | DXCM | -0.075% | -14.9% | 2479 |
| EXAS@2004-01-02 | EXAS | -0.075% | -14.8% | 1882 |
| ENPH@2012-03-30 | ENPH | -0.074% | -14.6% | 989 |
| UBNT@2011-10-14 | UI | -0.066% | -13.1% | 2307 |
| GME@2004-01-02 | GME | 0.065% | 12.9% | 2262 |
| IMMU@2004-01-02 | IMMU | -0.065% | -12.9% | 662 |
| MPWR@2004-11-19 | MPWR | -0.065% | -12.8% | 2468 |
| TSLA@2010-06-29 | TSLA | -0.064% | -12.7% | 2478 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00265 | 172.2% | -0.4556% | -9.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00247 | 151.2% | -0.3729% | -7.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00151 | 170.8% | -0.2581% | -5.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00221 | 99.8% | -0.2206% | -4.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00223 | 97.6% | -0.2182% | -4.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00163 | 114.4% | -0.1867% | -3.7% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00240 | -73.9% | 0.1775% | 3.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00144 | 112.4% | 0.1615% | 3.2% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00207 | -73.5% | 0.1522% | 3.0% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00386 | 38.4% | -0.1482% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.49 | -0.72 |

## Trials

Trials in this window, every evaluation counted: **80,600**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
