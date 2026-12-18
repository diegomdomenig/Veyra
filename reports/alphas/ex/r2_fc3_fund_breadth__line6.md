# r2_fc3_fund_breadth__line6

Diagnostic: signal 6 alone as a magnitude (asset turnover change), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 12% / 22% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.56 |
| IC t-stat (Newey-West, 10 lags) | 4.77 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 4.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.35 |
| residual Sharpe after momentum and reversal | 0.36 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.32 |
| rank IC x 100 | 0.39 | 0.41 |
| IC t-stat | 4.77 | 4.49 |
| P&L t-stat, gross, unsmoothed | 1.37 | 1.06 |
| Sharpe, gross, best-net half-life | 0.46 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.36** | 0.20 | -0.03 | 0.28 |
| unsmoothed (h0) | 0.46 | 0.36 | 0.20 | -0.03 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.16 | -0.02 | -0.00 | -0.01 | -0.04 | 0.39 | 0.02 | 0.04 | 0.16 | -0.14 | -0.16 | -0.05 | -0.04 | 0.42 | 0.35 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.46 | 0.06% | 0.49% | 3.9% |
| 2 | 0.02 | 0.40 | 0.04% | 0.42% | 3.3% |
| 5 | -0.00 | 0.36 | -0.00% | 0.39% | 3.1% |
| 10 | 0.01 | 0.35 | 0.01% | 0.37% | 2.9% |
| 20 | 0.07 | 0.40 | 0.12% | 0.35% | 2.7% |
| 40 | 0.11 | 0.43 | 0.20% | 0.32% | 2.5% |
| 60 | 0.14 | 0.46 | 0.24% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.39 | 0.37 | 0.37 | 0.35 | 0.34 | 0.34 | 0.34 | 0.33 | 0.33 | 0.34 | 0.33 | 0.33 | 0.32 | 0.32 | 0.31 | 0.33 | 0.33 | 0.32 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.69 | 1.67 | 1.14 | 1.67 | 1.14 | 1.92 | 1.52 |
| 2013 | 0.38 | 1.03 | 0.41 | 1.03 | 0.41 | 0.58 | 0.14 |
| 2014 | 0.49 | 1.25 | 0.60 | 1.25 | 0.60 | 1.89 | 1.44 |
| 2015 | 0.67 | 0.89 | 0.45 | 0.89 | 0.45 | 0.89 | 0.55 |
| 2016 | 0.22 | -0.79 | -1.22 | -0.79 | -1.22 | -0.58 | -0.88 |
| 2017 | 0.89 | 2.37 | 1.91 | 2.37 | 1.91 | 1.37 | 1.07 |
| 2018 | 0.15 | -0.43 | -0.98 | -0.43 | -0.98 | 0.28 | -0.10 |
| 2019 | -0.22 | -0.27 | -0.86 | -0.27 | -0.86 | -2.13 | -2.56 |
| 2020 | -0.15 | -1.19 | -1.48 | -1.19 | -1.48 | -1.16 | -1.42 |
| 2021 | 0.78 | 1.79 | 1.43 | 1.79 | 1.43 | 2.16 | 1.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: -72% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.73% against 0.79%).
- Against the market: long side 0.70% a year (Sharpe 0.47), short side 0.09% (Sharpe 0.07; positive = its names lagged the market); long share 88%. Raw: long 8.57%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.22% | 0.24 | 0.33 |
| mid | 34% | 0.27% | 0.31 | 0.34 |
| high | 39% | 0.31% | 0.40 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.049% | 6.2% | 985 |
| TSLA@2010-06-29 | TSLA | 0.046% | 5.7% | 2360 |
| IMGN@2004-01-02 | IMGN | 0.041% | 5.2% | 1298 |
| ITMN@2004-01-02 |  | 0.039% | 4.9% | 536 |
| NVCR@2015-10-02 | NVCR | 0.038% | 4.8% | 1113 |
| ARNA@2004-01-02 | ARNA | -0.036% | -4.6% | 1487 |
| YELL@2004-01-02 | YRCW | -0.036% | -4.5% | 1213 |
| DVN@2004-01-02 | DVN | 0.035% | 4.4% | 2517 |
| RVNC@2014-02-06 | RVNC | -0.035% | -4.4% | 1444 |
| WTW@2004-01-02 | WW | 0.034% | 4.3% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 230.9% | 0.2751% | 3.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00144 | 172.2% | 0.2476% | 3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00106 | 170.8% | 0.1805% | 2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00136 | 130.4% | 0.1770% | 2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00102 | 151.2% | 0.1545% | 1.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00091 | 168.1% | -0.1536% | -1.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00128 | 120.1% | 0.1535% | 1.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00113 | 130.0% | 0.1472% | 1.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00146 | 95.1% | -0.1383% | -1.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00129 | 103.9% | -0.1338% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.42 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **59,152**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
