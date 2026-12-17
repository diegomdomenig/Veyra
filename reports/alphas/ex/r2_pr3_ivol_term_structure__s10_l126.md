# r2_pr3_ivol_term_structure__s10_l126

Minus ln(iv_10 / iv_126 before it).

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.05 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.02 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 308% / 14% / 147% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / -0.39% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.08 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.11 | 0.04 |
| residual Sharpe after momentum and reversal | 0.05 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | -0.03 |
| rank IC x 100 | 0.11 | 0.07 |
| IC t-stat | 1.71 | 0.96 |
| P&L t-stat, gross, unsmoothed | 0.37 | 0.12 |
| Sharpe, gross, best-net half-life | 0.15 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.16 | **0.05** | 0.10 | 0.01 | 0.07 |
| unsmoothed (h0) | 0.11 | 0.10 | 0.04 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.16 | 0.30 | -0.09 | 0.03 | 0.30 | 0.29 | -0.03 | 0.17 | -0.22 | -0.14 | -0.25 | -0.26 | -0.18 | 0.19 | 0.35 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.94 | 0.11 | -3.82% | 3.72% | 29.5% |
| 2 | -1.82 | 0.01 | -2.46% | 2.23% | 17.7% |
| 5 | -1.29 | 0.03 | -1.88% | 1.67% | 13.3% |
| 10 | -0.86 | 0.09 | -1.36% | 1.26% | 10.0% |
| 20 | -0.55 | 0.13 | -0.95% | 0.93% | 7.4% |
| 40 | -0.36 | 0.16 | -0.66% | 0.71% | 5.6% |
| 60 | -0.31 | 0.15 | -0.58% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.06 | 0.02 | 0.04 | 0.04 | 0.01 | 0.01 | -0.02 | -0.01 | -0.01 | -0.05 | -0.07 | -0.06 | -0.06 | -0.04 | -0.01 | -0.02 | -0.01 | 0.00 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.61 | -0.15 | 1.36 | -2.70 | 0.41 | -0.25 |
| 2013 | 0.13 | 0.04 | -0.81 | 0.13 | -4.05 | 0.25 | -0.49 |
| 2014 | 0.31 | 1.73 | 0.96 | 0.76 | -3.05 | 1.83 | 1.18 |
| 2015 | 0.08 | 0.75 | 0.18 | 0.25 | -3.15 | 0.72 | 0.23 |
| 2016 | -0.02 | -1.41 | -1.96 | -1.08 | -4.48 | -1.10 | -1.57 |
| 2017 | 0.35 | -0.46 | -1.18 | 0.94 | -2.88 | -0.61 | -1.26 |
| 2018 | -0.06 | 1.25 | 0.52 | -0.51 | -4.11 | 1.15 | 0.52 |
| 2019 | -0.10 | -0.99 | -1.70 | -1.18 | -4.66 | -1.09 | -1.71 |
| 2020 | 0.31 | 0.98 | 0.65 | 0.63 | -1.19 | 0.96 | 0.66 |
| 2021 | -0.07 | -0.58 | -0.94 | -0.16 | -2.64 | -0.66 | -0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.16

- Top 1% of name-days: 308% of the gross P&L (14% of the absolute contributions); top 10 names: 147%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.04% against 0.30%).
- Against the market: long side 0.73% a year (Sharpe 0.57), short side -0.37% (Sharpe -0.42; positive = its names lagged the market); long share 201%. Raw: long 8.51%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -165% | -0.49% | -0.46 | 0.33 |
| mid | 111% | 0.33% | 0.33 | 0.34 |
| high | 154% | 0.46% | 0.51 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.100% | 33.6% | 2328 |
| NVAX@2004-01-02 | NVAX | 0.063% | 21.4% | 985 |
| AMC@2013-12-18 | AMC | 0.057% | 19.2% | 1391 |
| OMI@2004-01-02 | OMI | 0.047% | 15.9% | 2367 |
| NABI@2004-01-02 | VXRT | 0.046% | 15.3% | 316 |
| IMMU@2004-01-02 |  | 0.045% | 15.2% | 826 |
| AVN@2004-01-02 |  | 0.041% | 13.8% | 169 |
| SRNE@2013-10-25 | SRNE | 0.040% | 13.6% | 785 |
| GME@2004-01-02 | GME | -0.040% | -13.6% | 2285 |
| TTD@2016-09-21 | TTD | 0.038% | 12.8% | 970 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00247 | 199.7% | 0.4938% | 16.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00301 | 145.0% | 0.4370% | 14.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00122 | 295.4% | 0.3594% | 12.1% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00135 | 229.0% | 0.3089% | 10.4% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00549 | 46.8% | 0.2571% | 8.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00267 | 85.3% | 0.2278% | 7.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00218 | 98.0% | 0.2133% | 7.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00214 | 95.2% | 0.2038% | 6.9% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00250 | 78.6% | 0.1963% | 6.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00199 | 96.0% | 0.1912% | 6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -382% of the gross P&L (12% of the absolute contributions); top 10 names: 118%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.14% against 0.15%).
- Against the market: long side 0.43% a year (Sharpe 0.54), short side -0.26% (Sharpe -0.32; positive = its names lagged the market); long share 263%. Raw: long 8.26%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -152% | -0.23% | -0.26 | 0.33 |
| mid | 175% | 0.26% | 0.33 | 0.33 |
| high | 77% | 0.11% | 0.15 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.041% | 27.6% | 985 |
| OSTK@2004-01-02 | OSTK | -0.033% | -22.3% | 2181 |
| OMI@2004-01-02 | OMI | 0.031% | 20.9% | 2367 |
| SLCA@2012-02-01 | SLCA | 0.028% | 19.1% | 1640 |
| CCXI@2012-02-08 | CCXI | 0.028% | 19.0% | 383 |
| CLVS@2011-11-16 | CLVS | 0.027% | 18.4% | 1813 |
| KERX@2004-01-02 | KERX | 0.027% | 18.0% | 1012 |
| PVAC@2016-12-28 | PVAC | 0.026% | 17.7% | 340 |
| ELF@2016-09-22 | ELF | -0.026% | -17.6% | 970 |
| VHC@2007-12-26 | VHC | 0.025% | 17.0% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00138 | 121.7% | -0.1676% | -11.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00108 | 145.0% | 0.1561% | 10.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00075 | 199.7% | 0.1492% | 10.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00100 | 146.0% | 0.1467% | 9.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00078 | 170.8% | -0.1327% | -8.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00108 | 119.6% | -0.1289% | -8.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00064 | 193.5% | -0.1240% | -8.3% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00054 | 229.0% | -0.1237% | -8.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00135 | -86.4% | 0.1164% | 7.8% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00097 | 120.1% | 0.1159% | 7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.07 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **520**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
