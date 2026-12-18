# r2_ow23_forced_vs_chosen_selling__h21_early

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); ACT, live 21 sessions, reports known within 35 days of the quarter end.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -67% / 22% / -29% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 1.80 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.38 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.72 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.72 |
| residual Sharpe after momentum and reversal | 0.69 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.69 |
| rank IC x 100 | 0.23 | 0.30 |
| IC t-stat | 1.80 | 2.81 |
| P&L t-stat, gross, unsmoothed | 2.41 | 2.19 |
| Sharpe, gross, best-net half-life | 0.22 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.69** | 0.03 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.73 | 0.69 | 0.03 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.00 | -0.04 | 0.03 | 0.01 | -0.11 | 0.11 | 0.00 | 0.08 | 0.04 | -0.08 | -0.01 | -0.02 | 0.03 | -0.00 | 0.04 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.38 | 0.73 | -1.99% | 2.87% | 22.8% |
| 2 | -0.89 | 0.52 | -1.30% | 1.87% | 14.9% |
| 5 | -0.86 | 0.32 | -1.31% | 1.59% | 12.6% |
| 10 | -0.78 | 0.03 | -1.17% | 0.97% | 7.7% |
| 20 | -0.46 | 0.13 | -0.64% | 0.57% | 4.5% |
| 40 | -0.32 | 0.20 | -0.43% | 0.45% | 3.6% |
| 60 | -0.27 | 0.22 | -0.36% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.11 | 0.06 | 0.12 | 0.10 | 0.03 | 0.09 | 0.17 | 0.17 | 0.26 | 0.14 | -0.01 | 0.01 | 0.11 | 0.11 | 0.19 | 0.01 | 0.04 | 0.14 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 2.53 | 0.12 | 2.53 | 0.12 | 2.24 | 1.75 |
| 2013 | 0.31 | 1.34 | -1.06 | 1.34 | -1.06 | -0.41 | -1.01 |
| 2014 | 0.45 | 1.92 | -0.37 | 1.92 | -0.37 | 0.50 | -0.03 |
| 2015 | -0.20 | -0.80 | -2.95 | -0.80 | -2.95 | -0.38 | -0.82 |
| 2016 | 0.17 | 0.45 | -1.53 | 0.45 | -1.53 | -0.34 | -0.87 |
| 2017 | 0.56 | 1.54 | -0.97 | 1.54 | -0.97 | -0.33 | -0.79 |
| 2018 | -0.24 | -1.03 | -3.38 | -1.03 | -3.38 | -1.74 | -2.26 |
| 2019 | 0.12 | -0.05 | -2.15 | -0.05 | -2.15 | 0.50 | -0.01 |
| 2020 | 0.64 | 1.19 | -0.57 | 1.19 | -0.57 | 0.06 | -0.42 |
| 2021 | 0.41 | 0.60 | -1.12 | 0.60 | -1.12 | 1.66 | 1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: -67% of the gross P&L (22% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.96% against 1.05%).
- Against the market: long side 0.85% a year (Sharpe 0.73), short side 0.18% (Sharpe 0.15; positive = its names lagged the market); long share 83%. Raw: long 7.93%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.38% | 0.40 | 0.20 |
| mid | 58% | 0.60% | 0.61 | 0.23 |
| high | 6% | 0.06% | 0.07 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OLG@2004-01-02 | BRS | -0.046% | -4.4% | 1198 |
| WPXw@2011-12-12 |  | -0.043% | -4.1% | 1327 |
| FOSL@2004-01-02 | FOSL | -0.040% | -3.9% | 1410 |
| SVU@2004-01-02 |  | 0.039% | 3.7% | 831 |
| UCTT@2004-03-25 | UCTT | -0.037% | -3.6% | 817 |
| PII@2004-01-02 | PII | -0.037% | -3.6% | 1715 |
| BWS@2004-01-02 | CAL | -0.037% | -3.5% | 1715 |
| PLAY@2014-10-10 | PLAY | -0.036% | -3.4% | 1075 |
| DOMO@2018-06-29 | DOMO | -0.035% | -3.3% | 431 |
| URBN@2004-01-02 | URBN | -0.034% | -3.3% | 1715 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00392 | 83.0% | 0.3254% | 3.1% |  |
| 2016-04-05 | WPI@2004-01-02 | AGN | -0.01770 | -14.8% | 0.2615% | 2.5% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.00530 | -49.1% | 0.2606% | 2.5% |  |
| 2020-04-06 | ERI@2014-09-22 | ERI | -0.00502 | 38.1% | -0.1912% | -1.8% |  |
| 2013-07-11 | BPI@2009-04-15 | BPI | -0.00691 | 26.2% | -0.1814% | -1.7% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.00426 | 41.7% | -0.1776% | -1.7% |  |
| 2019-04-15 | EFII@2004-01-02 | EFII | 0.00573 | 29.3% | 0.1677% | 1.6% |  |
| 2015-07-09 | QLGC@2004-01-02 | QLGC | -0.00781 | -21.3% | 0.1666% | 1.6% |  |
| 2013-07-09 | XXIA@2004-01-02 | XXIA | -0.00858 | -19.4% | 0.1663% | 1.6% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00280 | 59.0% | -0.1649% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.27 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **28,394**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
