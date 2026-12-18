# r2_fl49_shelf_runup_hazard__shelf252_small

FL49 shelf filer: -1 for a firm with a non-automatic shelf (S-3, F-3, known by 15:30) known in the last 252 sessions, whether or not it has sold from it since; others 0, sessions with none NaN; the less liquid half only (63-session dollar-volume rank through t-1; others neutral).

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.03 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.15 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 25% / -26% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -1.25 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0211 / -5.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.21 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.74 |
| Sharpe, net, traded one session later | 0.75 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 2.94% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 3.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.85 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.85 |
| residual Sharpe after momentum and reversal | 1.03 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 1.02 |
| rank IC x 100 | -0.20 | 0.09 |
| IC t-stat | -1.25 | 0.61 |
| P&L t-stat, gross, unsmoothed | 3.21 | 2.77 |
| Sharpe, gross, best-net half-life | 0.96 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 | 0.70 |
| best-net half-life | 2 | 2 |
| style R² | 0.19 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **1.03** | -0.20 | 0.09 | 0.06 |
| unsmoothed (h0) | 0.97 | 1.03 | -0.20 | 0.09 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | -0.22 | -0.00 | 0.11 | -0.15 | -0.25 | -0.07 | -0.13 | 0.08 | 0.11 | 0.20 | 0.32 | 0.20 | -0.12 | 0.19 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.74 | 0.97 | 2.88% | 0.62% | 4.9% |
| 2 | 0.76 | 0.96 | 2.94% | 0.48% | 3.8% |
| 5 | 0.76 | 0.94 | 2.90% | 0.44% | 3.5% |
| 10 | 0.74 | 0.92 | 2.83% | 0.42% | 3.3% |
| 20 | 0.71 | 0.89 | 2.65% | 0.39% | 3.1% |
| 40 | 0.65 | 0.83 | 2.31% | 0.37% | 2.9% |
| 60 | 0.60 | 0.78 | 2.07% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.18 | -0.21 | -0.21 | -0.21 | -0.19 | -0.18 | -0.19 | -0.19 | -0.18 | -0.18 | -0.19 | -0.20 | -0.21 | -0.20 | -0.21 | -0.22 | -0.22 | -0.23 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | 0.75 | 0.44 | 0.75 | 0.44 | 0.65 | 0.39 |
| 2013 | 0.25 | 0.43 | 0.14 | 0.43 | 0.14 | 0.36 | 0.13 |
| 2014 | -0.63 | 0.34 | 0.09 | 0.34 | 0.09 | -0.03 | -0.24 |
| 2015 | -0.48 | 1.31 | 1.09 | 1.31 | 1.09 | 1.48 | 1.30 |
| 2016 | 0.64 | 2.52 | 2.27 | 2.52 | 2.27 | 2.75 | 2.53 |
| 2017 | -0.43 | 0.28 | 0.04 | 0.28 | 0.04 | 0.30 | 0.10 |
| 2018 | 0.04 | 1.01 | 0.79 | 1.01 | 0.79 | 0.90 | 0.71 |
| 2019 | -0.32 | 0.72 | 0.52 | 0.72 | 0.52 | 0.80 | 0.63 |
| 2020 | -0.19 | 0.11 | -0.07 | 0.11 | -0.07 | 0.07 | -0.08 |
| 2021 | -0.59 | 2.68 | 2.45 | 2.68 | 2.45 | 2.59 | 2.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: -34% of the gross P&L (25% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 3.98% against 3.75%).
- Against the market: long side 0.52% a year (Sharpe 0.16), short side 3.22% (Sharpe 0.67; positive = its names lagged the market); long share 14%. Raw: long 8.40%, short -4.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 3.64% | 1.08 | 0.75 |
| mid | 3% | 0.11% | 0.06 | 0.25 |
| high | 0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.193% | -5.1% | 1607 |
| TMSTw@2014-06-19 | TMST | -0.182% | -4.9% | 1132 |
| ITCI@2014-01-31 | ITCI | -0.168% | -4.5% | 1383 |
| RCAP@2013-06-05 | RCAP | 0.145% | 3.9% | 210 |
| CUBI@2013-05-16 | CUBI | -0.144% | -3.8% | 1429 |
| NVTL@2004-01-02 | INSG | -0.139% | -3.7% | 276 |
| STRP@2013-08-01 |  | -0.139% | -3.7% | 448 |
| ITMN@2004-01-02 | ITMN | -0.137% | -3.6% | 413 |
| SN@2011-12-14 | SN | -0.123% | -3.3% | 632 |
| NLNK@2011-11-11 | NLNK | 0.123% | 3.3% | 855 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00914 | 230.9% | -2.1117% | -5.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00862 | 193.5% | -1.6685% | -4.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00904 | 145.0% | -1.3097% | -3.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00792 | 151.2% | -1.1975% | -3.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00647 | 170.8% | -1.1043% | -3.0% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00928 | 79.9% | -0.7422% | -2.0% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00860 | 84.4% | -0.7253% | -1.9% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01109 | -62.9% | 0.6980% | 1.9% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00894 | 75.0% | -0.6702% | -1.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00679 | 92.5% | -0.6277% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.11 | 2.02 |

## Trials

Trials in this window, every evaluation counted: **51,396**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
