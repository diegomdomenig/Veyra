# r2_nw3_bad_news_drift_asymmetry__ctrl_1530_hard_short

[1530] control: -1 on every name with a non-LIST CORP article known by 15:30 of t (not earnings), whatever its move, held 10 sessions, against every other name at 0 (is it the news or the move?).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.61 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.75 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -190% / 14% / -18% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.93 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.49.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.59 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.65 | 0.58 |
| residual Sharpe after momentum and reversal | 0.61 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.62 |
| rank IC x 100 | 0.33 | 0.07 |
| IC t-stat | 2.93 | 0.63 |
| P&L t-stat, gross, unsmoothed | 1.99 | 1.81 |
| Sharpe, gross, best-net half-life | 0.18 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.11 |
| best-net half-life | 60 | 40 |
| style R² | 0.22 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.66 | **0.61** | 0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.65 | 0.62 | 0.03 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.07 | -0.10 | 0.24 | -0.29 | -0.18 | 0.11 | -0.04 | 0.07 | 0.10 | -0.04 | 0.03 | 0.16 | 0.04 | -0.04 | 0.22 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | 0.65 | -1.61% | 2.20% | 17.4% |
| 2 | -0.81 | 0.66 | -1.07% | 1.68% | 13.3% |
| 5 | -0.62 | 0.57 | -0.84% | 1.36% | 10.8% |
| 10 | -0.44 | 0.47 | -0.63% | 1.05% | 8.3% |
| 20 | -0.31 | 0.35 | -0.48% | 0.77% | 6.1% |
| 40 | -0.24 | 0.25 | -0.39% | 0.56% | 4.4% |
| 60 | -0.24 | 0.18 | -0.41% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.34 | 0.30 | 0.31 | 0.29 | 0.26 | 0.26 | 0.27 | 0.28 | 0.27 | 0.24 | 0.22 | 0.21 | 0.24 | 0.24 | 0.28 | 0.29 | 0.28 | 0.30 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.16 | -1.51 | 0.33 | -1.82 | -0.33 | -0.77 |
| 2013 | -0.35 | -1.57 | -3.50 | -1.23 | -3.52 | -3.50 | -4.03 |
| 2014 | 0.50 | -0.44 | -2.24 | -0.84 | -3.16 | -1.15 | -1.58 |
| 2015 | 0.46 | 0.89 | -0.73 | 0.65 | -1.36 | 0.05 | -0.44 |
| 2016 | -0.18 | 1.07 | -0.27 | 1.42 | -0.34 | 1.38 | 1.00 |
| 2017 | 0.96 | 1.48 | -0.35 | 1.95 | -0.40 | 2.02 | 1.54 |
| 2018 | 0.53 | 1.73 | 0.23 | 1.62 | -0.32 | 1.44 | 1.00 |
| 2019 | 0.42 | -0.47 | -1.87 | -1.08 | -2.85 | 0.55 | 0.09 |
| 2020 | 0.69 | 0.99 | -0.14 | 0.91 | -0.62 | 0.35 | -0.02 |
| 2021 | 0.06 | 1.91 | 0.71 | 2.27 | 0.69 | 0.29 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.66

- Top 1% of name-days: -190% of the gross P&L (14% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 0.94% against 0.86%).
- Against the market: long side 0.16% a year (Sharpe 0.17), short side 0.68% (Sharpe 0.53; positive = its names lagged the market); long share 19%. Raw: long 8.03%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | -0.32% | -0.44 | 0.24 |
| mid | 95% | 0.82% | 0.96 | 0.32 |
| high | 42% | 0.36% | 0.47 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.082% | -9.5% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.073% | -8.5% | 2014 |
| PBYI@2012-10-19 | PBYI | 0.056% | 6.5% | 1951 |
| NKTR@2004-01-02 | NKTR | 0.049% | 5.7% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.045% | -5.2% | 985 |
| AAPL@2004-01-02 | AAPL | -0.044% | -5.1% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.042% | -4.9% | 525 |
| GEB@2004-01-02 | INO | -0.041% | -4.8% | 1305 |
| ARNA@2004-01-02 | ARNA | 0.035% | 4.0% | 1614 |
| WFR@2004-01-02 | SUNE | 0.035% | 4.0% | 671 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00176 | 281.1% | -0.4951% | -5.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00154 | 193.5% | -0.2975% | -3.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00214 | 130.4% | -0.2796% | -3.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00079 | 295.4% | 0.2321% | 2.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00197 | 103.9% | -0.2048% | -2.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00133 | 121.7% | -0.1616% | -1.9% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00189 | 83.9% | -0.1587% | -1.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00120 | 124.5% | -0.1496% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00102 | 134.8% | -0.1378% | -1.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00157 | 87.0% | -0.1366% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: -208% of the gross P&L (15% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 0.96% against 0.84%).
- Against the market: long side 0.10% a year (Sharpe 0.10), short side 0.73% (Sharpe 0.53; positive = its names lagged the market); long share 12%. Raw: long 7.97%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -34% | -0.29% | -0.39 | 0.23 |
| mid | 88% | 0.74% | 0.86 | 0.32 |
| high | 46% | 0.39% | 0.50 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.078% | -9.2% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.062% | -7.3% | 2014 |
| NVAX@2004-01-02 | NVAX | -0.052% | -6.2% | 985 |
| NKTR@2004-01-02 | NKTR | 0.044% | 5.3% | 2517 |
| GEB@2004-01-02 | INO | -0.041% | -4.9% | 1305 |
| AAPL@2004-01-02 | AAPL | -0.040% | -4.8% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.038% | 4.5% | 1951 |
| ARNA@2004-01-02 | ARNA | 0.036% | 4.3% | 1614 |
| CYH@2004-01-02 | CYH | 0.033% | 4.0% | 1699 |
| NVTA@2015-02-12 | NVTA | -0.033% | -3.9% | 819 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00166 | 281.1% | -0.4653% | -5.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00150 | 193.5% | -0.2897% | -3.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00217 | 130.4% | -0.2835% | -3.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00205 | 124.5% | -0.2558% | -3.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00191 | 103.9% | -0.1981% | -2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00143 | 134.8% | -0.1931% | -2.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00157 | 121.7% | -0.1911% | -2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1707% | 2.0% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00184 | 83.9% | -0.1544% | -1.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00137 | 99.8% | -0.1370% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.17 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **34,610**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
