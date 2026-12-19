# r2_fq89_believable_earnings_composite__xst_xcbop

Doubt test: __xst at equal CBOP / A_lag (FQ2a), rank residual.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 11% / 15% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 2.01 |
| IC t-stat (Newey-West, 10 lags) | 6.09 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 6.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.30 |
| residual Sharpe after momentum and reversal | 0.68 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.40 |
| rank IC x 100 | 0.44 | 0.56 |
| IC t-stat | 6.09 | 5.52 |
| P&L t-stat, gross, unsmoothed | 2.20 | 0.88 |
| Sharpe, gross, best-net half-life | 0.64 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.33 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.68** | 0.12 | -0.02 | 0.16 |
| unsmoothed (h0) | 0.72 | 0.68 | 0.12 | -0.02 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | 0.10 | 0.01 | 0.01 | -0.07 | 0.32 | 0.11 | 0.35 | 0.01 | -0.24 | -0.40 | -0.27 | -0.37 | 0.25 | 0.33 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.72 | 0.40% | 0.38% | 3.0% |
| 2 | 0.29 | 0.67 | 0.41% | 0.30% | 2.4% |
| 5 | 0.28 | 0.65 | 0.40% | 0.28% | 2.2% |
| 10 | 0.28 | 0.64 | 0.40% | 0.27% | 2.1% |
| 20 | 0.29 | 0.64 | 0.41% | 0.26% | 2.0% |
| 40 | 0.28 | 0.63 | 0.40% | 0.25% | 2.0% |
| 60 | 0.27 | 0.62 | 0.39% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.43 | 0.42 | 0.42 | 0.42 | 0.42 | 0.42 | 0.42 | 0.42 | 0.41 | 0.41 | 0.40 | 0.40 | 0.40 | 0.40 | 0.41 | 0.41 | 0.41 | 0.41 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 0.21 | -0.38 | 0.21 | -0.38 | 0.26 | -0.20 |
| 2013 | 0.16 | -1.10 | -1.69 | -1.10 | -1.69 | -1.35 | -1.81 |
| 2014 | 0.64 | 1.13 | 0.60 | 1.13 | 0.60 | 1.11 | 0.68 |
| 2015 | 0.77 | 2.69 | 2.22 | 2.69 | 2.22 | 2.70 | 2.32 |
| 2016 | 0.29 | 0.31 | -0.13 | 0.31 | -0.13 | 0.30 | -0.06 |
| 2017 | 0.47 | 0.78 | 0.32 | 0.78 | 0.32 | 0.60 | 0.22 |
| 2018 | 0.82 | 2.26 | 1.84 | 2.26 | 1.84 | 2.00 | 1.66 |
| 2019 | 0.35 | 0.56 | 0.14 | 0.56 | 0.14 | 0.22 | -0.12 |
| 2020 | 0.10 | 0.01 | -0.34 | 0.01 | -0.34 | 0.07 | -0.22 |
| 2021 | 0.51 | 0.50 | 0.11 | 0.50 | 0.11 | 0.55 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 3% of the gross P&L (11% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.12% against 1.03%).
- Against the market: long side 0.63% a year (Sharpe 0.53), short side 0.39% (Sharpe 0.41; positive = its names lagged the market); long share 62%. Raw: long 8.50%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.71% | 0.89 | 0.31 |
| mid | 23% | 0.24% | 0.30 | 0.32 |
| high | 8% | 0.08% | 0.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPWR@2004-11-19 | MPWR | 0.047% | 4.5% | 2468 |
| NVDA@2004-01-02 | NVDA | 0.046% | 4.4% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.041% | -4.0% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.039% | 3.8% | 1449 |
| ENPH@2012-03-30 | ENPH | -0.037% | -3.6% | 705 |
| IMMU@2004-01-02 |  | 0.035% | 3.4% | 869 |
| TDG@2006-03-15 | TDG | 0.035% | 3.4% | 2517 |
| ENTG@2004-01-02 | ENTG | 0.034% | 3.2% | 2479 |
| LCC@2005-09-27 | AAL | -0.034% | -3.2% | 2516 |
| TNDM@2013-11-14 | TNDM | 0.033% | 3.2% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00123 | 199.7% | -0.2447% | -2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00109 | 168.1% | 0.1840% | 1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00091 | 171.6% | -0.1555% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00048 | 295.4% | 0.1423% | 1.4% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00139 | 92.4% | 0.1287% | 1.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00130 | 98.0% | 0.1271% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00055 | 230.9% | 0.1266% | 1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 130.4% | -0.1172% | -1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00093 | 124.5% | -0.1154% | -1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00075 | 151.2% | 0.1139% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.43 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **89,931**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
