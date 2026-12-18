# r2_ow38_cost_basis_overhang__qend_xpx

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; quarter-end gain, resid as __xpx.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.69 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.83 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 16% / -10% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.59 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 3.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 1.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.62 | 0.25 |
| residual Sharpe after momentum and reversal | 0.69 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.45 |
| rank IC x 100 | 0.37 | 0.56 |
| IC t-stat | 3.59 | 4.18 |
| P&L t-stat, gross, unsmoothed | 1.74 | 0.67 |
| Sharpe, gross, best-net half-life | 0.76 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.76 | **0.69** | 0.06 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.62 | 0.40 | 0.11 | 0.14 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | -0.06 | 0.06 | 0.02 | -0.20 | 0.13 | -0.05 | 0.67 | -0.02 | -0.26 | -0.25 | -0.04 | -0.22 | 0.20 | 0.58 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.62 | -0.11% | 1.40% | 11.1% |
| 2 | 0.23 | 0.62 | 0.55% | 0.71% | 5.6% |
| 5 | 0.27 | 0.60 | 0.65% | 0.53% | 4.2% |
| 10 | 0.31 | 0.60 | 0.73% | 0.44% | 3.5% |
| 20 | 0.37 | 0.64 | 0.85% | 0.38% | 3.0% |
| 40 | 0.46 | 0.72 | 1.04% | 0.33% | 2.6% |
| 60 | 0.51 | 0.76 | 1.11% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.38 | 0.38 | 0.37 | 0.38 | 0.39 | 0.38 | 0.37 | 0.36 | 0.36 | 0.37 | 0.37 | 0.38 | 0.39 | 0.38 | 0.38 | 0.38 | 0.39 | 0.42 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.54 | 0.18 | 0.02 | -0.96 | 0.54 | 0.18 |
| 2013 | 0.16 | -0.41 | -0.76 | 0.07 | -0.91 | -0.41 | -0.76 |
| 2014 | 0.18 | 1.87 | 1.55 | 1.03 | 0.10 | 1.87 | 1.55 |
| 2015 | 0.39 | 2.87 | 2.54 | 2.35 | 1.49 | 2.87 | 2.54 |
| 2016 | -0.09 | 0.09 | -0.11 | -0.57 | -1.12 | 0.09 | -0.11 |
| 2017 | 0.51 | 1.83 | 1.54 | 1.73 | 0.91 | 1.83 | 1.54 |
| 2018 | 0.28 | -0.26 | -0.53 | 0.06 | -0.68 | -0.26 | -0.53 |
| 2019 | 0.90 | 0.85 | 0.54 | 0.65 | -0.09 | 0.85 | 0.54 |
| 2020 | 0.64 | 1.43 | 1.17 | 1.67 | 1.11 | 1.43 | 1.17 |
| 2021 | 0.55 | 0.05 | -0.12 | -0.03 | -0.49 | 0.05 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.76

- Top 1% of name-days: -56% of the gross P&L (16% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.77% against 1.68%).
- Against the market: long side 0.59% a year (Sharpe 0.44), short side 1.06% (Sharpe 0.59; positive = its names lagged the market); long share 36%. Raw: long 8.47%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.62% | 0.58 | 0.36 |
| mid | 50% | 0.85% | 0.74 | 0.34 |
| high | 12% | 0.21% | 0.18 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.076% | 4.5% | 2014 |
| STRP@2013-08-01 |  | 0.072% | 4.3% | 565 |
| NVAX@2004-01-02 | NVAX | -0.070% | -4.1% | 985 |
| AVII@2004-01-02 | SRPT | -0.058% | -3.4% | 2328 |
| AXSM@2015-11-19 | AXSM | -0.052% | -3.1% | 695 |
| ITMN@2004-01-02 |  | -0.052% | -3.1% | 691 |
| PBYI@2012-10-19 | PBYI | 0.043% | 2.6% | 1951 |
| TUSK@2016-10-14 | TUSK | -0.042% | -2.5% | 294 |
| ADNT@2016-10-31 | ADNT | -0.041% | -2.5% | 1048 |
| TGTX@2013-05-30 | TGTX | -0.040% | -2.4% | 1579 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00218 | 281.1% | 0.6121% | 3.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00238 | 199.7% | -0.4744% | -2.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00230 | 140.1% | -0.3221% | -1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00167 | 170.8% | -0.2849% | -1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00179 | 145.0% | -0.2588% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00133 | 193.5% | -0.2578% | -1.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00351 | 68.6% | -0.2408% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00156 | 151.2% | 0.2357% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00073 | 295.4% | 0.2147% | 1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00170 | 121.7% | 0.2068% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: -67% of the gross P&L (16% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.64% against 1.54%).
- Against the market: long side 0.61% a year (Sharpe 0.35), short side 0.92% (Sharpe 0.46; positive = its names lagged the market); long share 40%. Raw: long 8.50%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.54% | 0.45 | 0.36 |
| mid | 69% | 1.06% | 0.84 | 0.34 |
| high | -4% | -0.06% | -0.05 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.090% | 5.9% | 2011 |
| NVAX@2004-01-02 | NVAX | -0.066% | -4.3% | 985 |
| STRP@2013-08-01 |  | 0.066% | 4.3% | 565 |
| AVII@2004-01-02 | SRPT | -0.049% | -3.2% | 2325 |
| OVAS@2013-04-30 | OVAS | 0.044% | 2.8% | 463 |
| MAXR@2017-10-10 | MAXR | -0.043% | -2.8% | 748 |
| ITCI@2014-01-31 | ITCI | -0.042% | -2.7% | 1595 |
| ATRA@2014-10-16 | ATRA | -0.042% | -2.7% | 1562 |
| PBYI@2012-10-19 | PBYI | 0.041% | 2.6% | 1951 |
| NNBR@2004-02-06 | NNBR | 0.040% | 2.6% | 1153 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00170 | 281.1% | 0.4766% | 3.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00149 | 295.4% | 0.4403% | 2.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00195 | 199.7% | -0.3895% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00196 | 193.5% | -0.3787% | -2.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00204 | 170.8% | -0.3492% | -2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00191 | 151.2% | 0.2893% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00197 | 145.0% | -0.2860% | -1.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00197 | 140.1% | -0.2760% | -1.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00219 | 109.7% | -0.2408% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00154 | 146.0% | 0.2253% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.34 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **35,240**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
