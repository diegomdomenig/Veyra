# r2_fc3_fund_breadth__h60

The main score held 60 sessions from t_Q, then no position (fresh news only).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -134% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0082 |
| IC information ratio, annualised | 2.32 |
| IC t-stat (Newey-West, 10 lags) | 6.88 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0087 / 6.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 70% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.41 |
| residual Sharpe after momentum and reversal | 0.36 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.47 |
| rank IC x 100 | 0.82 | 0.92 |
| IC t-stat | 6.88 | 6.73 |
| P&L t-stat, gross, unsmoothed | 1.65 | 1.28 |
| Sharpe, gross, best-net half-life | 0.37 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.36** | 0.38 | 0.01 | 0.58 |
| unsmoothed (h0) | 0.53 | 0.36 | 0.38 | 0.01 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.19 | 0.05 | 0.05 | -0.02 | -0.04 | 0.64 | -0.05 | 0.32 | 0.18 | -0.32 | -0.30 | -0.14 | -0.18 | 0.48 | 0.60 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.53 | -0.04% | 0.99% | 7.8% |
| 2 | 0.02 | 0.43 | 0.03% | 0.70% | 5.5% |
| 5 | -0.02 | 0.34 | -0.04% | 0.57% | 4.5% |
| 10 | 0.05 | 0.34 | 0.11% | 0.42% | 3.3% |
| 20 | 0.08 | 0.34 | 0.19% | 0.36% | 2.9% |
| 40 | 0.11 | 0.36 | 0.27% | 0.33% | 2.6% |
| 60 | 0.13 | 0.37 | 0.30% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.82 | 0.77 | 0.75 | 0.75 | 0.74 | 0.71 | 0.71 | 0.70 | 0.69 | 0.67 | 0.67 | 0.63 | 0.64 | 0.62 | 0.61 | 0.60 | 0.61 | 0.60 | 0.57 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.95 | 1.38 | 0.69 | 1.38 | 0.69 | 0.78 | 0.46 |
| 2013 | 0.50 | -0.15 | -1.15 | -0.15 | -1.15 | -0.16 | -0.55 |
| 2014 | 0.82 | 1.62 | 0.62 | 1.62 | 0.62 | 1.40 | 0.98 |
| 2015 | 1.58 | 1.55 | 0.99 | 1.55 | 0.99 | 1.24 | 0.99 |
| 2016 | 0.34 | -1.04 | -1.58 | -1.04 | -1.58 | -1.27 | -1.49 |
| 2017 | 1.75 | 2.80 | 2.17 | 2.80 | 2.17 | 2.11 | 1.89 |
| 2018 | 0.77 | 0.74 | -0.01 | 0.74 | -0.01 | 0.45 | 0.15 |
| 2019 | -0.06 | -1.25 | -1.92 | -1.25 | -1.92 | -1.30 | -1.59 |
| 2020 | 0.38 | -0.60 | -0.91 | -0.60 | -0.91 | -0.45 | -0.62 |
| 2021 | 1.20 | 1.99 | 1.50 | 1.99 | 1.50 | 1.64 | 1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: -134% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.30% against 1.20%).
- Against the market: long side 1.16% a year (Sharpe 0.72), short side 0.02% (Sharpe 0.02; positive = its names lagged the market); long share 98%. Raw: long 9.04%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.37% | 0.39 | 0.32 |
| mid | 46% | 0.55% | 0.53 | 0.33 |
| high | 22% | 0.27% | 0.24 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.086% | -7.2% | 2087 |
| NVAX@2004-01-02 | NVAX | 0.056% | 4.7% | 878 |
| NVCR@2015-10-02 | NVCR | 0.044% | 3.6% | 995 |
| SRNE@2013-10-25 | SRNE | 0.040% | 3.3% | 800 |
| IMGN@2004-01-02 | IMGN | 0.037% | 3.1% | 1197 |
| ZGNX@2010-11-23 | ZGNX | 0.037% | 3.1% | 806 |
| SM@2004-01-02 | SM | -0.036% | -3.0% | 2092 |
| STRP@2013-08-01 |  | -0.035% | -3.0% | 505 |
| PBYI@2012-10-19 | PBYI | -0.035% | -2.9% | 663 |
| SOLR@2008-07-24 |  | 0.034% | 2.8% | 457 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00332 | 103.9% | -0.3455% | -2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00159 | 172.2% | 0.2734% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 230.9% | 0.2170% | 1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00154 | 134.8% | -0.2072% | -1.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00180 | 88.3% | 0.1588% | 1.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00166 | -92.8% | 0.1537% | 1.3% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00130 | 112.2% | -0.1459% | -1.2% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00199 | 69.6% | 0.1388% | 1.2% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00184 | 74.6% | 0.1374% | 1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00147 | 92.7% | -0.1364% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 0.80 | 0.92 |

## Trials

Trials in this window, every evaluation counted: **20,316**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
