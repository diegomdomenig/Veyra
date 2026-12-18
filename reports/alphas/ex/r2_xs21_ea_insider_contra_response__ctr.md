# r2_xs21_ea_insider_contra_response__ctr

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); contra buys (R < 0) x = ln((1 + bps) / 2) (1 + |EAR2| / sigma63 / 3) (IN1's signed size); DEC(x, 40).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.80 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.71 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 36% / 45% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.81 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0017 / -0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 6.4% |
| cost-model cost a year | 2.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.97% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.67 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.67 |
| residual Sharpe after momentum and reversal | 0.80 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.61 |
| rank IC x 100 | 0.48 | 0.13 |
| IC t-stat | 2.81 | 0.90 |
| P&L t-stat, gross, unsmoothed | 2.32 | 2.19 |
| Sharpe, gross, best-net half-life | 0.74 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.25 |
| best-net half-life | 5 | 5 |
| style R² | 0.06 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.74 | **0.80** | 0.06 | -0.08 | 0.03 |
| unsmoothed (h0) | 0.71 | 0.77 | 0.06 | -0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.03 | 0.06 | 0.03 | -0.03 | -0.08 | 0.11 | 0.11 | 0.08 | 0.00 | -0.10 | -0.08 | -0.14 | -0.08 | 0.11 | 0.06 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.71 | -0.24% | 1.68% | 13.4% |
| 2 | 0.11 | 0.69 | 0.26% | 1.13% | 9.0% |
| 5 | 0.29 | 0.74 | 0.68% | 0.80% | 6.4% |
| 10 | 0.27 | 0.65 | 0.61% | 0.60% | 4.8% |
| 20 | 0.21 | 0.56 | 0.44% | 0.48% | 3.8% |
| 40 | 0.17 | 0.52 | 0.33% | 0.39% | 3.1% |
| 60 | 0.17 | 0.51 | 0.31% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.48 | 0.45 | 0.40 | 0.39 | 0.38 | 0.43 | 0.44 | 0.49 | 0.45 | 0.44 | 0.53 | 0.57 | 0.58 | 0.63 | 0.67 | 0.69 | 0.62 | 0.64 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 0.84 | 0.30 | 1.81 | 0.88 | 0.84 | 0.30 |
| 2013 | 0.14 | -0.46 | -1.02 | -0.31 | -1.25 | -0.46 | -1.02 |
| 2014 | 1.27 | 0.32 | -0.14 | -0.68 | -1.66 | 0.32 | -0.14 |
| 2015 | 0.75 | 2.10 | 1.66 | 1.94 | 1.12 | 2.10 | 1.66 |
| 2016 | -0.45 | -1.09 | -1.53 | -0.23 | -1.02 | -1.09 | -1.53 |
| 2017 | 0.71 | 1.04 | 0.59 | 0.51 | -0.32 | 1.04 | 0.59 |
| 2018 | 0.03 | 1.11 | 0.61 | 0.10 | -0.85 | 1.11 | 0.61 |
| 2019 | 0.24 | 0.97 | 0.51 | 1.10 | 0.21 | 0.97 | 0.51 |
| 2020 | -0.12 | 1.55 | 1.21 | 1.43 | 0.81 | 1.55 | 1.21 |
| 2021 | 1.69 | 0.55 | 0.13 | 1.10 | 0.42 | 0.55 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.74

- Top 1% of name-days: 51% of the gross P&L (36% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.61% against 1.73%).
- Against the market: long side 0.77% a year (Sharpe 0.35), short side 0.97% (Sharpe 0.38; positive = its names lagged the market); long share 44%. Raw: long 8.16%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 1.36% | 0.74 | 0.33 |
| mid | -1% | -0.02% | -0.01 | 0.30 |
| high | 22% | 0.39% | 0.28 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.147% | 8.5% | 513 |
| FCEL@2004-01-02 | FCEL | 0.112% | 6.4% | 261 |
| CRR@2004-01-02 | CRR | 0.106% | 6.1% | 1710 |
| MAXR@2017-10-10 | MAXR | -0.093% | -5.4% | 744 |
| AMHC@2004-01-02 | TVTY | 0.092% | 5.3% | 2494 |
| HIBB@2004-01-02 | HIBB | 0.088% | 5.1% | 2494 |
| CLB@2004-01-02 | CLB | 0.085% | 4.9% | 2494 |
| AVII@2004-01-02 | SRPT | 0.083% | 4.8% | 2309 |
| MWK@2019-06-12 | ATER | 0.083% | 4.8% | 164 |
| CONN@2004-01-02 | CONN | 0.082% | 4.7% | 1963 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.01004 | 95.1% | 0.9542% | 5.5% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.01124 | 62.1% | -0.6979% | -4.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00779 | 87.7% | 0.6829% | 3.9% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.01676 | -34.4% | 0.5768% | 3.3% |  |
| 2014-01-16 | AVII@2004-01-02 | SRPT | 0.01208 | 40.1% | 0.4847% | 2.8% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.00823 | -58.3% | 0.4796% | 2.8% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.01153 | 39.7% | -0.4581% | -2.6% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.01159 | -39.2% | 0.4541% | 2.6% |  |
| 2012-04-27 | DECK@2004-01-02 | DECK | -0.01759 | -25.4% | 0.4466% | 2.6% |  |
| 2021-10-28 | CREE@2004-01-02 | WOLF | -0.01342 | 33.2% | -0.4456% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: 17% of the gross P&L (39% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.57% against 1.67%).
- Against the market: long side 1.03% a year (Sharpe 0.45), short side 0.65% (Sharpe 0.25; positive = its names lagged the market); long share 61%. Raw: long 8.72%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.27% | 0.70 | 0.31 |
| mid | -2% | -0.03% | -0.01 | 0.28 |
| high | 26% | 0.43% | 0.30 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.155% | 9.3% | 469 |
| FOSL@2004-01-02 | FOSL | 0.134% | 8.0% | 1921 |
| CRR@2004-01-02 | CRR | 0.129% | 7.7% | 1602 |
| FCEL@2004-01-02 | FCEL | 0.099% | 5.9% | 232 |
| MAXR@2017-10-10 | MAXR | -0.096% | -5.8% | 686 |
| CCL@2004-01-02 | CCL | -0.091% | -5.4% | 2329 |
| MTSC@2004-01-02 |  | 0.088% | 5.3% | 2184 |
| OPK@2007-06-13 | OPK | 0.085% | 5.1% | 1240 |
| HIBB@2004-01-02 | HIBB | 0.084% | 5.0% | 2329 |
| PLCE@2004-01-02 | PLCE | 0.081% | 4.9% | 2329 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.01008 | 95.1% | 0.9581% | 5.7% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00980 | 62.1% | -0.6086% | -3.6% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.01686 | -34.4% | 0.5804% | 3.5% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.01411 | 39.3% | -0.5545% | -3.3% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.01371 | 39.7% | -0.5447% | -3.3% |  |
| 2018-02-09 | WAIR@2011-07-28 | WAIR | -0.01912 | 27.5% | -0.5255% | -3.1% |  |
| 2012-04-27 | DECK@2004-01-02 | DECK | -0.02067 | -25.4% | 0.5248% | 3.1% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.00893 | -58.3% | 0.5205% | 3.1% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.01135 | -42.0% | -0.4772% | -2.9% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | -0.01616 | 28.4% | -0.4588% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.34 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **43,626**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
