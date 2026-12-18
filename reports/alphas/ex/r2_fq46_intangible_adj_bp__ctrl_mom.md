# r2_fq46_intangible_adj_bp__ctrl_mom

Control: 12-1 momentum, log return over sessions t-252 .. t-22.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.27 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -42% / 13% / 22% |
| rank IC (1 session ahead), mean | 0.0089 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 4.35 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0089 / 4.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.27 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 1.08% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.10 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.38 | 0.10 |
| residual Sharpe after momentum and reversal | 0.27 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.10 |
| rank IC x 100 | 0.89 | 0.91 |
| IC t-stat | 4.35 | 3.47 |
| P&L t-stat, gross, unsmoothed | 1.27 | 0.33 |
| Sharpe, gross, best-net half-life | 0.38 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.01 |
| best-net half-life | 10 | 60 |
| style R² | 0.93 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.39 | **0.27** | 0.99 | -0.01 | 0.99 |
| unsmoothed (h0) | 0.38 | 0.15 | 1.00 | 0.00 | 1.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.17 | 0.17 | 0.00 | -0.04 | -0.00 | 0.94 | -0.00 | 0.35 | 0.18 | -0.34 | -0.36 | -0.27 | -0.28 | 0.28 | 0.93 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.38 | 0.28% | 1.17% | 9.3% |
| 2 | 0.20 | 0.38 | 0.90% | 0.59% | 4.7% |
| 5 | 0.23 | 0.39 | 1.06% | 0.45% | 3.6% |
| 10 | 0.24 | 0.38 | 1.08% | 0.39% | 3.1% |
| 20 | 0.23 | 0.36 | 1.03% | 0.34% | 2.7% |
| 40 | 0.22 | 0.35 | 0.97% | 0.32% | 2.5% |
| 60 | 0.23 | 0.36 | 1.02% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.89 | 0.88 | 0.88 | 0.87 | 0.88 | 0.88 | 0.88 | 0.89 | 0.87 | 0.86 | 0.87 | 0.86 | 0.84 | 0.83 | 0.83 | 0.83 | 0.83 | 0.83 | 0.82 | 0.81 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.81 | 0.52 | 0.30 | 0.53 | 0.07 | 0.51 | 0.31 |
| 2013 | 0.76 | 0.91 | 0.66 | 0.86 | 0.34 | 0.94 | 0.71 |
| 2014 | 0.55 | 0.38 | 0.12 | 0.64 | 0.10 | 0.28 | 0.04 |
| 2015 | 2.29 | 1.49 | 1.35 | 1.49 | 1.22 | 1.45 | 1.32 |
| 2016 | -0.07 | -1.14 | -1.32 | -1.13 | -1.51 | -1.19 | -1.36 |
| 2017 | 1.03 | 0.68 | 0.48 | 0.78 | 0.36 | 0.72 | 0.53 |
| 2018 | 1.17 | 0.67 | 0.49 | 0.84 | 0.49 | 0.58 | 0.41 |
| 2019 | 0.25 | -0.39 | -0.54 | -0.43 | -0.73 | -0.39 | -0.52 |
| 2020 | 1.04 | 0.22 | 0.12 | 0.06 | -0.12 | 0.25 | 0.16 |
| 2021 | 1.10 | 1.04 | 0.88 | 0.91 | 0.56 | 1.08 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.39

- Top 1% of name-days: -42% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.68% against 1.76%).
- Against the market: long side 1.23% a year (Sharpe 0.45), short side 0.54% (Sharpe 0.25; positive = its names lagged the market); long share 69%. Raw: long 9.09%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.03% | -0.02 | 0.35 |
| mid | 65% | 1.15% | 0.59 | 0.35 |
| high | 36% | 0.64% | 0.34 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | 0.051% | 2.9% | 1579 |
| AXSM@2015-11-19 | AXSM | 0.048% | 2.7% | 695 |
| ARIA@2004-01-02 |  | 0.040% | 2.3% | 1257 |
| FLGT@2016-09-29 | FLGT | 0.039% | 2.2% | 442 |
| GPAC@2015-10-29 | PRPL | 0.038% | 2.1% | 442 |
| ENPH@2012-03-30 | ENPH | 0.037% | 2.1% | 989 |
| PENN@2004-01-02 | PENN | 0.037% | 2.1% | 2517 |
| AAVL@2014-07-31 | ADVM | 0.035% | 2.0% | 650 |
| SHOP@2015-05-21 | SHOP | 0.035% | 2.0% | 1407 |
| TROX@2012-06-18 | TROX | 0.034% | 1.9% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00185 | 140.1% | 0.2589% | 1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00127 | 199.7% | 0.2539% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00088 | 230.9% | -0.2035% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00063 | 295.4% | -0.1874% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00136 | 130.0% | -0.1770% | -1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00062 | 281.1% | 0.1741% | 1.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00158 | 103.9% | 0.1637% | 0.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00238 | 68.6% | 0.1631% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00111 | 145.0% | 0.1615% | 0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00152 | 98.0% | 0.1494% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: -43% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.65% against 1.70%).
- Against the market: long side 1.22% a year (Sharpe 0.45), short side 0.50% (Sharpe 0.23; positive = its names lagged the market); long share 71%. Raw: long 9.07%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.12% | -0.08 | 0.35 |
| mid | 71% | 1.21% | 0.63 | 0.35 |
| high | 36% | 0.61% | 0.33 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.044% | 2.6% | 695 |
| TGTX@2013-05-30 | TGTX | 0.044% | 2.6% | 1579 |
| ARIA@2004-01-02 |  | 0.041% | 2.4% | 1257 |
| FLGT@2016-09-29 | FLGT | 0.038% | 2.2% | 442 |
| GPAC@2015-10-29 | PRPL | 0.038% | 2.2% | 442 |
| ENPH@2012-03-30 | ENPH | 0.036% | 2.1% | 989 |
| TROX@2012-06-18 | TROX | 0.034% | 2.0% | 1658 |
| CCw@2015-06-19 | CC | 0.034% | 2.0% | 1385 |
| AAVL@2014-07-31 | ADVM | 0.034% | 2.0% | 650 |
| PENN@2004-01-02 | PENN | 0.034% | 2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00126 | 199.7% | 0.2526% | 1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00177 | 140.1% | 0.2474% | 1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00074 | 295.4% | -0.2186% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2163% | -1.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00288 | 68.6% | 0.1976% | 1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00069 | 281.1% | 0.1935% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00145 | 130.0% | -0.1890% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00095 | 171.6% | -0.1630% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00109 | 145.0% | 0.1583% | 0.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00150 | 103.9% | 0.1558% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.91 | 1.20 |

## Trials

Trials in this window, every evaluation counted: **47,420**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
