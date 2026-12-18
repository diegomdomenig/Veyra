# r2_pm42_signed_volume_co__daily_nov_xmom

__daily_nov with plain 12-1 momentum regressed out each day.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.50 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -100% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 2.22 |
| IC t-stat (Newey-West, 10 lags) | 7.02 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0072 / 7.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.35 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.46 | 0.27 |
| residual Sharpe after momentum and reversal | 0.50 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.45 |
| rank IC x 100 | 0.72 | 0.90 |
| IC t-stat | 7.02 | 6.58 |
| P&L t-stat, gross, unsmoothed | 1.43 | 0.82 |
| Sharpe, gross, best-net half-life | 0.59 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.50** | 0.36 | -0.02 | 0.53 |
| unsmoothed (h0) | 0.46 | 0.30 | 0.33 | -0.01 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.14 | 0.01 | 0.08 | -0.03 | -0.14 | 0.64 | 0.03 | 0.40 | 0.21 | -0.32 | -0.32 | -0.17 | -0.20 | 0.29 | 0.56 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.46 | -0.97% | 1.71% | 13.6% |
| 2 | 0.08 | 0.52 | 0.18% | 0.70% | 5.5% |
| 5 | 0.22 | 0.57 | 0.48% | 0.49% | 3.9% |
| 10 | 0.28 | 0.58 | 0.60% | 0.40% | 3.2% |
| 20 | 0.31 | 0.58 | 0.67% | 0.34% | 2.7% |
| 40 | 0.32 | 0.58 | 0.71% | 0.31% | 2.5% |
| 60 | 0.34 | 0.59 | 0.75% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.73 | 0.73 | 0.73 | 0.74 | 0.74 | 0.75 | 0.77 | 0.77 | 0.77 | 0.77 | 0.77 | 0.77 | 0.77 | 0.77 | 0.77 | 0.75 | 0.74 | 0.75 | 0.76 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.69 | 0.27 | -1.13 | -2.69 | 0.69 | 0.27 |
| 2013 | 0.42 | -0.11 | -0.51 | -0.17 | -1.60 | -0.11 | -0.51 |
| 2014 | 0.32 | -0.71 | -1.12 | -1.36 | -2.86 | -0.71 | -1.12 |
| 2015 | 1.20 | 2.38 | 2.13 | 2.25 | 1.36 | 2.38 | 2.13 |
| 2016 | 0.50 | -0.61 | -0.89 | 0.28 | -0.78 | -0.61 | -0.89 |
| 2017 | 0.86 | 0.91 | 0.61 | 0.47 | -0.68 | 0.91 | 0.61 |
| 2018 | 0.99 | 1.95 | 1.67 | 1.19 | 0.21 | 1.95 | 1.67 |
| 2019 | 0.46 | -1.31 | -1.58 | -0.39 | -1.44 | -1.31 | -1.58 |
| 2020 | 1.37 | 1.07 | 0.90 | 1.33 | 0.82 | 1.07 | 0.90 |
| 2021 | 0.94 | 0.78 | 0.59 | 0.21 | -0.44 | 0.78 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: -100% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.48% against 1.30%).
- Against the market: long side 0.56% a year (Sharpe 0.45), short side 0.71% (Sharpe 0.60; positive = its names lagged the market); long share 44%. Raw: long 8.43%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.39% | 0.47 | 0.33 |
| mid | 40% | 0.52% | 0.50 | 0.34 |
| high | 29% | 0.38% | 0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.057% | -4.4% | 985 |
| AXSM@2015-11-19 | AXSM | -0.041% | -3.2% | 695 |
| CLVS@2011-11-16 | CLVS | 0.039% | 3.0% | 1913 |
| DVAX@2004-02-19 | DVAX | 0.037% | 2.9% | 1029 |
| AMC@2013-12-18 | AMC | -0.037% | -2.8% | 1491 |
| STMP@2004-01-02 |  | 0.035% | 2.7% | 2475 |
| BLNK@2018-02-14 | BLNK | -0.033% | -2.6% | 336 |
| PACB@2010-10-27 | PACB | 0.032% | 2.4% | 881 |
| ICPT@2012-10-11 | ICPT | -0.032% | -2.4% | 2014 |
| BLUE@2013-06-19 | BLUE | 0.032% | 2.4% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00112 | 295.4% | -0.3303% | -2.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00183 | 145.0% | -0.2659% | -2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00087 | 281.1% | -0.2434% | -1.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00221 | 87.3% | -0.1930% | -1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00196 | 95.2% | -0.1866% | -1.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00159 | 101.1% | -0.1603% | -1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00108 | 140.1% | -0.1510% | -1.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00207 | 68.6% | -0.1423% | -1.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00129 | 109.7% | -0.1413% | -1.1% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00169 | 78.6% | 0.1329% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: -148% of the gross P&L (13% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.15% against 0.99%).
- Against the market: long side 0.42% a year (Sharpe 0.36), short side 0.54% (Sharpe 0.48; positive = its names lagged the market); long share 44%. Raw: long 8.30%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.21% | 0.25 | 0.33 |
| mid | 52% | 0.52% | 0.51 | 0.34 |
| high | 27% | 0.27% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.045% | -4.5% | 985 |
| STMP@2004-01-02 |  | 0.041% | 4.1% | 2475 |
| GMCR@2004-01-02 |  | 0.035% | 3.5% | 1068 |
| GME@2004-01-02 | GME | -0.032% | -3.2% | 2285 |
| AMC@2013-12-18 | AMC | -0.032% | -3.2% | 1491 |
| DVAX@2004-02-19 | DVAX | 0.031% | 3.1% | 1029 |
| SDRL@2010-04-15 | SDRL | -0.029% | -3.0% | 1151 |
| BLNK@2018-02-14 | BLNK | -0.029% | -2.9% | 336 |
| AXSM@2015-11-19 | AXSM | -0.029% | -2.9% | 695 |
| BCRX@2004-01-02 | BCRX | -0.029% | -2.9% | 987 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00142 | 145.0% | -0.2054% | -2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00067 | 281.1% | -0.1882% | -1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00137 | 121.7% | -0.1673% | -1.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00184 | 87.3% | -0.1602% | -1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00164 | 95.2% | -0.1561% | -1.6% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00192 | 78.6% | 0.1509% | 1.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00135 | 109.7% | -0.1477% | -1.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00171 | 81.1% | -0.1390% | -1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00099 | 140.1% | -0.1390% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00078 | 171.6% | -0.1343% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.75 | 1.01 |

## Trials

Trials in this window, every evaluation counted: **38,222**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
