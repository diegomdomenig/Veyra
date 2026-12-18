# r2_pr58_liq_shock__w63_xpr

As __w63, after removing the 21- and 63-session returns and sums of |r|.

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 12% / 13% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.58 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 3.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 0.88% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.62 |
| residual Sharpe after momentum and reversal | 0.53 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.59 |
| rank IC x 100 | 0.45 | 0.43 |
| IC t-stat | 3.58 | 3.29 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.97 |
| Sharpe, gross, best-net half-life | 0.58 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.24 |
| best-net half-life | 5 | 2 |
| style R² | 0.69 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.53** | 0.46 | 0.05 | 0.67 |
| unsmoothed (h0) | 0.66 | 0.53 | 0.46 | 0.05 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | 0.22 | -0.02 | -0.05 | 0.18 | 0.76 | -0.03 | 0.30 | 0.20 | -0.32 | -0.33 | -0.26 | -0.26 | 0.27 | 0.69 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.66 | 0.05% | 1.40% | 11.1% |
| 2 | 0.25 | 0.62 | 0.64% | 0.70% | 5.5% |
| 5 | 0.27 | 0.58 | 0.70% | 0.52% | 4.2% |
| 10 | 0.25 | 0.52 | 0.65% | 0.44% | 3.5% |
| 20 | 0.21 | 0.46 | 0.56% | 0.39% | 3.1% |
| 40 | 0.17 | 0.39 | 0.47% | 0.35% | 2.8% |
| 60 | 0.16 | 0.37 | 0.45% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.46 | 0.44 | 0.45 | 0.45 | 0.45 | 0.44 | 0.44 | 0.43 | 0.42 | 0.41 | 0.40 | 0.41 | 0.41 | 0.42 | 0.43 | 0.43 | 0.43 | 0.43 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 0.35 | -0.43 | 0.35 | -0.43 | 0.43 | 0.03 |
| 2013 | 0.22 | 0.21 | -0.90 | 0.21 | -0.90 | 0.26 | -0.26 |
| 2014 | 0.43 | 0.57 | -0.63 | 0.57 | -0.63 | 0.79 | 0.23 |
| 2015 | 1.16 | 1.40 | 0.82 | 1.40 | 0.82 | 1.51 | 1.23 |
| 2016 | -0.39 | -1.62 | -2.25 | -1.62 | -2.25 | -1.54 | -1.84 |
| 2017 | 0.29 | 1.44 | 0.50 | 1.44 | 0.50 | 1.40 | 0.97 |
| 2018 | 0.51 | 1.03 | 0.29 | 1.03 | 0.29 | 0.71 | 0.36 |
| 2019 | -0.10 | -0.81 | -1.31 | -0.81 | -1.31 | -0.65 | -0.89 |
| 2020 | 1.17 | 1.81 | 1.36 | 1.81 | 1.36 | 1.30 | 1.10 |
| 2021 | 0.69 | 2.23 | 1.39 | 2.23 | 1.39 | 1.90 | 1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: 1% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.59% against 1.69%).
- Against the market: long side 0.60% a year (Sharpe 0.41), short side 1.13% (Sharpe 0.81; positive = its names lagged the market); long share 35%. Raw: long 8.45%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | -0.25% | -0.17 | 0.35 |
| mid | 52% | 0.88% | 0.68 | 0.34 |
| high | 63% | 1.06% | 1.11 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.051% | 3.0% | 695 |
| STRP@2013-08-01 |  | 0.038% | 2.2% | 565 |
| CVNA@2017-04-28 | CVNA | 0.037% | 2.2% | 903 |
| TGTX@2013-05-30 | TGTX | 0.036% | 2.1% | 1579 |
| ZONA@2004-01-02 | RPRX | 0.034% | 2.0% | 674 |
| SGMS@2004-01-02 | SGMS | -0.033% | -2.0% | 2517 |
| STMP@2004-01-02 |  | -0.033% | -2.0% | 2464 |
| FLGT@2016-09-29 | FLGT | 0.029% | 1.7% | 442 |
| TDOC@2015-07-01 | TDOC | 0.028% | 1.6% | 1342 |
| TSLA@2010-06-29 | TSLA | 0.028% | 1.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00059 | 295.4% | 0.1751% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00083 | 193.5% | 0.1603% | 0.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00223 | 68.6% | 0.1529% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00097 | 151.2% | 0.1463% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00081 | 168.1% | -0.1362% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00077 | 172.2% | 0.1334% | 0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00042 | 281.1% | 0.1194% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00082 | 145.0% | 0.1190% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00107 | 109.7% | 0.1171% | 0.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00131 | 81.4% | 0.1066% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.36 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **36,416**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
