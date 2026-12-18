# r2_pm6_id_mom_term__sign_w126

Up/down-day balance of the industry-relative intraday return, 6-1.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.59 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -91% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.82 |
| IC t-stat (Newey-West, 10 lags) | 5.97 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0071 / 5.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 1.18% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 1.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.31 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.42 | 0.17 |
| residual Sharpe after momentum and reversal | 0.59 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.38 |
| rank IC x 100 | 0.71 | 0.87 |
| IC t-stat | 5.97 | 5.25 |
| P&L t-stat, gross, unsmoothed | 1.35 | 0.52 |
| Sharpe, gross, best-net half-life | 0.58 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.79 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.59** | 0.60 | -0.02 | 0.81 |
| unsmoothed (h0) | 0.42 | 0.26 | 0.51 | -0.04 | 0.71 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.16 | 0.06 | 0.05 | -0.04 | -0.10 | 0.83 | 0.02 | 0.39 | 0.20 | -0.35 | -0.36 | -0.20 | -0.25 | 0.27 | 0.79 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.42 | -0.79% | 1.69% | 13.5% |
| 2 | 0.10 | 0.47 | 0.28% | 0.78% | 6.2% |
| 5 | 0.22 | 0.50 | 0.60% | 0.55% | 4.4% |
| 10 | 0.25 | 0.50 | 0.71% | 0.45% | 3.6% |
| 20 | 0.28 | 0.50 | 0.81% | 0.38% | 3.0% |
| 40 | 0.34 | 0.53 | 1.00% | 0.34% | 2.7% |
| 60 | 0.39 | 0.58 | 1.18% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.72 | 0.73 | 0.72 | 0.73 | 0.73 | 0.74 | 0.76 | 0.75 | 0.75 | 0.75 | 0.74 | 0.73 | 0.74 | 0.73 | 0.74 | 0.74 | 0.74 | 0.74 | 0.74 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 1.44 | 1.18 | 0.09 | -0.85 | 1.44 | 1.18 |
| 2013 | 0.46 | 0.95 | 0.64 | 0.14 | -0.97 | 0.95 | 0.64 |
| 2014 | 0.57 | 0.83 | 0.47 | 0.92 | -0.26 | 0.83 | 0.47 |
| 2015 | 1.40 | 1.43 | 1.26 | 1.46 | 0.84 | 1.43 | 1.26 |
| 2016 | 0.47 | -0.72 | -0.93 | 0.02 | -0.90 | -0.72 | -0.93 |
| 2017 | 0.74 | 0.89 | 0.65 | 0.88 | -0.01 | 0.89 | 0.65 |
| 2018 | 1.27 | 1.75 | 1.55 | 1.78 | 1.02 | 1.75 | 1.55 |
| 2019 | 0.48 | -0.54 | -0.71 | 0.02 | -0.69 | -0.54 | -0.71 |
| 2020 | 0.75 | 0.43 | 0.30 | -0.12 | -0.53 | 0.43 | 0.30 |
| 2021 | 0.65 | 0.43 | 0.25 | -0.24 | -0.91 | 0.43 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: -91% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.88% against 1.76%).
- Against the market: long side 0.67% a year (Sharpe 0.40), short side 1.08% (Sharpe 0.69; positive = its names lagged the market); long share 38%. Raw: long 8.53%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.56% | 0.51 | 0.34 |
| mid | 52% | 0.91% | 0.65 | 0.34 |
| high | 16% | 0.28% | 0.21 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.044% | 2.5% | 989 |
| AMC@2013-12-18 | AMC | -0.043% | -2.5% | 1491 |
| BLNK@2018-02-14 | BLNK | -0.042% | -2.4% | 336 |
| NVAX@2004-01-02 | NVAX | -0.035% | -2.0% | 985 |
| MOXC@2016-11-15 | MOXC | -0.034% | -2.0% | 85 |
| PCYC@2004-01-02 |  | 0.034% | 1.9% | 857 |
| DVAX@2004-02-19 | DVAX | 0.032% | 1.8% | 1029 |
| CTRN@2005-05-18 | CTRN | 0.032% | 1.8% | 2517 |
| RGEN@2004-01-02 | RGEN | 0.032% | 1.8% | 1911 |
| CLVS@2011-11-16 | CLVS | 0.030% | 1.7% | 1913 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 230.9% | -0.2615% | -1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00217 | 95.2% | -0.2068% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00104 | 171.6% | -0.1788% | -1.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00153 | 109.7% | -0.1679% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00107 | 146.0% | -0.1559% | -0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00155 | 97.6% | -0.1511% | -0.9% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00175 | 78.6% | 0.1377% | 0.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00211 | -62.9% | 0.1325% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00104 | 121.7% | -0.1271% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00043 | 295.4% | -0.1259% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: -127% of the gross P&L (13% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.26% against 1.15%).
- Against the market: long side 0.35% a year (Sharpe 0.25), short side 0.79% (Sharpe 0.55; positive = its names lagged the market); long share 31%. Raw: long 8.22%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.24% | 0.24 | 0.34 |
| mid | 65% | 0.75% | 0.61 | 0.34 |
| high | 15% | 0.17% | 0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.043% | 3.7% | 989 |
| STMP@2004-01-02 |  | 0.033% | 2.9% | 2475 |
| CLVS@2011-11-16 | CLVS | 0.032% | 2.8% | 1913 |
| UNFI@2004-01-02 | UNFI | 0.028% | 2.4% | 2517 |
| DVAX@2004-02-19 | DVAX | 0.028% | 2.4% | 1029 |
| AXK@2004-01-02 | AXDX | -0.027% | -2.4% | 1302 |
| CREE@2004-01-02 | WOLF | 0.027% | 2.4% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.027% | 2.3% | 2517 |
| GPAC@2015-10-29 | PRPL | 0.027% | 2.3% | 442 |
| GDOT@2010-07-22 | GDOT | 0.026% | 2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00133 | 171.6% | -0.2285% | -2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00099 | 146.0% | -0.1442% | -1.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00131 | 109.7% | -0.1435% | -1.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00152 | 91.1% | -0.1383% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00104 | 130.0% | -0.1356% | -1.2% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00165 | 81.1% | -0.1339% | -1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00106 | 121.7% | -0.1287% | -1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00043 | 295.4% | -0.1265% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00118 | 95.2% | -0.1127% | -1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00083 | 119.6% | -0.0994% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.75 | 0.89 |

## Trials

Trials in this window, every evaluation counted: **5,868**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
