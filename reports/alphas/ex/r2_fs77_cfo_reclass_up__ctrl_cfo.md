# r2_fs77_cfo_reclass_up__ctrl_cfo

Control: cfo_ttm / assets (clipped +-0.5), whole universe: the plain operating-cash-flow level.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 13% / 5% |
| rank IC (1 session ahead), mean | 0.0081 |
| IC information ratio, annualised | 2.57 |
| IC t-stat (Newey-West, 10 lags) | 7.43 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0081 / 7.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 1.16% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.30 |
| residual Sharpe after momentum and reversal | 0.85 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.44 |
| rank IC x 100 | 0.81 | 1.01 |
| IC t-stat | 7.43 | 6.11 |
| P&L t-stat, gross, unsmoothed | 2.22 | 0.84 |
| Sharpe, gross, best-net half-life | 0.79 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.15 |
| best-net half-life | 0 | 0 |
| style R² | 0.48 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.85** | -0.02 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.79 | 0.85 | -0.02 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | -0.42 | 0.08 | 0.03 | -0.27 | -0.08 | 0.05 | -0.19 | 0.22 | 0.17 | 0.07 | 0.60 | 0.12 | -0.16 | 0.48 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.51 | 0.79 | 1.16% | 0.37% | 2.9% |
| 2 | 0.41 | 0.66 | 0.93% | 0.31% | 2.5% |
| 5 | 0.35 | 0.59 | 0.78% | 0.29% | 2.3% |
| 10 | 0.30 | 0.54 | 0.67% | 0.28% | 2.3% |
| 20 | 0.28 | 0.52 | 0.62% | 0.28% | 2.2% |
| 40 | 0.28 | 0.52 | 0.60% | 0.27% | 2.1% |
| 60 | 0.28 | 0.52 | 0.62% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.81 | 0.77 | 0.74 | 0.73 | 0.72 | 0.71 | 0.71 | 0.70 | 0.69 | 0.68 | 0.68 | 0.67 | 0.67 | 0.67 | 0.66 | 0.66 | 0.66 | 0.65 | 0.64 | 0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | -0.29 | -0.69 | -0.29 | -0.69 | -0.29 | -0.69 |
| 2013 | 0.37 | -0.14 | -0.55 | -0.14 | -0.55 | -0.14 | -0.55 |
| 2014 | 0.89 | 0.10 | -0.22 | 0.10 | -0.22 | 0.10 | -0.22 |
| 2015 | 0.76 | 1.44 | 1.12 | 1.44 | 1.12 | 1.44 | 1.12 |
| 2016 | 1.07 | 2.84 | 2.53 | 2.84 | 2.53 | 2.84 | 2.53 |
| 2017 | 1.16 | 0.26 | -0.08 | 0.26 | -0.08 | 0.26 | -0.08 |
| 2018 | 1.37 | 2.08 | 1.78 | 2.08 | 1.78 | 2.08 | 1.78 |
| 2019 | 0.04 | -1.51 | -1.84 | -1.51 | -1.84 | -1.51 | -1.84 |
| 2020 | -0.00 | -0.71 | -0.93 | -0.71 | -0.93 | -0.71 | -0.93 |
| 2021 | 2.04 | 3.09 | 2.90 | 3.09 | 2.90 | 3.09 | 2.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: -62% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.07% against 1.77%).
- Against the market: long side 1.17% a year (Sharpe 0.97), short side 0.59% (Sharpe 0.32; positive = its names lagged the market); long share 67%. Raw: long 9.04%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.10% | 0.93 | 0.33 |
| mid | 19% | 0.34% | 0.30 | 0.34 |
| high | 19% | 0.33% | 0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.061% | -3.4% | 2328 |
| STMP@2004-01-02 |  | 0.061% | 3.4% | 2424 |
| MED@2004-01-02 | MED | 0.052% | 2.9% | 2465 |
| ALNY@2004-05-28 | ALNY | -0.049% | -2.8% | 2517 |
| UBNT@2011-10-14 | UI | 0.048% | 2.7% | 2307 |
| ALGN@2004-01-02 | ALGN | 0.046% | 2.6% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.045% | 2.5% | 336 |
| NFLX@2004-01-02 | NFLX | -0.045% | -2.5% | 2517 |
| TWP@2004-01-02 | TREX | 0.045% | 2.5% | 2471 |
| NKTR@2004-01-02 | NKTR | -0.043% | -2.4% | 2476 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00141 | 199.7% | -0.2821% | -1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00096 | 281.1% | -0.2708% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00156 | 168.1% | -0.2618% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00064 | 295.4% | -0.1904% | -1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00115 | 146.0% | 0.1678% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00106 | 151.2% | -0.1604% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1597% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00078 | 193.5% | -0.1507% | -0.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00171 | 86.9% | -0.1488% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00059 | 230.9% | -0.1364% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.01 | 0.67 | 0.79 |

## Trials

Trials in this window, every evaluation counted: **31,432**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
