# r2_fc63_asset_growth_by_funding__cfo_all

rc - ext over AX[4], rc = cfo_ttm - dividends - buyback (retained operating cash), ext = SD4(debt) + equity issued + option proceeds - buyback (TTM), every name (no growth gate); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -115% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 2.16 |
| IC t-stat (Newey-West, 10 lags) | 6.54 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 6.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.49 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.27 |
| residual Sharpe after momentum and reversal | 0.56 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.42 |
| rank IC x 100 | 0.58 | 0.69 |
| IC t-stat | 6.54 | 5.91 |
| P&L t-stat, gross, unsmoothed | 1.49 | 0.79 |
| Sharpe, gross, best-net half-life | 0.50 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.05 |
| best-net half-life | 0 | 0 |
| style R² | 0.43 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.56** | -0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.50 | 0.56 | -0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | -0.40 | 0.06 | 0.02 | -0.27 | -0.07 | 0.04 | -0.22 | 0.24 | 0.09 | 0.10 | 0.55 | 0.14 | -0.17 | 0.43 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.50 | 0.34% | 0.40% | 3.2% |
| 2 | 0.05 | 0.35 | 0.09% | 0.35% | 2.8% |
| 5 | -0.02 | 0.27 | -0.04% | 0.33% | 2.6% |
| 10 | -0.09 | 0.20 | -0.17% | 0.32% | 2.5% |
| 20 | -0.14 | 0.14 | -0.28% | 0.30% | 2.4% |
| 40 | -0.11 | 0.16 | -0.22% | 0.29% | 2.3% |
| 60 | -0.09 | 0.18 | -0.18% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.53 | 0.50 | 0.49 | 0.48 | 0.47 | 0.46 | 0.45 | 0.44 | 0.43 | 0.44 | 0.43 | 0.43 | 0.43 | 0.42 | 0.41 | 0.41 | 0.39 | 0.39 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | -0.42 | -0.97 | -0.42 | -0.97 | -0.42 | -0.97 |
| 2013 | 0.33 | -0.05 | -0.56 | -0.05 | -0.56 | -0.05 | -0.56 |
| 2014 | 0.69 | 0.64 | 0.24 | 0.64 | 0.24 | 0.64 | 0.24 |
| 2015 | 0.60 | 1.23 | 0.82 | 1.23 | 0.82 | 1.23 | 0.82 |
| 2016 | 0.75 | 2.06 | 1.71 | 2.06 | 1.71 | 2.06 | 1.71 |
| 2017 | 0.67 | -1.00 | -1.37 | -1.00 | -1.37 | -1.00 | -1.37 |
| 2018 | 1.09 | 1.78 | 1.43 | 1.78 | 1.43 | 1.78 | 1.43 |
| 2019 | -0.27 | -2.58 | -2.97 | -2.58 | -2.97 | -2.58 | -2.97 |
| 2020 | -0.04 | -0.52 | -0.78 | -0.52 | -0.78 | -0.52 | -0.78 |
| 2021 | 1.62 | 2.56 | 2.34 | 2.56 | 2.34 | 2.56 | 2.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: -115% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.27% against 0.99%).
- Against the market: long side 0.89% a year (Sharpe 0.80), short side 0.09% (Sharpe 0.06; positive = its names lagged the market); long share 90%. Raw: long 8.76%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 0.79% | 0.74 | 0.32 |
| mid | 23% | 0.22% | 0.19 | 0.34 |
| high | -3% | -0.03% | -0.03 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.056% | -5.6% | 2328 |
| STMP@2004-01-02 |  | 0.053% | 5.4% | 2360 |
| ALGN@2004-01-02 | ALGN | 0.048% | 4.8% | 2314 |
| ALNY@2004-05-28 | ALNY | -0.048% | -4.8% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.047% | -4.8% | 2420 |
| EXAS@2004-01-02 | EXAS | -0.040% | -4.1% | 2412 |
| NKTR@2004-01-02 | NKTR | -0.040% | -4.0% | 2476 |
| USNA@2004-01-02 | USNA | 0.037% | 3.8% | 2404 |
| ABMD@2004-01-02 | ABMD | 0.037% | 3.7% | 2410 |
| OMI@2004-01-02 | OMI | 0.037% | 3.7% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00104 | 281.1% | -0.2921% | -3.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00119 | 199.7% | -0.2386% | -2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00139 | 168.1% | -0.2336% | -2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00078 | 295.4% | -0.2304% | -2.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00139 | 124.5% | -0.1726% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00091 | 171.6% | -0.1553% | -1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00128 | 114.4% | -0.1458% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1451% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00074 | 193.5% | -0.1435% | -1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00080 | 170.8% | -0.1358% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.52 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **88,769**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
