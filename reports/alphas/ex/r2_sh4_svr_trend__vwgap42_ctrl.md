# r2_sh4_svr_trend__vwgap42_ctrl

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; Control: -(Q_42 - M_42(q*)), the volume-weighted short ratio over 42 sessions minus the mean of the daily ratios (shorting concentrated on heavy-volume days; what the weighting adds, no trend).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -125% / 11% / -13% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.87 |
| IC t-stat (Newey-West, 10 lags) | 5.52 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 5.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.04 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.41 |
| residual Sharpe after momentum and reversal | 0.49 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.44 |
| rank IC x 100 | 0.33 | 0.29 |
| IC t-stat | 5.52 | 3.90 |
| P&L t-stat, gross, unsmoothed | 1.29 | 1.29 |
| Sharpe, gross, best-net half-life | 0.08 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.49** | -0.03 | 0.00 | 0.02 |
| unsmoothed (h0) | 0.45 | 0.49 | -0.03 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.33 | -0.04 | 0.09 | -0.49 | -0.13 | -0.01 | 0.04 | 0.10 | 0.03 | 0.05 | 0.13 | 0.05 | -0.14 | 0.34 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | 0.45 | -1.29% | 1.59% | 12.6% |
| 2 | -0.69 | 0.26 | -0.86% | 0.93% | 7.4% |
| 5 | -0.68 | 0.07 | -0.88% | 0.72% | 5.7% |
| 10 | -0.66 | -0.03 | -0.88% | 0.60% | 4.7% |
| 20 | -0.56 | -0.04 | -0.79% | 0.49% | 3.9% |
| 40 | -0.40 | 0.04 | -0.59% | 0.40% | 3.2% |
| 60 | -0.33 | 0.08 | -0.49% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.30 | 0.27 | 0.26 | 0.25 | 0.23 | 0.19 | 0.17 | 0.15 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.14 | 0.14 | 0.13 | 0.13 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 2.46 | 0.63 | 2.46 | 0.63 | 2.09 | 1.59 |
| 2013 | 0.52 | 1.16 | -1.11 | 1.16 | -1.11 | 0.01 | -0.56 |
| 2014 | 0.34 | 1.66 | -0.32 | 1.66 | -0.32 | 0.26 | -0.21 |
| 2015 | 0.58 | 2.84 | 0.92 | 2.84 | 0.92 | 1.06 | 0.57 |
| 2016 | 0.49 | 0.78 | -0.99 | 0.78 | -0.99 | 0.44 | -0.05 |
| 2017 | 0.18 | 0.63 | -1.22 | 0.63 | -1.22 | 0.05 | -0.45 |
| 2018 | 0.07 | -0.87 | -2.48 | -0.87 | -2.48 | -0.05 | -0.52 |
| 2019 | 0.42 | 1.54 | -0.10 | 1.54 | -0.10 | 1.82 | 1.32 |
| 2020 | -0.15 | -1.46 | -2.50 | -1.46 | -2.50 | -1.49 | -1.79 |
| 2021 | 0.21 | -0.89 | -1.79 | -0.89 | -1.79 | -0.91 | -1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: -125% of the gross P&L (11% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.58% against 0.55%).
- Against the market: long side 0.32% a year (Sharpe 0.46), short side 0.23% (Sharpe 0.31; positive = its names lagged the market); long share 59%. Raw: long 8.18%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 179% | 0.99% | 1.05 | 0.37 |
| mid | -45% | -0.25% | -0.35 | 0.35 |
| high | -35% | -0.19% | -0.28 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.050% | -9.1% | 1595 |
| PCG@2004-01-02 | PCG | -0.038% | -6.8% | 2517 |
| GME@2004-01-02 | GME | 0.035% | 6.3% | 2285 |
| ANGI@2011-11-17 | ANGI | 0.025% | 4.6% | 2034 |
| AGS@2018-01-26 | AGS | 0.024% | 4.4% | 253 |
| MDCO@2004-01-02 |  | -0.024% | -4.4% | 2030 |
| AKN@2004-11-24 | AKRX | -0.023% | -4.2% | 1761 |
| ACAD@2004-05-27 | ACAD | -0.023% | -4.1% | 2245 |
| ZONA@2004-01-02 | RPRX | 0.023% | 4.1% | 674 |
| ICPT@2012-10-11 | ICPT | -0.022% | -4.0% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00078 | 295.4% | 0.2314% | 4.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2227% | -4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1792% | -3.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1787% | -3.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00108 | 146.0% | -0.1571% | -2.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00088 | 170.8% | 0.1505% | 2.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00088 | 134.8% | 0.1182% | 2.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00103 | 112.2% | 0.1156% | 2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00066 | 172.2% | 0.1130% | 2.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00105 | 103.9% | 0.1089% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.25 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **62,260**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
