# r2_pm33_hi52_recency__s0

Recency of the 252-session closing high as of t-1 (no skip).

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.07 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -67% / 13% / 20% |
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 3.82 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0064 / 3.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.47% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.29 | 0.16 |
| residual Sharpe after momentum and reversal | 0.07 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.27 |
| rank IC x 100 | 0.66 | 0.89 |
| IC t-stat | 3.82 | 3.95 |
| P&L t-stat, gross, unsmoothed | 0.96 | 0.52 |
| Sharpe, gross, best-net half-life | 0.38 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.86 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.38 | **0.07** | 0.75 | 0.00 | 0.90 |
| unsmoothed (h0) | 0.29 | 0.07 | 0.64 | -0.08 | 0.85 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.13 | 0.13 | 0.01 | -0.04 | -0.04 | 0.89 | -0.02 | 0.41 | 0.19 | -0.36 | -0.37 | -0.26 | -0.27 | 0.27 | 0.86 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.29 | -0.34% | 1.02% | 8.1% |
| 2 | 0.02 | 0.30 | 0.08% | 0.63% | 5.0% |
| 5 | 0.10 | 0.33 | 0.33% | 0.50% | 4.0% |
| 10 | 0.16 | 0.36 | 0.52% | 0.43% | 3.4% |
| 20 | 0.18 | 0.37 | 0.63% | 0.37% | 3.0% |
| 40 | 0.19 | 0.36 | 0.68% | 0.34% | 2.7% |
| 60 | 0.22 | 0.38 | 0.79% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | 0.67 | 0.67 | 0.66 | 0.68 | 0.69 | 0.70 | 0.70 | 0.71 | 0.70 | 0.71 | 0.72 | 0.73 | 0.74 | 0.74 | 0.73 | 0.74 | 0.74 | 0.74 | 0.74 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 0.58 | 0.35 | 0.49 | 0.02 | 0.58 | 0.35 |
| 2013 | 0.82 | 0.52 | 0.28 | 1.19 | 0.22 | 0.52 | 0.28 |
| 2014 | 0.46 | 0.05 | -0.20 | 0.59 | -0.07 | 0.05 | -0.20 |
| 2015 | 1.75 | 1.62 | 1.48 | 1.56 | 1.25 | 1.62 | 1.48 |
| 2016 | -0.29 | -1.41 | -1.58 | -1.32 | -1.81 | -1.41 | -1.58 |
| 2017 | 0.47 | 1.11 | 0.92 | 0.25 | -0.28 | 1.11 | 0.92 |
| 2018 | 0.85 | 0.58 | 0.41 | 0.83 | 0.45 | 0.58 | 0.41 |
| 2019 | 0.25 | -0.32 | -0.46 | -0.25 | -0.61 | -0.32 | -0.46 |
| 2020 | 0.68 | 0.43 | 0.31 | 0.03 | -0.17 | 0.43 | 0.31 |
| 2021 | 0.97 | 0.69 | 0.54 | 0.29 | -0.16 | 0.69 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.38

- Top 1% of name-days: -67% of the gross P&L (13% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.33% against 1.36%).
- Against the market: long side 0.90% a year (Sharpe 0.45), short side 0.47% (Sharpe 0.27; positive = its names lagged the market); long share 66%. Raw: long 8.76%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.05% | 0.05 | 0.34 |
| mid | 77% | 1.04% | 0.66 | 0.34 |
| high | 19% | 0.26% | 0.16 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.051% | 3.7% | 695 |
| AEGR@2010-10-22 | AEGR | 0.036% | 2.7% | 817 |
| IMMU@2004-01-02 |  | 0.033% | 2.5% | 926 |
| AVII@2004-01-02 | SRPT | 0.031% | 2.3% | 2328 |
| MOXC@2016-11-15 | MOXC | -0.031% | -2.3% | 85 |
| FATE@2013-10-01 | FATE | 0.031% | 2.3% | 775 |
| NVAX@2004-01-02 | NVAX | 0.030% | 2.2% | 985 |
| TREE@2008-08-21 | TREE | 0.030% | 2.2% | 1742 |
| BLUE@2013-06-19 | BLUE | 0.030% | 2.2% | 1868 |
| TWST@2018-10-31 | TWST | 0.030% | 2.2% | 464 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00171 | 199.7% | 0.3412% | 2.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00130 | 140.1% | 0.1821% | 1.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00226 | 70.5% | 0.1594% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00067 | 230.9% | -0.1543% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1365% | 1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00075 | 172.2% | 0.1294% | 1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00045 | 281.1% | -0.1269% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00065 | 193.5% | -0.1259% | -0.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00109 | 101.1% | 0.1098% | 0.8% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00176 | 61.9% | 0.1090% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: -72% of the gross P&L (12% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.89% against 0.94%).
- Against the market: long side 0.70% a year (Sharpe 0.37), short side 0.23% (Sharpe 0.15; positive = its names lagged the market); long share 75%. Raw: long 8.59%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.10% | 0.09 | 0.34 |
| mid | 68% | 0.64% | 0.47 | 0.34 |
| high | 21% | 0.19% | 0.13 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.034% | 3.6% | 695 |
| BLUE@2013-06-19 | BLUE | 0.027% | 2.9% | 1868 |
| TUP@2004-01-02 | TUP | 0.027% | 2.8% | 2368 |
| TGTX@2013-05-30 | TGTX | 0.026% | 2.8% | 1579 |
| CCw@2015-06-19 | CC | 0.026% | 2.8% | 1385 |
| AEGR@2010-10-22 | AEGR | 0.026% | 2.8% | 817 |
| IMMU@2004-01-02 |  | 0.026% | 2.7% | 921 |
| TREE@2008-08-21 | TREE | 0.025% | 2.7% | 1742 |
| OSTK@2004-01-02 | OSTK | 0.025% | 2.7% | 2181 |
| TROX@2012-06-18 | TROX | 0.024% | 2.6% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00146 | 199.7% | 0.2925% | 3.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00183 | 95.2% | 0.1744% | 1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00085 | 172.2% | 0.1457% | 1.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00092 | 140.1% | 0.1290% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1221% | -1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00109 | 98.0% | 0.1068% | 1.1% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00140 | -75.9% | -0.1064% | -1.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00126 | -82.8% | -0.1042% | -1.1% | yes |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00122 | 85.3% | 0.1038% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00078 | 130.0% | -0.1012% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.60 | 0.84 |

## Trials

Trials in this window, every evaluation counted: **26,952**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
