# r2_pm59_seasonality_resid__rel

Industry-relative return (no beta) over years 1-4, over its sd sqrt(21).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.06 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -263% / 13% / -29% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 3.69 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.12 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | -0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.18 | -0.01 |
| residual Sharpe after momentum and reversal | 0.06 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.03 |
| rank IC x 100 | 0.32 | 0.34 |
| IC t-stat | 3.69 | 2.97 |
| P&L t-stat, gross, unsmoothed | 0.55 | -0.02 |
| Sharpe, gross, best-net half-life | 0.07 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.18 | **0.06** | 0.13 | 0.00 | 0.10 |
| unsmoothed (h0) | 0.18 | 0.06 | 0.13 | 0.00 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | 0.13 | 0.08 | -0.05 | -0.01 | 0.47 | -0.05 | 0.67 | -0.01 | -0.39 | -0.41 | -0.27 | -0.34 | 0.32 | 0.60 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.12 | 0.18 | -3.87% | 3.94% | 31.3% |
| 2 | -1.06 | 0.04 | -1.98% | 1.81% | 14.3% |
| 5 | -0.83 | -0.03 | -1.62% | 1.30% | 10.3% |
| 10 | -0.72 | -0.10 | -1.47% | 1.02% | 8.1% |
| 20 | -0.58 | -0.10 | -1.27% | 0.80% | 6.4% |
| 40 | -0.38 | -0.01 | -0.91% | 0.63% | 5.0% |
| 60 | -0.25 | 0.07 | -0.63% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.24 | 0.22 | 0.15 | 0.10 | 0.13 | 0.10 | 0.08 | 0.08 | 0.05 | 0.03 | 0.03 | 0.03 | 0.01 | -0.04 | -0.08 | -0.05 | -0.09 | -0.10 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 2.22 | -1.21 | 2.22 | -1.21 | -0.28 | -0.84 |
| 2013 | 0.33 | 1.04 | -2.86 | 1.04 | -2.86 | -0.36 | -0.99 |
| 2014 | 0.47 | 1.59 | -1.41 | 1.59 | -1.41 | 1.11 | 0.59 |
| 2015 | 1.09 | 2.91 | 0.28 | 2.91 | 0.28 | 2.14 | 1.79 |
| 2016 | 0.37 | -0.50 | -2.34 | -0.50 | -2.34 | -2.02 | -2.27 |
| 2017 | 1.23 | 2.71 | -0.03 | 2.71 | -0.03 | -0.62 | -1.08 |
| 2018 | 0.06 | 0.48 | -2.15 | 0.48 | -2.15 | -1.15 | -1.53 |
| 2019 | -0.51 | -2.24 | -4.73 | -2.24 | -4.73 | -0.45 | -0.76 |
| 2020 | -0.12 | -1.27 | -2.87 | -1.27 | -2.87 | 2.17 | 1.92 |
| 2021 | -0.23 | -1.52 | -3.26 | -1.52 | -3.26 | -0.26 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.18

- Top 1% of name-days: -263% of the gross P&L (13% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.41% against 0.32%).
- Against the market: long side 0.40% a year (Sharpe 0.35), short side -0.10% (Sharpe -0.10; positive = its names lagged the market); long share 131%. Raw: long 8.28%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 0.26% | 0.26 | 0.34 |
| mid | 12% | 0.04% | 0.04 | 0.33 |
| high | 7% | 0.02% | 0.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.050% | -15.3% | 2285 |
| WATT@2014-03-28 | WATT | -0.042% | -13.0% | 669 |
| TGTX@2013-05-30 | TGTX | -0.039% | -12.1% | 1501 |
| DXCM@2005-04-14 | DXCM | 0.038% | 11.9% | 2517 |
| ITEK@2015-02-18 | RCKT | -0.032% | -10.0% | 483 |
| W@2014-10-02 | W | 0.030% | 9.3% | 1325 |
| EXAS@2004-01-02 | EXAS | 0.029% | 9.1% | 2517 |
| ANAB@2017-01-26 | ANAB | -0.029% | -9.1% | 742 |
| AIMT@2015-08-06 |  | 0.029% | 8.9% | 820 |
| ARWR@2004-09-03 | ARWR | -0.029% | -8.9% | 1429 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00164 | 170.8% | 0.2806% | 8.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00167 | 168.1% | -0.2803% | -8.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00167 | 112.4% | -0.1874% | -5.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00188 | 92.4% | 0.1739% | 5.4% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00235 | 72.9% | -0.1711% | -5.3% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00194 | -78.8% | -0.1531% | -4.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00183 | 83.4% | -0.1525% | -4.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00130 | 114.4% | 0.1487% | 4.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00163 | -89.9% | 0.1467% | 4.6% | yes |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00190 | -75.9% | -0.1445% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.27 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **44,242**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
