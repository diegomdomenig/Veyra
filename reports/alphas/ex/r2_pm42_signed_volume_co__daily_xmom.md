# r2_pm42_signed_volume_co__daily_xmom

Daily form with plain 12-1 momentum regressed out each day.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 14% / 27% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.95 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | 0.19 |
| residual Sharpe after momentum and reversal | 0.36 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.31 |
| rank IC x 100 | 0.18 | 0.20 |
| IC t-stat | 1.95 | 1.87 |
| P&L t-stat, gross, unsmoothed | 0.63 | 0.57 |
| Sharpe, gross, best-net half-life | 0.48 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.36** | 0.32 | -0.03 | 0.55 |
| unsmoothed (h0) | 0.21 | 0.08 | 0.24 | -0.04 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.14 | 0.17 | 0.00 | -0.02 | -0.00 | 0.66 | 0.03 | 0.19 | 0.22 | -0.26 | -0.29 | -0.27 | -0.22 | 0.19 | 0.52 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 0.21 | -1.41% | 1.56% | 12.4% |
| 2 | -0.24 | 0.26 | -0.46% | 0.70% | 5.6% |
| 5 | -0.08 | 0.32 | -0.15% | 0.51% | 4.1% |
| 10 | 0.02 | 0.37 | 0.04% | 0.42% | 3.4% |
| 20 | 0.10 | 0.41 | 0.18% | 0.37% | 2.9% |
| 40 | 0.15 | 0.45 | 0.30% | 0.33% | 2.6% |
| 60 | 0.19 | 0.48 | 0.38% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.18 | 0.19 | 0.20 | 0.21 | 0.20 | 0.21 | 0.22 | 0.24 | 0.23 | 0.23 | 0.23 | 0.24 | 0.24 | 0.24 | 0.25 | 0.24 | 0.24 | 0.25 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 0.46 | 0.11 | -0.99 | -2.15 | 0.46 | 0.11 |
| 2013 | -0.07 | 0.11 | -0.32 | -0.58 | -2.16 | 0.11 | -0.32 |
| 2014 | -0.08 | -0.44 | -0.84 | -0.68 | -1.97 | -0.44 | -0.84 |
| 2015 | 0.50 | 1.38 | 1.09 | 1.15 | 0.11 | 1.38 | 1.09 |
| 2016 | 0.06 | -0.98 | -1.31 | -0.42 | -1.46 | -0.98 | -1.31 |
| 2017 | 0.22 | 1.20 | 0.90 | 0.37 | -0.75 | 1.20 | 0.90 |
| 2018 | 0.67 | 1.60 | 1.27 | 1.07 | -0.06 | 1.60 | 1.27 |
| 2019 | -0.16 | -1.73 | -2.04 | -0.95 | -1.95 | -1.73 | -2.04 |
| 2020 | 0.77 | 1.18 | 0.98 | 1.52 | 0.96 | 1.18 | 0.98 |
| 2021 | 0.14 | 1.11 | 0.83 | 0.18 | -0.62 | 1.11 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: 74% of the gross P&L (14% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.81% against 0.94%).
- Against the market: long side 0.38% a year (Sharpe 0.30), short side 0.58% (Sharpe 0.62; positive = its names lagged the market); long share 40%. Raw: long 8.23%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.28% | 0.30 | 0.34 |
| mid | 16% | 0.15% | 0.16 | 0.34 |
| high | 54% | 0.51% | 0.59 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.050% | 5.3% | 336 |
| NVAX@2004-01-02 | NVAX | 0.046% | 4.9% | 985 |
| INHX@2004-06-04 |  | 0.043% | 4.6% | 40 |
| AVII@2004-01-02 | SRPT | 0.042% | 4.5% | 2328 |
| GME@2004-01-02 | GME | 0.041% | 4.4% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.038% | -4.1% | 2014 |
| SDRL@2010-04-15 | SDRL | -0.037% | -3.9% | 1151 |
| MAXR@2017-10-10 | MAXR | 0.036% | 3.8% | 752 |
| BLUE@2013-06-19 | BLUE | 0.035% | 3.8% | 1868 |
| AEGR@2010-10-22 | AEGR | 0.034% | 3.6% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00227 | 199.7% | 0.4540% | 4.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00294 | 140.1% | 0.4119% | 4.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00111 | 295.4% | -0.3267% | -3.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00154 | 193.5% | -0.2987% | -3.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2479% | -2.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00133 | 145.0% | -0.1924% | -2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00117 | 146.0% | -0.1709% | -1.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00186 | 87.3% | -0.1624% | -1.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00179 | 85.3% | 0.1530% | 1.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00188 | 81.1% | -0.1527% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 61% of the gross P&L (13% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.34% against 0.40%).
- Against the market: long side 0.15% a year (Sharpe 0.13), short side 0.29% (Sharpe 0.32; positive = its names lagged the market); long share 35%. Raw: long 7.99%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.21% | 0.25 | 0.33 |
| mid | -6% | -0.02% | -0.03 | 0.34 |
| high | 54% | 0.22% | 0.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 |  | 0.036% | 9.0% | 1407 |
| GME@2004-01-02 | GME | 0.034% | 8.3% | 2285 |
| BLNK@2018-02-14 | BLNK | 0.034% | 8.3% | 336 |
| SPWRA@2008-09-30 | SPWR | 0.033% | 8.2% | 2331 |
| NVAX@2004-01-02 | NVAX | 0.033% | 8.1% | 985 |
| STMP@2004-01-02 |  | 0.033% | 8.1% | 2475 |
| GMCR@2004-01-02 |  | 0.032% | 7.9% | 1068 |
| SDRL@2010-04-15 | SDRL | -0.032% | -7.9% | 1151 |
| ESPR@2013-06-26 | ESPR | 0.031% | 7.8% | 1762 |
| AVII@2004-01-02 | SRPT | 0.031% | 7.7% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00169 | 199.7% | 0.3374% | 8.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00204 | 140.1% | 0.2860% | 7.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00095 | 295.4% | -0.2821% | -7.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00156 | 145.0% | -0.2264% | -5.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00099 | 193.5% | -0.1915% | -4.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00062 | 281.1% | -0.1747% | -4.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00120 | 121.7% | -0.1461% | -3.6% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00186 | 78.6% | 0.1460% | 3.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00154 | 85.3% | 0.1318% | 3.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00126 | 103.9% | 0.1307% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.12 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **37,802**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
