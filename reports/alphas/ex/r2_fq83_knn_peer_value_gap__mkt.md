# r2_fq83_knn_peer_value_gap__mkt

The main score neutralised to market and styles instead of industry: the peers cross SIC lines, so industry neutralisation re-imposes the SIC view.

Family FU-Q, catalogue idea FQ83; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.06 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -330% / 12% / 381% |
| rank IC (1 session ahead), mean | -0.0051 |
| IC information ratio, annualised | -0.88 |
| IC t-stat (Newey-West, 10 lags) | -2.57 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0051 / -2.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / -1.10% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 51% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.91.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | 0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.05 | 0.08 |
| residual Sharpe after momentum and reversal | 0.27 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | 0.06 |
| rank IC x 100 | -0.51 | -0.67 |
| IC t-stat | -2.57 | -2.71 |
| P&L t-stat, gross, unsmoothed | -0.15 | 0.26 |
| Sharpe, gross, best-net half-life | -0.05 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.08 |
| best-net half-life | 0 | 0 |
| style R² | 0.70 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.05 | **0.27** | -0.44 | 0.07 | 0.46 |
| unsmoothed (h0) | -0.05 | 0.27 | -0.44 | 0.07 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.10 | -0.33 | -0.08 | 0.08 | 0.02 | -0.66 | -0.09 | -0.48 | -0.04 | 0.39 | 0.42 | 0.48 | 0.41 | -0.32 | 0.70 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | -0.05 | -1.03% | 0.59% | 4.7% |
| 2 | -0.28 | -0.12 | -1.06% | 0.38% | 3.0% |
| 5 | -0.32 | -0.16 | -1.18% | 0.33% | 2.6% |
| 10 | -0.34 | -0.19 | -1.26% | 0.30% | 2.4% |
| 20 | -0.36 | -0.22 | -1.35% | 0.29% | 2.3% |
| 40 | -0.38 | -0.24 | -1.41% | 0.28% | 2.2% |
| 60 | -0.39 | -0.25 | -1.45% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.51 | -0.53 | -0.54 | -0.55 | -0.56 | -0.56 | -0.57 | -0.57 | -0.58 | -0.58 | -0.59 | -0.60 | -0.60 | -0.62 | -0.62 | -0.62 | -0.62 | -0.63 | -0.64 | -0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.55 | 0.16 | 0.55 | 0.16 | 0.55 | 0.16 |
| 2013 | 0.39 | 0.82 | 0.42 | 0.82 | 0.42 | 0.82 | 0.42 |
| 2014 | 0.23 | 0.60 | 0.25 | 0.60 | 0.25 | 0.60 | 0.25 |
| 2015 | -1.38 | -1.17 | -1.44 | -1.17 | -1.44 | -1.17 | -1.44 |
| 2016 | 0.51 | 1.69 | 1.43 | 1.69 | 1.43 | 1.69 | 1.43 |
| 2017 | -0.89 | -1.10 | -1.34 | -1.10 | -1.34 | -1.10 | -1.34 |
| 2018 | -1.10 | -1.01 | -1.26 | -1.01 | -1.26 | -1.01 | -1.26 |
| 2019 | -1.39 | -0.43 | -0.63 | -0.43 | -0.63 | -0.43 | -0.63 |
| 2020 | -1.94 | -1.22 | -1.37 | -1.22 | -1.37 | -1.22 | -1.37 |
| 2021 | 0.40 | 1.72 | 1.55 | 1.72 | 1.55 | 1.72 | 1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.05

- Top 1% of name-days: -330% of the gross P&L (12% of the absolute contributions); top 10 names: 381%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.22% against -0.19%).
- Against the market: long side 0.91% a year (Sharpe 0.49), short side -1.10% (Sharpe -0.41; positive = its names lagged the market); long share -492%. Raw: long 8.80%, short -8.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -338% | 0.63% | 0.52 | 0.32 |
| mid | 247% | -0.46% | -0.26 | 0.34 |
| high | 191% | -0.36% | -0.19 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.092% | 49.2% | 544 |
| TWP@2004-01-02 | TREX | -0.080% | 42.6% | 2455 |
| TSLA@2010-06-29 | TSLA | -0.080% | 42.4% | 2477 |
| DXCM@2005-04-14 | DXCM | -0.076% | 40.7% | 2476 |
| EXAS@2004-01-02 | EXAS | -0.076% | 40.4% | 1868 |
| IMMU@2004-01-02 | IMMU | -0.065% | 34.8% | 640 |
| UBNT@2011-10-14 | UI | -0.064% | 34.3% | 2287 |
| MPWR@2004-11-19 | MPWR | -0.061% | 32.6% | 2455 |
| ZGNX@2010-11-23 | ZGNX | -0.061% | 32.4% | 287 |
| ENPH@2012-03-30 | ENPH | -0.060% | 32.0% | 907 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00259 | 172.2% | -0.4452% | 23.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00239 | 151.2% | -0.3619% | 19.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00235 | 99.8% | -0.2341% | 12.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00162 | 112.4% | 0.1820% | -9.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00184 | 97.6% | -0.1795% | 9.6% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00221 | -73.5% | 0.1625% | -8.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00120 | 130.0% | 0.1558% | -8.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00133 | 114.4% | 0.1517% | -8.1% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00203 | 72.9% | -0.1482% | 7.9% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00199 | -73.9% | 0.1473% | -7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.61 | -0.71 |

## Trials

Trials in this window, every evaluation counted: **80,516**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
