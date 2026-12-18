# r2_xs21_ea_insider_contra_response__ctr1_z

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); as __ctr1, z-scored.

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.80 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 42% / 38% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.67 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.63 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.79 |
| residual Sharpe after momentum and reversal | 0.86 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.73 |
| rank IC x 100 | 0.49 | 0.12 |
| IC t-stat | 2.67 | 0.84 |
| P&L t-stat, gross, unsmoothed | 2.63 | 2.65 |
| Sharpe, gross, best-net half-life | 0.74 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.36 |
| best-net half-life | 10 | 10 |
| style R² | 0.04 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.86** | 0.07 | -0.07 | 0.03 |
| unsmoothed (h0) | 0.82 | 0.86 | 0.07 | -0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.07 | -0.01 | -0.02 | -0.06 | 0.11 | 0.07 | 0.08 | -0.03 | -0.09 | -0.07 | -0.13 | -0.08 | 0.08 | 0.04 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.82 | 0.30% | 1.59% | 12.6% |
| 2 | 0.20 | 0.72 | 0.51% | 1.13% | 9.0% |
| 5 | 0.30 | 0.72 | 0.78% | 0.83% | 6.6% |
| 10 | 0.38 | 0.74 | 0.96% | 0.63% | 5.0% |
| 20 | 0.38 | 0.70 | 0.87% | 0.50% | 3.9% |
| 40 | 0.33 | 0.65 | 0.69% | 0.40% | 3.2% |
| 60 | 0.31 | 0.62 | 0.61% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.56 | 0.56 | 0.54 | 0.55 | 0.56 | 0.55 | 0.55 | 0.56 | 0.59 | 0.56 | 0.60 | 0.62 | 0.65 | 0.70 | 0.75 | 0.74 | 0.74 | 0.73 | 0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.88 | 2.21 | 1.34 | 2.21 | 1.34 | 0.53 | 0.11 |
| 2013 | 0.27 | 0.44 | -0.36 | 0.44 | -0.36 | 0.08 | -0.30 |
| 2014 | 1.27 | -0.30 | -1.10 | -0.30 | -1.10 | 0.19 | -0.18 |
| 2015 | 0.94 | 1.76 | 1.07 | 1.76 | 1.07 | 1.39 | 1.04 |
| 2016 | -0.50 | -0.49 | -1.10 | -0.49 | -1.10 | -0.80 | -1.13 |
| 2017 | 0.49 | 0.97 | 0.29 | 0.97 | 0.29 | 1.07 | 0.74 |
| 2018 | 0.32 | 0.12 | -0.78 | 0.12 | -0.78 | 0.97 | 0.56 |
| 2019 | 0.12 | 1.68 | 0.88 | 1.68 | 0.88 | 1.56 | 1.18 |
| 2020 | -0.37 | 1.49 | 0.93 | 1.49 | 0.93 | 1.62 | 1.31 |
| 2021 | 1.61 | 0.68 | 0.06 | 0.68 | 0.06 | 0.57 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: 78% of the gross P&L (42% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.98% against 2.12%).
- Against the market: long side 1.05% a year (Sharpe 0.40), short side 1.07% (Sharpe 0.39; positive = its names lagged the market); long share 50%. Raw: long 8.74%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 1.59% | 0.78 | 0.30 |
| mid | 1% | 0.03% | 0.01 | 0.27 |
| high | 24% | 0.50% | 0.31 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.192% | 9.1% | 469 |
| CRR@2004-01-02 | CRR | 0.140% | 6.6% | 1602 |
| HIBB@2004-01-02 | HIBB | 0.127% | 6.0% | 2329 |
| FOSL@2004-01-02 | FOSL | 0.125% | 5.9% | 1921 |
| PLCE@2004-01-02 | PLCE | 0.118% | 5.6% | 2329 |
| MAXR@2017-10-10 | MAXR | -0.117% | -5.5% | 686 |
| CCL@2004-01-02 | CCL | -0.110% | -5.2% | 2329 |
| OPK@2007-06-13 | OPK | 0.109% | 5.1% | 1240 |
| HOME@2016-08-04 | HOME | 0.108% | 5.1% | 618 |
| FCEL@2004-01-02 | FCEL | 0.103% | 4.9% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.01260 | 95.1% | 1.1974% | 5.7% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.01467 | -58.3% | 0.8551% | 4.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01185 | 67.6% | 0.8013% | 3.8% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.01749 | -44.1% | -0.7712% | -3.6% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.01675 | -42.0% | -0.7039% | -3.3% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.01704 | 39.3% | -0.6696% | -3.2% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.01906 | -34.4% | 0.6560% | 3.1% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.01795 | 35.7% | 0.6403% | 3.0% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | 0.02224 | 26.3% | 0.5846% | 2.8% |  |
| 2013-04-24 | VOCS@2005-12-07 | VOCS | 0.01546 | -37.1% | -0.5742% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.35 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **44,662**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
