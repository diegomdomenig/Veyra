# r2_pr46_lottery_x_cgo__beta

xr(beta_252) x xr(CGO): the risk-return version (Wang, Yan & Yu).

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.21** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.07 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.19 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -463% / 13% / 31% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.43 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.35 | -0.27 |
| residual Sharpe after momentum and reversal | 0.07 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.29 |
| rank IC x 100 | 0.10 | 0.11 |
| IC t-stat | 1.43 | 1.48 |
| P&L t-stat, gross, unsmoothed | -1.00 | -0.81 |
| Sharpe, gross, best-net half-life | 0.21 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.21 | **0.07** | 0.18 | -0.02 | 0.22 |
| unsmoothed (h0) | -0.35 | -0.29 | 0.13 | -0.13 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.19 | -0.20 | 0.02 | 0.02 | -0.10 | 0.41 | 0.06 | 0.07 | 0.23 | -0.10 | -0.18 | 0.07 | -0.05 | 0.01 | 0.31 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | -0.35 | -2.45% | 1.59% | 12.6% |
| 2 | -0.90 | -0.32 | -1.58% | 0.76% | 6.1% |
| 5 | -0.73 | -0.27 | -1.28% | 0.56% | 4.4% |
| 10 | -0.59 | -0.19 | -1.04% | 0.45% | 3.6% |
| 20 | -0.40 | -0.04 | -0.71% | 0.38% | 3.0% |
| 40 | -0.20 | 0.13 | -0.36% | 0.33% | 2.6% |
| 60 | -0.11 | 0.21 | -0.19% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.08 | 0.11 | 0.11 | 0.11 | 0.09 | 0.09 | 0.09 | 0.08 | 0.09 | 0.10 | 0.09 | 0.11 | 0.10 | 0.09 | 0.10 | 0.13 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -1.43 | -1.84 | -2.33 | -3.83 | -1.43 | -1.84 |
| 2013 | 0.35 | 0.64 | 0.11 | 1.01 | -0.61 | 0.64 | 0.11 |
| 2014 | 0.40 | 0.83 | 0.47 | 1.43 | 0.40 | 0.83 | 0.47 |
| 2015 | 0.28 | 1.19 | 0.95 | 0.42 | -0.42 | 1.19 | 0.95 |
| 2016 | 0.43 | -0.19 | -0.50 | -0.16 | -1.22 | -0.19 | -0.50 |
| 2017 | -0.40 | -0.67 | -1.04 | -1.87 | -3.22 | -0.67 | -1.04 |
| 2018 | -0.22 | -0.88 | -1.35 | -2.09 | -3.66 | -0.88 | -1.35 |
| 2019 | 0.38 | 0.79 | 0.45 | 0.08 | -1.09 | 0.79 | 0.45 |
| 2020 | -0.40 | -0.51 | -0.78 | -1.80 | -2.62 | -0.51 | -0.78 |
| 2021 | 0.28 | 1.50 | 1.24 | 0.95 | 0.12 | 1.50 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.21

- Top 1% of name-days: -463% of the gross P&L (13% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.33% against 0.37%).
- Against the market: long side 0.33% a year (Sharpe 0.34), short side 0.05% (Sharpe 0.04; positive = its names lagged the market); long share 87%. Raw: long 8.20%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -126% | -0.47% | -0.32 | 0.35 |
| mid | 174% | 0.64% | 0.65 | 0.33 |
| high | 53% | 0.20% | 0.20 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.040% | 10.7% | 1658 |
| MGNX@2013-10-10 | MGNX | -0.039% | -10.5% | 1742 |
| HTI@2004-11-01 | HALO | -0.038% | -10.2% | 2517 |
| MRTX@2013-07-15 | MRTX | 0.036% | 9.8% | 1112 |
| TGI@2004-01-02 | TGI | -0.032% | -8.7% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.032% | 8.6% | 903 |
| PPC@2009-12-29 | PPC | 0.030% | 8.1% | 2493 |
| SHOP@2015-05-21 | SHOP | 0.029% | 7.9% | 1407 |
| ARWR@2004-09-03 | ARWR | 0.029% | 7.8% | 1429 |
| RNG@2013-09-27 | RNG | 0.028% | 7.6% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00120 | 230.9% | -0.2765% | -7.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00076 | 281.1% | 0.2140% | 5.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00175 | 85.3% | 0.1494% | 4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00074 | 193.5% | -0.1441% | -3.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 130.4% | -0.1399% | -3.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00130 | 98.0% | 0.1270% | 3.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00061 | 199.7% | -0.1220% | -3.3% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00163 | 71.9% | 0.1170% | 3.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00149 | 74.3% | 0.1106% | 3.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00095 | 109.7% | -0.1047% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: 345% of the gross P&L (12% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.60% against -0.61%).
- Against the market: long side -0.27% a year (Sharpe -0.29), short side -0.34% (Sharpe -0.29; positive = its names lagged the market); long share 44%. Raw: long 7.62%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | -0.50% | -0.39 | 0.34 |
| mid | 10% | -0.06% | -0.06 | 0.33 |
| high | 8% | -0.05% | -0.05 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | -0.041% | 6.8% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.038% | 6.2% | 2223 |
| HTI@2004-11-01 | HALO | -0.034% | 5.6% | 2517 |
| GLNG@2004-01-02 | GLNG | -0.033% | 5.4% | 2517 |
| INSM@2004-01-02 | INSM | -0.032% | 5.3% | 2054 |
| MGNX@2013-10-10 | MGNX | -0.029% | 4.8% | 1742 |
| PTLA@2013-05-22 |  | 0.029% | -4.8% | 1426 |
| TROX@2012-06-18 | TROX | 0.028% | -4.6% | 1658 |
| CATM@2007-12-11 |  | -0.027% | 4.5% | 2383 |
| EDIT@2016-02-03 | EDIT | -0.027% | 4.4% | 1219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 230.9% | -0.1778% | 2.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00060 | 295.4% | -0.1775% | 2.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00063 | 281.1% | 0.1771% | -2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00099 | 168.1% | 0.1667% | -2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00087 | 170.8% | -0.1481% | 2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00133 | 103.9% | 0.1386% | -2.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00115 | 119.6% | -0.1371% | 2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 130.4% | -0.1266% | 2.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00095 | 124.5% | -0.1181% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00078 | 145.0% | -0.1137% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.19 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **27,148**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
