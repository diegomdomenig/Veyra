# r2_nw4_overnight_news_gap_drift__ctrl_hard_short_h21

Control: as __ctrl_hard_short held 21 sessions.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -148% / 13% / -44% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 79% |
| event IC (scored names only), mean / t-stat | -0.0041 / -1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.77 |
| residual Sharpe after momentum and reversal | 0.77 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.79 |
| rank IC x 100 | 0.18 | 0.12 |
| IC t-stat | 1.75 | 1.33 |
| P&L t-stat, gross, unsmoothed | 2.13 | 2.28 |
| Sharpe, gross, best-net half-life | 0.28 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.77** | -0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.73 | 0.77 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | -0.18 | 0.17 | -0.16 | -0.25 | -0.05 | 0.02 | -0.07 | 0.09 | 0.02 | 0.11 | 0.22 | 0.09 | -0.15 | 0.16 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.73 | -0.62% | 1.26% | 10.0% |
| 2 | -0.38 | 0.63 | -0.46% | 0.97% | 7.7% |
| 5 | -0.37 | 0.54 | -0.45% | 0.86% | 6.8% |
| 10 | -0.35 | 0.45 | -0.44% | 0.75% | 5.9% |
| 20 | -0.29 | 0.36 | -0.38% | 0.61% | 4.8% |
| 40 | -0.18 | 0.32 | -0.26% | 0.48% | 3.8% |
| 60 | -0.17 | 0.28 | -0.25% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.18 | 0.16 | 0.15 | 0.16 | 0.17 | 0.17 | 0.17 | 0.17 | 0.16 | 0.19 | 0.19 | 0.19 | 0.20 | 0.20 | 0.22 | 0.22 | 0.21 | 0.23 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.35 | -1.11 | 0.35 | -1.11 | -0.63 | -1.10 |
| 2013 | -0.37 | -0.80 | -2.33 | -0.80 | -2.33 | -3.21 | -3.78 |
| 2014 | 0.31 | 1.28 | -0.31 | 1.28 | -0.31 | -1.72 | -2.24 |
| 2015 | 0.05 | 0.21 | -1.15 | 0.21 | -1.15 | -0.66 | -1.15 |
| 2016 | -0.06 | 1.35 | 0.22 | 1.35 | 0.22 | 1.55 | 1.18 |
| 2017 | 0.59 | 1.47 | -0.01 | 1.47 | -0.01 | 2.10 | 1.62 |
| 2018 | 0.62 | 2.94 | 1.64 | 2.94 | 1.64 | 2.84 | 2.35 |
| 2019 | 0.52 | -0.44 | -1.79 | -0.44 | -1.79 | 0.24 | -0.26 |
| 2020 | 0.66 | 0.85 | -0.07 | 0.85 | -0.07 | 0.28 | -0.11 |
| 2021 | -0.50 | 0.21 | -0.81 | 0.21 | -0.81 | 0.79 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: -148% of the gross P&L (13% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 0.88% against 0.89%).
- Against the market: long side 0.14% a year (Sharpe 0.18), short side 0.75% (Sharpe 0.59; positive = its names lagged the market); long share 16%. Raw: long 8.00%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.00 | 0.27 |
| mid | 81% | 0.72% | 0.97 | 0.33 |
| high | 19% | 0.17% | 0.26 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.051% | -5.7% | 2014 |
| AVII@2004-01-02 | SRPT | -0.049% | -5.5% | 2328 |
| TSLA@2010-06-29 | TSLA | -0.040% | -4.5% | 2517 |
| TGTX@2013-05-30 | TGTX | -0.040% | -4.5% | 1579 |
| FLGT@2016-09-29 | FLGT | -0.038% | -4.3% | 442 |
| UIS@2004-01-02 | UIS | -0.036% | -4.1% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.036% | -4.0% | 1826 |
| HRS@2004-01-02 | LHX | -0.034% | -3.9% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.033% | -3.7% | 2517 |
| AGIO@2013-07-24 | AGIO | -0.031% | -3.5% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2505% | -2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00122 | 193.5% | -0.2362% | -2.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00079 | 295.4% | 0.2344% | 2.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00176 | 98.0% | -0.1726% | -2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00082 | 199.7% | -0.1641% | -1.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00131 | 124.5% | -0.1636% | -1.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00158 | 95.9% | -0.1517% | -1.7% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00164 | -91.8% | 0.1506% | 1.7% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00142 | 103.9% | -0.1478% | -1.7% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00173 | 83.9% | -0.1455% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.13 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **44,340**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
