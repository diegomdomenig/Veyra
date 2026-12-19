# r2_sh79_flow_in_constrained_names__w21

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; w = 21 (catalogue window).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 87% / 12% / 2% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.60 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.37 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / -0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.40 |
| residual Sharpe after momentum and reversal | 0.40 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.56 |
| rank IC x 100 | -0.03 | -0.04 |
| IC t-stat | -0.60 | -0.62 |
| P&L t-stat, gross, unsmoothed | 1.45 | 1.21 |
| Sharpe, gross, best-net half-life | 0.39 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.40** | 0.01 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.49 | 0.40 | 0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.19 | -0.04 | 0.01 | 0.00 | -0.01 | 0.01 | -0.09 | -0.10 | 0.18 | -0.01 | -0.02 | -0.02 | -0.03 | -0.02 | 0.09 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.37 | 0.49 | -1.59% | 1.91% | 15.1% |
| 2 | -0.88 | 0.38 | -1.03% | 1.22% | 9.7% |
| 5 | -0.67 | 0.40 | -0.80% | 1.02% | 8.1% |
| 10 | -0.58 | 0.34 | -0.72% | 0.90% | 7.1% |
| 20 | -0.49 | 0.30 | -0.65% | 0.79% | 6.3% |
| 40 | -0.34 | 0.33 | -0.49% | 0.71% | 5.6% |
| 60 | -0.20 | 0.39 | -0.31% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.06 | -0.05 | -0.03 | -0.01 | -0.00 | 0.00 | 0.01 | 0.03 | 0.04 | 0.04 | 0.05 | 0.06 | 0.07 | 0.07 | 0.08 | 0.08 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 1.90 | -0.28 | 1.90 | -0.28 | 0.51 | -0.20 |
| 2013 | 0.37 | 1.82 | -0.82 | 1.82 | -0.82 | 0.11 | -0.69 |
| 2014 | 0.64 | 3.19 | 1.02 | 3.19 | 1.02 | 0.24 | -0.27 |
| 2015 | 0.09 | 0.80 | -1.28 | 0.80 | -1.28 | -1.37 | -2.06 |
| 2016 | -0.32 | -1.16 | -3.14 | -1.16 | -3.14 | 1.61 | 0.91 |
| 2017 | -0.02 | 1.69 | -0.52 | 1.69 | -0.52 | 0.94 | 0.24 |
| 2018 | -0.36 | -0.62 | -2.57 | -0.62 | -2.57 | 1.45 | 0.76 |
| 2019 | -0.24 | -1.16 | -2.91 | -1.16 | -2.91 | 0.06 | -0.57 |
| 2020 | -0.21 | 0.14 | -1.18 | 0.14 | -1.18 | -0.60 | -1.04 |
| 2021 | -0.21 | -0.39 | -1.80 | -0.39 | -1.80 | 1.43 | 0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: 87% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 0.78% against 0.57%).
- Against the market: long side 0.65% a year (Sharpe 0.88), short side -0.08% (Sharpe -0.10; positive = its names lagged the market); long share 114%. Raw: long 8.52%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.09% | -0.12 | 0.32 |
| mid | 75% | 0.43% | 0.58 | 0.34 |
| high | 40% | 0.23% | 0.37 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGIO@2013-07-24 | AGIO | 0.037% | 6.5% | 1868 |
| ZGNX@2010-11-23 | ZGNX | -0.035% | -6.1% | 1574 |
| AERI@2013-10-25 | AERI | 0.031% | 5.4% | 1723 |
| RRGB@2004-01-02 | RRGB | 0.030% | 5.3% | 2517 |
| HP@2004-01-02 | HP | 0.030% | 5.2% | 2517 |
| AMC@2013-12-18 | AMC | -0.029% | -5.1% | 1447 |
| YELL@2004-01-02 | YRCW | -0.028% | -4.9% | 1386 |
| ECYT@2011-02-04 |  | -0.026% | -4.6% | 985 |
| ASPS@2009-08-10 | ASPS | -0.026% | -4.5% | 2223 |
| ZONA@2004-01-02 | RPRX | 0.026% | 4.5% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00099 | 281.1% | -0.2776% | -4.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00119 | 193.5% | -0.2300% | -4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1982% | -3.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00133 | 146.0% | -0.1939% | -3.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00094 | 171.6% | -0.1613% | -2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00048 | 295.4% | -0.1405% | -2.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00114 | 120.1% | -0.1368% | -2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00080 | 170.8% | 0.1361% | 2.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00116 | 114.4% | 0.1329% | 2.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00139 | 95.2% | -0.1327% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.09 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **81,363**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
