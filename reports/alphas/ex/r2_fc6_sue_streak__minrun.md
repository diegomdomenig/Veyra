# r2_fc6_sue_streak__minrun

sign(eps_sue) x min(L, Lr, 6)/6 x min(|eps_sue|, 3)/3 where the EPS and revenue surprises share a sign, 0 where they differ (EPS and revenue runs laid separately, each dated by its release); held 60 sessions (FC6 d).

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.07 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -233% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 2.21 |
| IC t-stat (Newey-West, 10 lags) | 6.93 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 36% |
| event IC (scored names only), mean / t-stat | 0.0110 / 6.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.36 | 0.23 |
| residual Sharpe after momentum and reversal | 0.07 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.26 |
| rank IC x 100 | 0.80 | 0.93 |
| IC t-stat | 6.93 | 6.55 |
| P&L t-stat, gross, unsmoothed | 1.18 | 0.73 |
| Sharpe, gross, best-net half-life | 0.24 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | -0.05 |
| best-net half-life | 60 | 20 |
| style R² | 0.68 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.36 | **0.07** | 0.41 | 0.01 | 0.63 |
| unsmoothed (h0) | 0.36 | 0.07 | 0.41 | 0.01 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.19 | 0.09 | 0.05 | -0.03 | 0.02 | 0.66 | -0.05 | 0.44 | 0.15 | -0.36 | -0.37 | -0.13 | -0.26 | 0.52 | 0.68 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.36 | -0.33% | 0.91% | 7.2% |
| 2 | -0.12 | 0.23 | -0.29% | 0.59% | 4.7% |
| 5 | -0.09 | 0.21 | -0.21% | 0.46% | 3.7% |
| 10 | -0.02 | 0.25 | -0.04% | 0.38% | 3.0% |
| 20 | -0.00 | 0.24 | -0.01% | 0.34% | 2.7% |
| 40 | -0.00 | 0.23 | -0.01% | 0.31% | 2.5% |
| 60 | 0.02 | 0.24 | 0.04% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.76 | 0.73 | 0.74 | 0.70 | 0.72 | 0.71 | 0.70 | 0.68 | 0.66 | 0.68 | 0.66 | 0.67 | 0.65 | 0.64 | 0.63 | 0.63 | 0.62 | 0.63 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | 0.65 | -0.08 | 0.65 | -0.08 | 0.13 | -0.22 |
| 2013 | 0.57 | -0.11 | -1.05 | -0.11 | -1.05 | -0.51 | -0.90 |
| 2014 | 0.62 | 0.82 | -0.29 | 0.82 | -0.29 | 2.00 | 1.52 |
| 2015 | 1.66 | 1.57 | 1.08 | 1.57 | 1.08 | 1.61 | 1.37 |
| 2016 | 0.28 | -1.08 | -1.58 | -1.08 | -1.58 | -1.35 | -1.55 |
| 2017 | 1.80 | 3.10 | 2.45 | 3.10 | 2.45 | 1.82 | 1.58 |
| 2018 | 0.67 | 0.47 | -0.33 | 0.47 | -0.33 | -0.07 | -0.37 |
| 2019 | 0.12 | -1.02 | -1.59 | -1.02 | -1.59 | -1.04 | -1.31 |
| 2020 | 0.41 | -0.42 | -0.68 | -0.42 | -0.68 | 0.00 | -0.15 |
| 2021 | 1.16 | 1.59 | 1.06 | 1.59 | 1.06 | 1.00 | 0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.36

- Top 1% of name-days: -233% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.89% against 0.84%).
- Against the market: long side 0.98% a year (Sharpe 0.64), short side -0.16% (Sharpe -0.13; positive = its names lagged the market); long share 119%. Raw: long 8.86%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.17% | 0.18 | 0.30 |
| mid | 68% | 0.57% | 0.54 | 0.33 |
| high | 12% | 0.10% | 0.08 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WTW@2004-01-02 | WW | 0.038% | 4.5% | 2189 |
| GME@2004-01-02 | GME | -0.038% | -4.5% | 1858 |
| GPRO@2014-06-26 | GPRO | -0.037% | -4.5% | 1157 |
| PTCT@2013-06-20 | PTCT | 0.037% | 4.4% | 1631 |
| IDXX@2004-01-02 | IDXX | 0.037% | 4.4% | 2384 |
| NVAX@2004-01-02 | NVAX | -0.036% | -4.3% | 882 |
| ATW@2004-01-02 |  | -0.035% | -4.2% | 885 |
| PAYC@2014-04-15 | PAYC | 0.035% | 4.2% | 1585 |
| MKTX@2004-11-05 | MKTX | 0.034% | 4.1% | 2256 |
| MPWR@2004-11-19 | MPWR | 0.033% | 4.0% | 2214 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 230.9% | 0.1845% | 2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00131 | 130.0% | 0.1703% | 2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00150 | 112.2% | -0.1678% | -2.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00202 | 83.0% | -0.1674% | -2.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00179 | 92.5% | 0.1657% | 2.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00149 | -92.8% | 0.1385% | 1.7% | yes |
| 2012-02-02 | GMCR@2004-01-02 | GMCR | 0.00568 | 23.8% | 0.1355% | 1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 130.4% | 0.1317% | 1.6% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00176 | 69.6% | 0.1229% | 1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00124 | 98.0% | 0.1216% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.81 | 0.92 |

## Trials

Trials in this window, every evaluation counted: **47,826**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
