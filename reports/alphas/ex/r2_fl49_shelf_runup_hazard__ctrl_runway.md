# r2_fl49_shelf_runup_hazard__ctrl_runway

FL49 control, the old dx_runway_offering_risk form: minus 1 / max(runway, 0.25) x (1 + rank of the 63-session return to t-1) for firms with a cash runway under 5 quarters (cash over minus TTM free cash flow / 4, fundamentals as of t-1), a shelf of any kind filed in the last 755 sessions and no 424B4/424B5 in the last 60; others 0.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -245% / 29% / -90% |
| rank IC (1 session ahead), mean | -0.0059 |
| IC information ratio, annualised | -1.06 |
| IC t-stat (Newey-West, 10 lags) | -3.56 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.79% / 2.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.42 | 0.21 |
| residual Sharpe after momentum and reversal | 0.45 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.42 |
| rank IC x 100 | -0.59 | -0.16 |
| IC t-stat | -3.56 | -1.33 |
| P&L t-stat, gross, unsmoothed | 1.35 | 0.67 |
| Sharpe, gross, best-net half-life | 0.41 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.45** | -0.05 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.42 | 0.45 | -0.05 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.25 | 0.04 | 0.01 | -0.16 | -0.06 | 0.06 | -0.11 | 0.07 | 0.14 | 0.16 | 0.43 | 0.13 | -0.22 | 0.24 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.42 | 0.55% | 0.53% | 4.2% |
| 2 | 0.11 | 0.33 | 0.37% | 0.43% | 3.4% |
| 5 | 0.07 | 0.28 | 0.23% | 0.40% | 3.2% |
| 10 | 0.09 | 0.29 | 0.30% | 0.39% | 3.1% |
| 20 | 0.16 | 0.36 | 0.51% | 0.37% | 2.9% |
| 40 | 0.21 | 0.40 | 0.63% | 0.35% | 2.8% |
| 60 | 0.22 | 0.41 | 0.66% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.59 | -0.60 | -0.59 | -0.59 | -0.59 | -0.61 | -0.61 | -0.61 | -0.62 | -0.63 | -0.64 | -0.62 | -0.61 | -0.61 | -0.61 | -0.62 | -0.63 | -0.65 | -0.63 | -0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.96 | 0.44 | 0.09 | 0.44 | 0.09 | 0.87 | 0.61 |
| 2013 | -0.80 | 0.46 | 0.11 | 0.46 | 0.11 | -0.73 | -0.98 |
| 2014 | -0.62 | -0.17 | -0.43 | -0.17 | -0.43 | 0.25 | 0.02 |
| 2015 | -0.98 | 1.00 | 0.69 | 1.00 | 0.69 | 0.80 | 0.54 |
| 2016 | 0.04 | 1.62 | 1.40 | 1.62 | 1.40 | 1.38 | 1.20 |
| 2017 | -0.55 | -1.17 | -1.39 | -1.17 | -1.39 | -0.79 | -0.95 |
| 2018 | -0.00 | 1.37 | 1.05 | 1.37 | 1.05 | 0.99 | 0.74 |
| 2019 | -0.37 | 0.37 | 0.12 | 0.37 | 0.12 | -0.32 | -0.53 |
| 2020 | -0.34 | -0.40 | -0.58 | -0.40 | -0.58 | 0.13 | -0.03 |
| 2021 | -1.31 | 1.44 | 1.22 | 1.44 | 1.22 | 1.57 | 1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: -245% of the gross P&L (29% of the absolute contributions); top 10 names: -90%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.89% against 1.33%).
- Against the market: long side -0.75% a year (Sharpe -0.35), short side 2.08% (Sharpe 0.49; positive = its names lagged the market); long share -56%. Raw: long 7.12%, short -5.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 113% | 1.51% | 0.70 | 0.35 |
| mid | -40% | -0.54% | -0.29 | 0.36 |
| high | 27% | 0.36% | 0.29 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.191% | -14.4% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.188% | -14.1% | 1595 |
| EXAS@2004-01-02 | EXAS | -0.168% | -12.6% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.137% | -10.3% | 903 |
| ITMN@2004-01-02 |  | -0.136% | -10.2% | 691 |
| AVII@2004-01-02 | SRPT | -0.135% | -10.1% | 2328 |
| STRP@2013-08-01 |  | -0.125% | -9.4% | 565 |
| PTLA@2013-05-22 |  | -0.121% | -9.1% | 1446 |
| DVAX@2004-02-19 | DVAX | 0.112% | 8.4% | 1029 |
| MGNX@2013-10-10 | MGNX | -0.106% | -8.0% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00593 | 168.1% | -0.9967% | -7.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00522 | 170.8% | -0.8912% | -6.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00381 | 230.9% | -0.8805% | -6.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00513 | 171.6% | -0.8797% | -6.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00554 | 151.2% | -0.8379% | -6.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00447 | 172.2% | -0.7702% | -5.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00354 | 193.5% | -0.6856% | -5.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00532 | 95.1% | -0.5055% | -3.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00512 | 97.6% | -0.5001% | -3.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00384 | 130.0% | -0.4987% | -3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.48 | -0.86 |

## Trials

Trials in this window, every evaluation counted: **50,010**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
