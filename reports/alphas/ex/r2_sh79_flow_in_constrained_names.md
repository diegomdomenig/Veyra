# r2_sh79_flow_in_constrained_names

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; the catalogue's form, rank.

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 12% / 23% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.38 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.45 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 6.5% |
| cost-model cost a year | 2.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / -0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.37 |
| residual Sharpe after momentum and reversal | 0.33 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.53 |
| rank IC x 100 | -0.08 | -0.07 |
| IC t-stat | -1.38 | -1.07 |
| P&L t-stat, gross, unsmoothed | 1.26 | 1.16 |
| Sharpe, gross, best-net half-life | 0.31 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.33** | 0.01 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.41 | 0.33 | 0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.20 | -0.06 | 0.03 | 0.00 | -0.02 | 0.00 | -0.11 | -0.08 | 0.17 | -0.01 | -0.02 | -0.01 | -0.02 | -0.00 | 0.09 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.45 | 0.41 | -2.76% | 2.97% | 23.6% |
| 2 | -1.59 | 0.24 | -1.84% | 1.86% | 14.7% |
| 5 | -1.18 | 0.24 | -1.41% | 1.45% | 11.5% |
| 10 | -0.90 | 0.24 | -1.13% | 1.19% | 9.4% |
| 20 | -0.68 | 0.24 | -0.92% | 1.00% | 7.9% |
| 40 | -0.50 | 0.25 | -0.75% | 0.87% | 6.9% |
| 60 | -0.35 | 0.31 | -0.57% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.09 | -0.10 | -0.09 | -0.08 | -0.06 | -0.03 | -0.02 | -0.02 | -0.01 | -0.00 | -0.02 | -0.01 | -0.00 | 0.02 | 0.04 | 0.04 | 0.04 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | 0.85 | -2.85 | 0.85 | -2.85 | 0.90 | 0.09 |
| 2013 | 0.23 | 1.05 | -3.16 | 1.05 | -3.16 | 0.47 | -0.44 |
| 2014 | 0.60 | 3.24 | 0.02 | 3.24 | 0.02 | 0.52 | -0.02 |
| 2015 | 0.16 | 0.95 | -2.12 | 0.95 | -2.12 | -1.51 | -2.29 |
| 2016 | -0.28 | -0.27 | -3.24 | -0.27 | -3.24 | 0.68 | -0.11 |
| 2017 | 0.06 | 1.57 | -1.75 | 1.57 | -1.75 | 0.63 | -0.16 |
| 2018 | -0.42 | -0.19 | -3.15 | -0.19 | -3.15 | 0.92 | 0.17 |
| 2019 | -0.42 | -1.87 | -4.57 | -1.87 | -4.57 | -0.09 | -0.79 |
| 2020 | -0.17 | 0.09 | -1.83 | 0.09 | -1.83 | -0.43 | -0.90 |
| 2021 | -0.23 | -0.28 | -2.58 | -0.28 | -2.58 | 1.20 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: 57% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.65% against 0.46%).
- Against the market: long side 0.65% a year (Sharpe 0.91), short side -0.19% (Sharpe -0.23; positive = its names lagged the market); long share 141%. Raw: long 8.53%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.02% | -0.03 | 0.33 |
| mid | 63% | 0.29% | 0.39 | 0.34 |
| high | 42% | 0.19% | 0.32 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.044% | -9.5% | 1574 |
| HP@2004-01-02 | HP | 0.036% | 7.8% | 2517 |
| AGIO@2013-07-24 | AGIO | 0.032% | 7.0% | 1868 |
| SNTA@2007-02-06 | MDGL | -0.031% | -6.7% | 1319 |
| GME@2004-01-02 | GME | 0.030% | 6.5% | 2252 |
| YELL@2004-01-02 | YRCW | -0.030% | -6.4% | 1386 |
| OSTK@2004-01-02 | OSTK | 0.029% | 6.3% | 2181 |
| AERI@2013-10-25 | AERI | 0.028% | 6.0% | 1723 |
| IIVI@2004-01-02 | IIVI | 0.028% | 6.0% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.028% | 6.0% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 230.9% | -0.2542% | -5.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2507% | -5.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00116 | 193.5% | -0.2243% | -4.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00132 | 146.0% | -0.1925% | -4.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00113 | 114.4% | 0.1297% | 2.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00114 | 112.2% | -0.1278% | -2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00071 | 171.6% | -0.1216% | -2.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00100 | 119.6% | -0.1190% | -2.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00081 | 145.0% | -0.1173% | -2.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00117 | 95.2% | -0.1118% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.02 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **81,237**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
