# r2_pr3_ivol_term_structure__s10_l126

Minus ln(iv_10 / iv_126 before it).

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.08 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -435% / 12% / 97% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.77 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.96 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -0.98% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / -0.50% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.02 |
| residual Sharpe after momentum and reversal | 0.08 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.05 |
| rank IC x 100 | 0.11 | 0.07 |
| IC t-stat | 1.77 | 0.99 |
| P&L t-stat, gross, unsmoothed | 0.32 | 0.07 |
| Sharpe, gross, best-net half-life | -0.06 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.57 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **0.08** | 0.04 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.10 | 0.08 | 0.04 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.16 | 0.30 | -0.07 | 0.02 | 0.31 | 0.27 | -0.03 | 0.16 | -0.20 | -0.19 | -0.26 | -0.25 | -0.29 | 0.18 | 0.35 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.96 | 0.10 | -3.84% | 3.72% | 29.5% |
| 2 | -1.86 | -0.02 | -2.50% | 2.23% | 17.7% |
| 5 | -1.35 | -0.03 | -1.97% | 1.67% | 13.3% |
| 10 | -0.94 | 0.01 | -1.50% | 1.26% | 10.0% |
| 20 | -0.68 | 0.00 | -1.18% | 0.93% | 7.4% |
| 40 | -0.54 | -0.02 | -0.99% | 0.71% | 5.6% |
| 60 | -0.52 | -0.06 | -0.98% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.07 | 0.02 | 0.04 | 0.05 | 0.01 | 0.00 | -0.02 | -0.00 | -0.00 | -0.04 | -0.06 | -0.04 | -0.05 | -0.02 | 0.01 | 0.01 | 0.01 | 0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.04 | -3.07 | 1.04 | -3.07 | 0.05 | -0.66 |
| 2013 | 0.13 | 0.06 | -4.19 | 0.06 | -4.19 | -0.10 | -0.84 |
| 2014 | 0.35 | 0.85 | -2.90 | 0.85 | -2.90 | 1.03 | 0.31 |
| 2015 | 0.08 | 0.39 | -2.94 | 0.39 | -2.94 | 1.07 | 0.60 |
| 2016 | -0.02 | -1.23 | -4.64 | -1.23 | -4.64 | -1.13 | -1.58 |
| 2017 | 0.38 | 0.85 | -2.92 | 0.85 | -2.92 | -0.78 | -1.44 |
| 2018 | -0.04 | -0.34 | -3.94 | -0.34 | -3.94 | 1.39 | 0.76 |
| 2019 | -0.13 | -1.22 | -4.72 | -1.22 | -4.72 | -1.67 | -2.30 |
| 2020 | 0.35 | 0.73 | -1.10 | 0.73 | -1.10 | 0.83 | 0.53 |
| 2021 | -0.09 | -0.30 | -2.80 | -0.30 | -2.80 | -1.12 | -1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: -435% of the gross P&L (12% of the absolute contributions); top 10 names: 97%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.16% against 0.13%).
- Against the market: long side 0.37% a year (Sharpe 0.47), short side -0.23% (Sharpe -0.28; positive = its names lagged the market); long share 262%. Raw: long 8.23%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -195% | -0.25% | -0.28 | 0.33 |
| mid | 161% | 0.20% | 0.26 | 0.33 |
| high | 133% | 0.17% | 0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.041% | 32.1% | 985 |
| OSTK@2004-01-02 | OSTK | -0.033% | -26.2% | 2181 |
| OMI@2004-01-02 | OMI | 0.030% | 23.9% | 2367 |
| CCXI@2012-02-08 | CCXI | 0.028% | 22.3% | 383 |
| SLCA@2012-02-01 | SLCA | 0.028% | 22.3% | 1640 |
| CLVS@2011-11-16 | CLVS | 0.027% | 21.4% | 1813 |
| VHC@2007-12-26 | VHC | 0.027% | 21.0% | 857 |
| ELF@2016-09-22 | ELF | -0.026% | -20.5% | 970 |
| PVAC@2016-12-28 | PVAC | 0.026% | 20.4% | 340 |
| MWK@2019-06-12 | ATER | -0.025% | -20.1% | 69 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00122 | 172.2% | -0.2097% | -16.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00135 | 121.7% | -0.1646% | -13.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1535% | 12.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00095 | 146.0% | 0.1394% | 11.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00080 | 170.8% | -0.1369% | -10.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00045 | 295.4% | -0.1327% | -10.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00108 | 119.6% | -0.1295% | -10.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00064 | 193.5% | -0.1247% | -9.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00097 | 120.1% | 0.1162% | 9.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00134 | -86.4% | 0.1154% | 9.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.06 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **6,624**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
