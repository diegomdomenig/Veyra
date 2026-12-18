# r2_pr37_max_on_vs_id__on

Companion: plus (overnight MAX ⟂ intraday MAX): gaps should not fade.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.53** |
| Sharpe, gross, unsmoothed | -0.95 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.70 / -0.88 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.42 / -0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 133% / 14% / 1% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.53 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.91 |
| Sharpe, net, traded one session later | -0.91 |
| Sharpe, net of the cost model ($100M) | -1.35 |
| annual return, net of 5 bps | -1.81% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.43% / -0.65% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.53 | 0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.95 | -0.40 |
| residual Sharpe after momentum and reversal | -0.70 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.42 | 0.20 |
| rank IC x 100 | -0.12 | 0.06 |
| IC t-stat | -1.53 | 0.61 |
| P&L t-stat, gross, unsmoothed | -2.69 | -1.26 |
| Sharpe, gross, best-net half-life | -0.53 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.53 | **-0.70** | 0.12 | 0.03 | 0.08 |
| unsmoothed (h0) | -0.95 | -0.88 | 0.04 | -0.08 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.11 | 0.10 | -0.07 | 0.02 | -0.16 | 0.31 | -0.11 | -0.05 | 0.13 | 0.04 | 0.08 | 0.01 | 0.05 | -0.03 | 0.25 | -1.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.49 | -0.95 | -4.05% | 2.26% | 17.9% |
| 2 | -1.92 | -0.94 | -3.10% | 1.33% | 10.6% |
| 5 | -1.73 | -0.94 | -2.89% | 1.06% | 8.4% |
| 10 | -1.55 | -0.91 | -2.73% | 0.88% | 7.0% |
| 20 | -1.30 | -0.78 | -2.42% | 0.72% | 5.7% |
| 40 | -1.05 | -0.63 | -2.04% | 0.57% | 4.6% |
| 60 | -0.91 | -0.53 | -1.81% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.11 | -0.08 | -0.08 | -0.06 | -0.08 | -0.08 | -0.13 | -0.13 | -0.06 | -0.07 | -0.04 | -0.04 | -0.05 | -0.05 | -0.05 | -0.04 | -0.01 | -0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -1.34 | -1.79 | -0.69 | -2.77 | -1.34 | -1.79 |
| 2013 | -0.11 | -0.77 | -1.30 | -0.77 | -3.13 | -0.77 | -1.30 |
| 2014 | -0.30 | -1.98 | -2.44 | -2.08 | -4.39 | -1.98 | -2.44 |
| 2015 | 0.08 | -0.06 | -0.53 | -0.80 | -2.88 | -0.06 | -0.53 |
| 2016 | 0.15 | -1.01 | -1.39 | -0.48 | -2.30 | -1.01 | -1.39 |
| 2017 | 0.08 | 0.33 | -0.08 | 0.26 | -1.83 | 0.33 | -0.08 |
| 2018 | -0.21 | -2.30 | -2.74 | -2.71 | -4.70 | -2.30 | -2.74 |
| 2019 | 0.17 | -0.92 | -1.45 | 0.80 | -1.18 | -0.92 | -1.45 |
| 2020 | -1.17 | -0.86 | -1.14 | -3.29 | -4.17 | -0.86 | -1.14 |
| 2021 | 0.37 | 1.89 | 1.60 | 1.09 | -0.11 | 1.89 | 1.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.53

- Top 1% of name-days: 133% of the gross P&L (14% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -0.82% against -1.05%).
- Against the market: long side -0.43% a year (Sharpe -0.34), short side -0.65% (Sharpe -0.50; positive = its names lagged the market); long share 40%. Raw: long 7.44%, short -8.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | -0.10% | -0.10 | 0.35 |
| mid | 63% | -0.67% | -0.61 | 0.34 |
| high | 27% | -0.29% | -0.28 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.110% | -10.4% | 2285 |
| AVII@2004-01-02 | SRPT | -0.053% | 5.1% | 2328 |
| STMP@2004-01-02 |  | -0.051% | 4.9% | 2475 |
| MARA@2014-07-28 | MARA | 0.050% | -4.7% | 251 |
| RUBI@2014-04-02 | MGNI | 0.046% | -4.4% | 944 |
| GERN@2004-01-02 | GERN | -0.040% | 3.8% | 81 |
| PBYI@2012-10-19 | PBYI | -0.040% | 3.8% | 1951 |
| TDSC@2004-01-02 | DDD | 0.038% | -3.6% | 2434 |
| BTAI@2018-03-08 | BTAI | -0.037% | 3.5% | 442 |
| NFLX@2004-01-02 | NFLX | -0.035% | 3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00161 | 295.4% | -0.4768% | 4.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00136 | 199.7% | -0.2710% | 2.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00188 | 140.1% | -0.2638% | 2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00194 | 134.8% | 0.2616% | -2.5% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00390 | -62.9% | -0.2457% | 2.3% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00238 | -91.8% | -0.2186% | 2.1% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00127 | 172.2% | 0.2179% | -2.1% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00451 | 47.2% | 0.2129% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00091 | 230.9% | -0.2102% | 2.0% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.00445 | 46.8% | -0.2082% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.95

- Top 1% of name-days: 37% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe -0.95 (return a year -1.51% against -1.54%).
- Against the market: long side -0.78% a year (Sharpe -0.77), short side -0.79% (Sharpe -0.77; positive = its names lagged the market); long share 50%. Raw: long 7.09%, short -8.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | -0.18% | -0.21 | 0.34 |
| mid | 47% | -0.72% | -0.78 | 0.34 |
| high | 41% | -0.64% | -0.75 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.051% | -3.3% | 2285 |
| STMP@2004-01-02 |  | -0.040% | 2.6% | 2469 |
| TDSC@2004-01-02 | DDD | 0.036% | -2.3% | 2434 |
| MGNX@2013-10-10 | MGNX | -0.033% | 2.1% | 1742 |
| AERI@2013-10-25 | AERI | -0.031% | 2.0% | 1723 |
| OSTK@2004-01-02 | OSTK | 0.027% | -1.8% | 2181 |
| PTCT@2013-06-20 | PTCT | -0.027% | 1.7% | 1826 |
| ASF@2004-01-02 | NSP | 0.027% | -1.7% | 2517 |
| RH@2012-11-02 | RH | -0.025% | 1.7% | 2055 |
| LL@2007-11-09 | LL | -0.025% | 1.6% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00116 | 193.5% | 0.2240% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00129 | 172.2% | 0.2223% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00066 | 295.4% | -0.1948% | 1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00100 | 146.0% | 0.1465% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1451% | 0.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00131 | 96.0% | 0.1260% | -0.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00139 | 85.8% | 0.1190% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00124 | 95.2% | 0.1182% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 130.4% | -0.1096% | 0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00078 | 140.1% | -0.1093% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.09 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **18,020**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
