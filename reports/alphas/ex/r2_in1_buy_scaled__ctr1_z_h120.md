# r2_in1_buy_scaled__ctr1_z_h120

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; signed size ln((1 + bps) / (1 + centre)), centre 1 bp, decayed over 120 sessions, z-scored.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 194% / 24% / 57% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 3.20 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | -0.0042 / -2.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.54 |
| residual Sharpe after momentum and reversal | 0.83 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.43 |
| rank IC x 100 | 0.43 | -0.13 |
| IC t-stat | 3.20 | -1.37 |
| P&L t-stat, gross, unsmoothed | 2.28 | 1.67 |
| Sharpe, gross, best-net half-life | 0.68 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.24 |
| best-net half-life | 60 | 40 |
| style R² | 0.14 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.83** | 0.06 | -0.09 | 0.05 |
| unsmoothed (h0) | 0.72 | 0.83 | 0.06 | -0.09 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.01 | 0.21 | -0.07 | -0.00 | 0.10 | 0.22 | 0.01 | 0.14 | -0.01 | -0.18 | -0.18 | -0.28 | -0.19 | 0.14 | 0.14 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.72 | 0.47% | 0.60% | 4.7% |
| 2 | 0.26 | 0.66 | 0.48% | 0.47% | 3.8% |
| 5 | 0.28 | 0.65 | 0.51% | 0.43% | 3.4% |
| 10 | 0.31 | 0.67 | 0.57% | 0.39% | 3.1% |
| 20 | 0.34 | 0.68 | 0.62% | 0.36% | 2.8% |
| 40 | 0.37 | 0.69 | 0.66% | 0.32% | 2.6% |
| 60 | 0.37 | 0.68 | 0.66% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.43 | 0.43 | 0.42 | 0.42 | 0.41 | 0.41 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.39 | 0.41 | 0.41 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.30 | -0.23 | 0.30 | -0.23 | 0.74 | 0.39 |
| 2013 | 0.28 | -0.31 | -0.89 | -0.31 | -0.89 | 0.02 | -0.36 |
| 2014 | 0.90 | -0.63 | -1.23 | -0.63 | -1.23 | 0.05 | -0.35 |
| 2015 | 0.80 | 0.85 | 0.39 | 0.85 | 0.39 | 0.54 | 0.23 |
| 2016 | -0.12 | 1.34 | 0.90 | 1.34 | 0.90 | 1.50 | 1.18 |
| 2017 | 0.27 | 1.04 | 0.54 | 1.04 | 0.54 | 0.42 | 0.10 |
| 2018 | -0.07 | 0.68 | 0.16 | 0.68 | 0.16 | 0.80 | 0.49 |
| 2019 | 0.37 | 1.75 | 1.35 | 1.75 | 1.35 | 2.12 | 1.85 |
| 2020 | 0.35 | 1.85 | 1.49 | 1.85 | 1.49 | 0.82 | 0.56 |
| 2021 | 1.28 | -0.89 | -1.38 | -0.89 | -1.38 | -0.69 | -1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 194% of the gross P&L (24% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.19% against 1.32%).
- Against the market: long side 1.02% a year (Sharpe 0.53), short side 0.31% (Sharpe 0.16; positive = its names lagged the market); long share 77%. Raw: long 8.89%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.96% | 0.64 | 0.33 |
| mid | -3% | -0.04% | -0.03 | 0.29 |
| high | 30% | 0.40% | 0.37 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.129% | 9.7% | 2328 |
| BLNK@2018-02-14 | BLNK | 0.102% | 7.7% | 336 |
| MNK@2013-07-01 | MNK | 0.097% | 7.3% | 1302 |
| CWH@2016-10-07 | CWH | 0.096% | 7.3% | 1070 |
| ITCI@2014-01-31 | ITCI | 0.089% | 6.8% | 1595 |
| UPWK@2018-10-03 | UPWK | 0.082% | 6.2% | 568 |
| ESPR@2013-06-26 | ESPR | 0.076% | 5.7% | 1762 |
| HIBB@2004-01-02 | HIBB | 0.074% | 5.6% | 2517 |
| MDCO@2004-01-02 |  | 0.073% | 5.6% | 2034 |
| FAST@2004-01-02 | FAST | -0.068% | -5.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00398 | 199.7% | 0.7954% | 6.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00405 | 193.5% | 0.7840% | 6.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00439 | 112.2% | 0.4924% | 3.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00463 | 87.7% | 0.4065% | 3.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00351 | -81.2% | -0.2851% | -2.2% | yes |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00555 | 51.3% | 0.2845% | 2.2% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00517 | -54.9% | 0.2837% | 2.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00283 | 98.0% | 0.2769% | 2.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00306 | 87.3% | 0.2671% | 2.0% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00535 | 47.8% | -0.2557% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.34 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **14,716**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
