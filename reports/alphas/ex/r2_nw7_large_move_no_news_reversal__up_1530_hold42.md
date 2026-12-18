# r2_nw7_large_move_no_news_reversal__up_1530_hold42

[1530] up leg entered on the move's day: z1530[k] >= 2.5, no non-LIST article in the close-to-close window of k-1 nor known by 15:30 of k; -z1530[k] at row k, then -z[k] held to k+41 against every other name at 0, ended at k+1 if a non-LIST article is known by 15:30 of k+1.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.61 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.78 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 13% / 2% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.74 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 80% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / 0.71% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.69 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.38 | 0.18 |
| residual Sharpe after momentum and reversal | 0.61 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.71 |
| rank IC x 100 | -0.09 | 0.06 |
| IC t-stat | -0.74 | 0.60 |
| P&L t-stat, gross, unsmoothed | 1.19 | 0.59 |
| Sharpe, gross, best-net half-life | 0.77 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.26 |
| best-net half-life | 20 | 40 |
| style R² | 0.15 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.77 | **0.61** | 0.04 | 0.05 | 0.04 |
| unsmoothed (h0) | 0.38 | -0.03 | 0.06 | 0.19 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.01 | 0.10 | -0.05 | 0.00 | 0.26 | 0.16 | -0.13 | 0.18 | -0.11 | -0.08 | -0.10 | 0.01 | -0.06 | 0.17 | 0.15 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.38 | -0.65% | 1.02% | 8.1% |
| 2 | -0.15 | 0.50 | -0.22% | 0.72% | 5.7% |
| 5 | 0.00 | 0.63 | 0.00% | 0.63% | 5.0% |
| 10 | 0.13 | 0.75 | 0.17% | 0.57% | 4.5% |
| 20 | 0.19 | 0.77 | 0.24% | 0.49% | 3.9% |
| 40 | 0.18 | 0.70 | 0.23% | 0.42% | 3.3% |
| 60 | 0.16 | 0.65 | 0.21% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.13 | -0.16 | -0.16 | -0.17 | -0.15 | -0.17 | -0.17 | -0.19 | -0.20 | -0.21 | -0.24 | -0.25 | -0.24 | -0.27 | -0.26 | -0.29 | -0.34 | -0.36 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 0.26 | -0.49 | 1.60 | 0.47 | 0.26 | -0.49 |
| 2013 | 0.02 | 1.37 | 0.57 | 0.16 | -1.10 | 1.37 | 0.57 |
| 2014 | -0.51 | 0.01 | -0.80 | 0.48 | -0.66 | 0.01 | -0.80 |
| 2015 | 0.30 | 1.31 | 0.66 | 0.48 | -0.51 | 1.31 | 0.66 |
| 2016 | 0.34 | -1.11 | -1.62 | -2.01 | -2.89 | -1.11 | -1.62 |
| 2017 | -0.35 | 1.67 | 1.03 | 0.85 | -0.14 | 1.67 | 1.03 |
| 2018 | -0.14 | 0.99 | 0.25 | 2.02 | 0.89 | 0.99 | 0.25 |
| 2019 | -0.33 | 0.91 | 0.32 | -0.20 | -1.07 | 0.91 | 0.32 |
| 2020 | -0.05 | 1.56 | 1.09 | 0.72 | 0.22 | 1.56 | 1.09 |
| 2021 | 0.03 | 0.91 | 0.49 | 0.48 | -0.17 | 0.91 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.77

- Top 1% of name-days: 47% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 0.96% against 0.98%).
- Against the market: long side 0.28% a year (Sharpe 0.39), short side 0.71% (Sharpe 0.71; positive = its names lagged the market); long share 28%. Raw: long 8.14%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.36% | 0.45 | 0.37 |
| mid | 10% | 0.10% | 0.10 | 0.34 |
| high | 53% | 0.52% | 0.62 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.039% | 4.0% | 2328 |
| NVAX@2004-01-02 | NVAX | 0.037% | 3.8% | 985 |
| APPY@2007-08-28 | RIOT | 0.037% | 3.7% | 439 |
| SNTA@2007-02-06 | MDGL | 0.035% | 3.6% | 1319 |
| GME@2004-01-02 | GME | -0.035% | -3.6% | 2285 |
| MSTR@2004-01-02 | MSTR | -0.033% | -3.3% | 2517 |
| SIG@2004-11-16 | SIG | -0.031% | -3.2% | 2517 |
| SM@2004-01-02 | SM | -0.030% | -3.1% | 2307 |
| ZONA@2004-01-02 | RPRX | 0.030% | 3.0% | 674 |
| ENDP@2004-01-02 | ENDP | -0.029% | -2.9% | 1948 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00204 | 88.3% | -0.1804% | -1.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00134 | 109.7% | -0.1469% | -1.5% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00248 | 57.2% | -0.1419% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1412% | -1.4% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | -0.00241 | 58.5% | -0.1410% | -1.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00208 | -62.9% | 0.1310% | 1.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00158 | -81.2% | 0.1280% | 1.3% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00122 | 103.9% | -0.1267% | -1.3% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00159 | -78.8% | 0.1250% | 1.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00166 | 74.1% | -0.1228% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: -164% of the gross P&L (15% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.71% against 0.62%).
- Against the market: long side 0.34% a year (Sharpe 0.45), short side 0.28% (Sharpe 0.20; positive = its names lagged the market); long share 55%. Raw: long 8.21%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.14% | 0.15 | 0.38 |
| mid | 41% | 0.26% | 0.27 | 0.34 |
| high | 36% | 0.22% | 0.25 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.054% | -8.9% | 1491 |
| GME@2004-01-02 | GME | -0.047% | -7.7% | 2285 |
| GTT@2013-06-17 | GTT | -0.037% | -5.9% | 819 |
| SM@2004-01-02 | SM | -0.034% | -5.6% | 2307 |
| BE@2018-07-25 | BE | -0.032% | -5.2% | 547 |
| CONN@2004-01-02 | CONN | 0.032% | 5.1% | 1970 |
| ATW@2004-01-02 |  | 0.031% | 5.1% | 1469 |
| PCRX@2011-02-03 | PCRX | -0.031% | -5.1% | 2347 |
| PBF@2012-12-13 | PBF | -0.031% | -5.0% | 1974 |
| MYOK@2015-10-29 |  | -0.031% | -5.0% | 797 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00256 | 193.5% | -0.4957% | -8.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00317 | 95.2% | -0.3018% | -4.9% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00397 | 57.2% | -0.2274% | -3.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00238 | 85.3% | -0.2031% | -3.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00169 | 119.6% | -0.2025% | -3.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00172 | 109.7% | -0.1886% | -3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00109 | 170.8% | -0.1856% | -3.0% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00277 | 65.4% | -0.1808% | -2.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00133 | 134.8% | -0.1800% | -2.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00232 | 68.1% | -0.1577% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.02 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **55,652**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
