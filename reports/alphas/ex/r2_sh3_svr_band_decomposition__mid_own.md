# r2_sh3_svr_band_decomposition__mid_own

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; mid band divided by the stock's own 126-session sd of daily q*.

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.73 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 14% / -9% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.63 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.63 |
| residual Sharpe after momentum and reversal | 0.73 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.82 |
| rank IC x 100 | 0.02 | 0.03 |
| IC t-stat | 0.36 | 0.48 |
| P&L t-stat, gross, unsmoothed | 2.43 | 2.02 |
| Sharpe, gross, best-net half-life | 0.84 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.84 | **0.73** | 0.03 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.78 | 0.64 | 0.02 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.17 | -0.01 | -0.01 | 0.01 | 0.06 | 0.05 | -0.14 | -0.07 | 0.16 | -0.05 | -0.02 | -0.04 | -0.01 | 0.04 | 0.11 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.35 | 0.78 | -1.56% | 2.21% | 17.5% |
| 2 | -0.72 | 0.58 | -0.84% | 1.26% | 10.0% |
| 5 | -0.41 | 0.61 | -0.48% | 0.95% | 7.5% |
| 10 | -0.19 | 0.65 | -0.23% | 0.77% | 6.1% |
| 20 | -0.00 | 0.71 | -0.00% | 0.63% | 5.0% |
| 40 | 0.20 | 0.79 | 0.26% | 0.53% | 4.2% |
| 60 | 0.30 | 0.84 | 0.41% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.01 | -0.01 | -0.02 | 0.01 | 0.03 | 0.03 | 0.04 | 0.05 | 0.08 | 0.09 | 0.08 | 0.09 | 0.10 | 0.09 | 0.10 | 0.11 | 0.11 | 0.12 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 1.75 | 1.06 | 1.54 | -1.20 | 1.75 | 1.06 |
| 2013 | 0.43 | -0.29 | -1.01 | 1.88 | -1.19 | -0.29 | -1.01 |
| 2014 | 0.72 | 0.99 | 0.44 | 3.50 | 1.08 | 0.99 | 0.44 |
| 2015 | 0.08 | -1.22 | -1.85 | 0.18 | -2.20 | -1.22 | -1.85 |
| 2016 | -0.16 | 1.77 | 1.19 | 0.46 | -1.75 | 1.77 | 1.19 |
| 2017 | -0.08 | 1.21 | 0.59 | 1.23 | -1.41 | 1.21 | 0.59 |
| 2018 | -0.22 | 1.12 | 0.48 | 0.07 | -2.15 | 1.12 | 0.48 |
| 2019 | -0.21 | 0.71 | 0.12 | -1.08 | -3.16 | 0.71 | 0.12 |
| 2020 | -0.11 | 0.28 | -0.08 | 0.38 | -0.92 | 0.28 | -0.08 |
| 2021 | -0.13 | 2.25 | 1.79 | 0.56 | -1.21 | 2.25 | 1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.84

- Top 1% of name-days: 2% of the gross P&L (14% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.33% against 1.16%).
- Against the market: long side 0.59% a year (Sharpe 0.67), short side 0.58% (Sharpe 0.67; positive = its names lagged the market); long share 51%. Raw: long 8.45%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.15% | -0.17 | 0.33 |
| mid | 63% | 0.72% | 0.80 | 0.34 |
| high | 50% | 0.58% | 0.82 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.070% | -6.0% | 2014 |
| CLR@2007-05-15 | CLR | -0.040% | -3.5% | 2517 |
| SGRY@2015-10-01 | SGRY | -0.038% | -3.3% | 464 |
| X@2004-01-02 | X | 0.037% | 3.2% | 2517 |
| IMMU@2004-01-02 |  | 0.036% | 3.1% | 926 |
| ACAD@2004-05-27 | ACAD | -0.035% | -3.1% | 2245 |
| YELL@2004-01-02 | YRCW | 0.035% | 3.0% | 1386 |
| AGIO@2013-07-24 | AGIO | 0.034% | 2.9% | 1868 |
| IPOA@2017-09-29 | SPCE | -0.033% | -2.9% | 545 |
| ESPR@2013-06-26 | ESPR | -0.030% | -2.6% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00247 | 281.1% | -0.6945% | -6.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00179 | 145.0% | -0.2599% | -2.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00183 | 140.1% | -0.2563% | -2.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00281 | 86.9% | 0.2442% | 2.1% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00225 | -91.8% | 0.2065% | 1.8% | yes |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00186 | 110.5% | -0.2055% | -1.8% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00324 | 61.9% | -0.2002% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 230.9% | 0.1932% | 1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00065 | 295.4% | -0.1928% | -1.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00240 | 74.3% | -0.1780% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.14% against 0.90%).
- Against the market: long side 0.72% a year (Sharpe 1.16), short side 0.18% (Sharpe 0.27; positive = its names lagged the market); long share 80%. Raw: long 8.59%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | -0.14% | -0.18 | 0.33 |
| mid | 56% | 0.51% | 0.70 | 0.34 |
| high | 59% | 0.53% | 0.86 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.038% | -4.2% | 1574 |
| AGIO@2013-07-24 | AGIO | 0.033% | 3.6% | 1868 |
| CLR@2007-05-15 | CLR | -0.031% | -3.4% | 2517 |
| GME@2004-01-02 | GME | 0.030% | 3.3% | 2285 |
| HEES@2006-01-31 | HEES | 0.027% | 3.0% | 2412 |
| TCBI@2004-01-02 | TCBI | -0.027% | -3.0% | 2517 |
| HP@2004-01-02 | HP | 0.027% | 3.0% | 2517 |
| SNTA@2007-02-06 | MDGL | -0.027% | -2.9% | 1319 |
| ESPR@2013-06-26 | ESPR | -0.026% | -2.8% | 1762 |
| OSTK@2004-01-02 | OSTK | 0.024% | 2.6% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2510% | -2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00115 | 193.5% | -0.2228% | -2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 230.9% | -0.1960% | -2.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00111 | 146.0% | -0.1616% | -1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00084 | 171.6% | -0.1435% | -1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00092 | 145.0% | -0.1336% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00044 | 295.4% | -0.1300% | -1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00075 | 170.8% | 0.1277% | 1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00111 | 114.4% | 0.1268% | 1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00088 | 130.4% | -0.1154% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.08 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **24,558**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
