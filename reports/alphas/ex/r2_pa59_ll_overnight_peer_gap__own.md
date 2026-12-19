# r2_pa59_ll_overnight_peer_gap__own

Control, PA59's own leg alone: minus the stock's overnight residual into t / sd (gap reversal), on the same names.

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -58% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 4.07 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 4.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.82 |
| Sharpe, net, traded one session later | -0.96 |
| Sharpe, net of the cost model ($100M) | -1.95 |
| annual return, net of 5 bps | -2.30% |
| daily turnover | 12.8% |
| cost-model cost a year | 4.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.29% / -0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.35 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.50 | 0.33 |
| residual Sharpe after momentum and reversal | 0.49 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.38 |
| rank IC x 100 | 0.43 | 0.45 |
| IC t-stat | 4.07 | 3.54 |
| P&L t-stat, gross, unsmoothed | 1.46 | 1.07 |
| Sharpe, gross, best-net half-life | -0.16 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 | -0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.49** | -0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.50 | 0.49 | -0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.14 | -0.19 | -0.02 | 0.04 | -0.07 | -0.69 | -0.10 | -0.35 | -0.18 | 0.32 | 0.34 | 0.27 | 0.29 | -0.29 | 0.58 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.82 | 0.50 | -15.96% | 16.72% | 132.7% |
| 2 | -4.40 | 0.19 | -9.24% | 9.38% | 74.5% |
| 5 | -2.97 | -0.02 | -6.37% | 6.08% | 48.3% |
| 10 | -2.07 | -0.07 | -4.63% | 4.22% | 33.5% |
| 20 | -1.41 | -0.12 | -3.42% | 2.88% | 22.8% |
| 40 | -1.00 | -0.16 | -2.65% | 1.97% | 15.7% |
| 60 | -0.84 | -0.16 | -2.30% | 1.61% | 12.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.04 | 0.02 | 0.04 | -0.13 | -0.12 | -0.19 | -0.12 | -0.06 | 0.02 | -0.06 | -0.07 | 0.09 | 0.12 | -0.28 | -0.11 | -0.15 | 0.04 | 0.00 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -1.26 | -15.67 | -1.26 | -15.67 | 0.74 | -0.56 |
| 2013 | 0.18 | -1.27 | -16.28 | -1.27 | -16.28 | -0.81 | -2.07 |
| 2014 | 0.78 | 0.99 | -11.48 | 0.99 | -11.48 | 0.46 | -0.65 |
| 2015 | 0.92 | 0.88 | -8.82 | 0.88 | -8.82 | -0.91 | -1.50 |
| 2016 | 0.79 | 2.05 | -7.05 | 2.05 | -7.05 | 2.02 | 1.20 |
| 2017 | 0.70 | 1.89 | -10.02 | 1.89 | -10.02 | -0.25 | -1.27 |
| 2018 | 0.16 | 0.35 | -11.28 | 0.35 | -11.28 | 1.89 | 0.81 |
| 2019 | 0.13 | 0.50 | -9.92 | 0.50 | -9.92 | 0.27 | -0.63 |
| 2020 | 0.72 | 0.49 | -3.65 | 0.49 | -3.65 | -1.39 | -1.76 |
| 2021 | 0.00 | 0.08 | -6.70 | 0.08 | -6.70 | -0.91 | -1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: -58% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.07% against 1.01%).
- Against the market: long side 0.49% a year (Sharpe 0.45), short side 0.52% (Sharpe 0.46; positive = its names lagged the market); long share 49%. Raw: long 8.38%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.21% | 0.20 | 0.34 |
| mid | 41% | 0.42% | 0.39 | 0.33 |
| high | 38% | 0.39% | 0.37 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.037% | -3.7% | 2112 |
| ZGNX@2010-11-23 | ZGNX | 0.034% | 3.4% | 1446 |
| PCG@2004-01-02 | PCG | -0.034% | -3.3% | 2517 |
| SSYS@2004-01-02 | SSYS | 0.033% | 3.3% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.029% | 2.9% | 1740 |
| IMMU@2004-01-02 | IMMU | 0.029% | 2.9% | 774 |
| OMER@2009-10-08 | OMER | -0.028% | -2.8% | 1614 |
| TLRY@2018-07-19 | TLRY | -0.028% | -2.7% | 456 |
| GIII@2004-01-02 | GIII | 0.027% | 2.7% | 2517 |
| TRUP@2014-07-18 | TRUP | -0.027% | -2.7% | 816 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00159 | 172.2% | 0.2730% | 2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00118 | 193.5% | -0.2289% | -2.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00152 | 124.5% | 0.1894% | 1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00110 | 170.8% | -0.1882% | -1.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00153 | 99.8% | 0.1526% | 1.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00132 | 108.0% | 0.1427% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00039 | 295.4% | -0.1146% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00095 | 120.1% | 0.1141% | 1.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00107 | 106.0% | -0.1138% | -1.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00129 | 83.4% | 0.1076% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.36 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **87,439**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
