# r2_sh79_flow_in_constrained_names__fails_n126

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; CI = the fails-only index with the day count over 126 dates (SH77's main index).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / 23% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.37 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.44 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -1.26 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / -0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.40 |
| residual Sharpe after momentum and reversal | 0.35 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.55 |
| rank IC x 100 | -0.08 | -0.07 |
| IC t-stat | -1.37 | -1.05 |
| P&L t-stat, gross, unsmoothed | 1.33 | 1.25 |
| Sharpe, gross, best-net half-life | 0.34 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.43 | **0.35** | 0.01 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.43 | 0.35 | 0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.20 | -0.07 | 0.03 | -0.01 | -0.03 | -0.00 | -0.11 | -0.07 | 0.17 | -0.02 | -0.03 | -0.01 | -0.01 | 0.00 | 0.09 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.44 | 0.43 | -2.74% | 2.98% | 23.6% |
| 2 | -1.57 | 0.27 | -1.80% | 1.86% | 14.8% |
| 5 | -1.15 | 0.27 | -1.38% | 1.45% | 11.5% |
| 10 | -0.85 | 0.30 | -1.07% | 1.19% | 9.5% |
| 20 | -0.64 | 0.29 | -0.87% | 1.00% | 8.0% |
| 40 | -0.47 | 0.29 | -0.69% | 0.88% | 7.0% |
| 60 | -0.33 | 0.34 | -0.53% | 0.83% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.09 | -0.10 | -0.09 | -0.07 | -0.05 | -0.03 | -0.02 | -0.01 | -0.00 | -0.00 | -0.01 | 0.00 | 0.00 | 0.02 | 0.04 | 0.04 | 0.04 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | 0.86 | -2.88 | 0.86 | -2.88 | 1.16 | 0.29 |
| 2013 | 0.24 | 1.10 | -3.08 | 1.10 | -3.08 | 0.43 | -0.48 |
| 2014 | 0.59 | 3.19 | -0.04 | 3.19 | -0.04 | 0.43 | -0.11 |
| 2015 | 0.16 | 0.98 | -2.06 | 0.98 | -2.06 | -1.52 | -2.30 |
| 2016 | -0.28 | -0.34 | -3.30 | -0.34 | -3.30 | 0.74 | -0.04 |
| 2017 | 0.05 | 1.51 | -1.79 | 1.51 | -1.79 | 0.67 | -0.11 |
| 2018 | -0.40 | -0.11 | -3.08 | -0.11 | -3.08 | 0.97 | 0.21 |
| 2019 | -0.39 | -1.71 | -4.42 | -1.71 | -4.42 | 0.07 | -0.63 |
| 2020 | -0.18 | 0.14 | -1.80 | 0.14 | -1.80 | -0.37 | -0.85 |
| 2021 | -0.24 | -0.32 | -2.65 | -0.32 | -2.65 | 1.12 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.43

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.67% against 0.49%).
- Against the market: long side 0.67% a year (Sharpe 0.96), short side -0.18% (Sharpe -0.23; positive = its names lagged the market); long share 137%. Raw: long 8.55%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.00% | 0.00 | 0.32 |
| mid | 59% | 0.29% | 0.39 | 0.34 |
| high | 40% | 0.19% | 0.32 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.043% | -8.9% | 1574 |
| HP@2004-01-02 | HP | 0.035% | 7.2% | 2517 |
| GME@2004-01-02 | GME | 0.033% | 6.8% | 2285 |
| AGIO@2013-07-24 | AGIO | 0.032% | 6.6% | 1868 |
| YELL@2004-01-02 | YRCW | -0.030% | -6.2% | 1386 |
| SNTA@2007-02-06 | MDGL | -0.030% | -6.1% | 1319 |
| OSTK@2004-01-02 | OSTK | 0.029% | 5.9% | 2176 |
| AERI@2013-10-25 | AERI | 0.028% | 5.8% | 1723 |
| NVAX@2004-01-02 | NVAX | 0.028% | 5.7% | 985 |
| IIVI@2004-01-02 | IIVI | 0.028% | 5.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2499% | -5.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 230.9% | -0.2471% | -5.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00117 | 193.5% | -0.2256% | -4.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00111 | 146.0% | -0.1628% | -3.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00114 | 114.4% | 0.1303% | 2.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00115 | 112.2% | -0.1285% | -2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00071 | 171.6% | -0.1220% | -2.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00099 | 119.6% | -0.1181% | -2.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00117 | 95.2% | -0.1117% | -2.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00076 | 145.0% | -0.1101% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.01 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **81,475**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
