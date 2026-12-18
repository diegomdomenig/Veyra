# r2_xs21_ea_insider_contra_response__ctr_z

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); contra buys (R < 0) x = ln((1 + bps) / 2) (1 + |EAR2| / sigma63 / 3) (IN1's signed size); DEC(x, 40), z-scored.

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 43% / 25% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.46 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.60 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.59% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.81 |
| residual Sharpe after momentum and reversal | 0.85 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.76 |
| rank IC x 100 | 0.45 | 0.14 |
| IC t-stat | 2.46 | 0.93 |
| P&L t-stat, gross, unsmoothed | 2.60 | 2.69 |
| Sharpe, gross, best-net half-life | 0.58 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.28 |
| best-net half-life | 10 | 10 |
| style R² | 0.04 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.85** | 0.06 | -0.07 | 0.02 |
| unsmoothed (h0) | 0.81 | 0.85 | 0.06 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | 0.08 | -0.03 | -0.01 | -0.07 | 0.09 | 0.04 | 0.07 | -0.05 | -0.07 | -0.05 | -0.12 | -0.07 | 0.07 | 0.04 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.81 | 0.30% | 1.62% | 12.8% |
| 2 | 0.20 | 0.71 | 0.53% | 1.14% | 9.0% |
| 5 | 0.22 | 0.62 | 0.61% | 0.84% | 6.7% |
| 10 | 0.24 | 0.58 | 0.64% | 0.64% | 5.1% |
| 20 | 0.22 | 0.53 | 0.54% | 0.50% | 4.0% |
| 40 | 0.19 | 0.49 | 0.42% | 0.40% | 3.2% |
| 60 | 0.18 | 0.48 | 0.38% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.51 | 0.49 | 0.48 | 0.48 | 0.51 | 0.50 | 0.50 | 0.51 | 0.57 | 0.53 | 0.57 | 0.58 | 0.62 | 0.66 | 0.72 | 0.70 | 0.72 | 0.69 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.93 | 2.37 | 1.53 | 2.37 | 1.53 | 0.50 | 0.11 |
| 2013 | 0.13 | 0.50 | -0.35 | 0.50 | -0.35 | 0.12 | -0.27 |
| 2014 | 1.15 | -0.25 | -1.04 | -0.25 | -1.04 | 0.37 | 0.02 |
| 2015 | 0.97 | 1.76 | 1.10 | 1.76 | 1.10 | 1.47 | 1.13 |
| 2016 | -0.63 | -0.62 | -1.26 | -0.62 | -1.26 | -1.17 | -1.50 |
| 2017 | 0.51 | 0.82 | 0.19 | 0.82 | 0.19 | 0.76 | 0.45 |
| 2018 | 0.20 | 0.09 | -0.75 | 0.09 | -0.75 | 0.51 | 0.14 |
| 2019 | 0.10 | 1.43 | 0.69 | 1.43 | 0.69 | 1.37 | 1.01 |
| 2020 | -0.32 | 1.70 | 1.13 | 1.70 | 1.13 | 1.47 | 1.16 |
| 2021 | 1.58 | 0.46 | -0.14 | 0.46 | -0.14 | 0.22 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: 88% of the gross P&L (43% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.06% against 2.15%).
- Against the market: long side 1.05% a year (Sharpe 0.39), short side 1.11% (Sharpe 0.41; positive = its names lagged the market); long share 49%. Raw: long 8.74%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.55% | 0.72 | 0.31 |
| mid | 4% | 0.09% | 0.04 | 0.27 |
| high | 24% | 0.51% | 0.32 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRR@2004-01-02 | CRR | 0.150% | 7.0% | 1602 |
| PLCE@2004-01-02 | PLCE | 0.141% | 6.6% | 2329 |
| MAXR@2017-10-10 | MAXR | -0.137% | -6.4% | 686 |
| FOSL@2004-01-02 | FOSL | 0.130% | 6.0% | 1921 |
| ARVN@2018-09-27 | ARVN | 0.126% | 5.9% | 469 |
| HOME@2016-08-04 | HOME | 0.119% | 5.5% | 618 |
| HIBB@2004-01-02 | HIBB | 0.119% | 5.5% | 2329 |
| NMBL@2013-12-13 |  | -0.108% | -5.0% | 580 |
| RH@2012-11-02 | RH | -0.106% | -4.9% | 1913 |
| ASPS@2009-08-10 | ASPS | 0.105% | 4.9% | 2076 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.02045 | -42.0% | -0.8594% | -4.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00830 | 95.1% | 0.7886% | 3.7% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.01630 | -44.1% | -0.7185% | -3.3% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01041 | 67.6% | 0.7039% | 3.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.01078 | -64.1% | 0.6915% | 3.2% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.01186 | -58.3% | 0.6913% | 3.2% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.01642 | -39.2% | 0.6434% | 3.0% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.01703 | 35.7% | 0.6074% | 2.8% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01177 | -51.4% | -0.6049% | -2.8% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.01019 | 58.6% | 0.5973% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.34 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **43,654**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
