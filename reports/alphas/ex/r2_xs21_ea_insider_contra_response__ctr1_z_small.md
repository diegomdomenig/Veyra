# r2_xs21_ea_insider_contra_response__ctr1_z_small

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); as __ctr1_z, traded in the less liquid half of the universe only (63-session dollar volume through t-1).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.04** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.11 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.08 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 115% / 38% / 46% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.67 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.27 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.77 |
| Sharpe, net, traded one session later | 0.77 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 2.68% |
| daily turnover | 5.5% |
| cost-model cost a year | 3.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.39% / 1.23% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.91 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.93 | 0.89 |
| residual Sharpe after momentum and reversal | 1.11 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.89 |
| rank IC x 100 | 0.45 | 0.12 |
| IC t-stat | 3.67 | 0.91 |
| P&L t-stat, gross, unsmoothed | 3.27 | 3.24 |
| Sharpe, gross, best-net half-life | 1.04 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.77 | 0.69 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.04 | **1.11** | -0.06 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.93 | 0.97 | -0.04 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.08 | -0.02 | -0.02 | -0.03 | -0.01 | -0.07 | 0.01 | -0.03 | -0.07 | 0.03 | 0.04 | 0.01 | 0.03 | -0.02 | 0.02 | 0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 0.93 | 1.20% | 1.84% | 14.6% |
| 2 | 0.49 | 0.91 | 1.72% | 1.25% | 10.0% |
| 5 | 0.69 | 1.02 | 2.44% | 0.91% | 7.3% |
| 10 | 0.77 | 1.04 | 2.68% | 0.69% | 5.5% |
| 20 | 0.59 | 0.84 | 1.94% | 0.55% | 4.3% |
| 40 | 0.36 | 0.59 | 1.06% | 0.45% | 3.5% |
| 60 | 0.24 | 0.48 | 0.67% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.45 | 0.49 | 0.55 | 0.54 | 0.49 | 0.49 | 0.52 | 0.54 | 0.58 | 0.60 | 0.61 | 0.61 | 0.61 | 0.62 | 0.67 | 0.64 | 0.65 | 0.59 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 0.63 | 0.34 | 0.96 | 0.26 | 0.63 | 0.34 |
| 2013 | 0.47 | 0.70 | 0.43 | 0.29 | -0.37 | 0.70 | 0.43 |
| 2014 | 0.64 | 0.27 | -0.02 | 0.42 | -0.21 | 0.27 | -0.02 |
| 2015 | 1.10 | 0.77 | 0.49 | 0.57 | 0.01 | 0.77 | 0.49 |
| 2016 | -0.17 | 0.47 | 0.18 | 0.47 | -0.13 | 0.47 | 0.18 |
| 2017 | 0.52 | 1.01 | 0.77 | 0.86 | 0.30 | 1.01 | 0.77 |
| 2018 | 0.34 | 1.34 | 1.05 | 1.77 | 1.06 | 1.34 | 1.05 |
| 2019 | 0.04 | 1.83 | 1.54 | 2.15 | 1.54 | 1.83 | 1.54 |
| 2020 | 0.07 | 1.68 | 1.44 | 0.51 | 0.04 | 1.68 | 1.44 |
| 2021 | 1.20 | 1.43 | 1.17 | 1.57 | 1.02 | 1.43 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.04

- Top 1% of name-days: 115% of the gross P&L (38% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 3.57% against 3.62%).
- Against the market: long side 2.39% a year (Sharpe 0.59), short side 1.23% (Sharpe 0.38; positive = its names lagged the market); long share 66%. Raw: long 10.27%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 3.04% | 0.93 | 0.68 |
| mid | 16% | 0.58% | 0.28 | 0.32 |
| high | -0% | -0.00% | -0.03 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MWK@2019-06-12 | ATER | 0.338% | 9.3% | 168 |
| MTDR@2012-02-02 | MTDR | -0.305% | -8.4% | 1936 |
| ARVN@2018-09-27 | ARVN | 0.278% | 7.7% | 524 |
| VSTO@2015-02-10 | VSTO | 0.232% | 6.4% | 1490 |
| HIBB@2004-01-02 | HIBB | 0.221% | 6.1% | 2517 |
| CWH@2016-10-07 | CWH | 0.217% | 6.0% | 1069 |
| BZH@2004-01-02 | BZH | 0.206% | 5.7% | 2209 |
| CUTR@2004-03-31 | CUTR | 0.171% | 4.7% | 1006 |
| AMHC@2004-01-02 | TVTY | 0.163% | 4.5% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.148% | 4.1% | 2222 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.01902 | 95.1% | 1.8080% | 5.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.01630 | 87.7% | 1.4299% | 4.0% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.03168 | -42.0% | -1.3312% | -3.7% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.02012 | -58.3% | 1.1725% | 3.2% |  |
| 2021-08-09 | MWK@2019-06-12 | ATER | -0.03061 | -33.3% | 1.0189% | 2.8% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.02062 | 45.9% | 0.9465% | 2.6% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.01063 | 81.4% | 0.8650% | 2.4% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.02487 | -34.4% | 0.8562% | 2.4% |  |
| 2018-05-08 | GOGO@2013-06-21 | GOGO | 0.02353 | -35.7% | -0.8392% | -2.3% |  |
| 2013-04-24 | VOCS@2005-12-07 | VOCS | 0.02161 | -37.1% | -0.8023% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.93

- Top 1% of name-days: 108% of the gross P&L (39% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 3.22% against 3.27%).
- Against the market: long side 3.05% a year (Sharpe 0.72), short side 0.24% (Sharpe 0.07; positive = its names lagged the market); long share 93%. Raw: long 10.74%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 2.69% | 0.84 | 0.63 |
| mid | 18% | 0.58% | 0.27 | 0.29 |
| high | 0% | 0.00% | 0.28 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | -0.279% | -8.5% | 573 |
| ARVN@2018-09-27 | ARVN | 0.272% | 8.3% | 388 |
| ASPS@2009-08-10 | ASPS | 0.252% | 7.7% | 1758 |
| CRR@2004-01-02 | CRR | 0.222% | 6.8% | 807 |
| GMS@2016-05-26 | GMS | 0.211% | 6.5% | 997 |
| HIBB@2004-01-02 | HIBB | 0.197% | 6.0% | 2247 |
| FOSL@2004-01-02 | FOSL | 0.191% | 5.8% | 449 |
| MW@2004-01-02 | TLRD | 0.182% | 5.6% | 727 |
| KFY@2004-01-02 | KFY | -0.181% | -5.5% | 2292 |
| CUTR@2004-03-31 | CUTR | 0.173% | 5.3% | 923 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.02122 | 95.1% | 2.0167% | 6.2% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.02375 | -58.3% | 1.3844% | 4.2% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.03856 | -34.4% | 1.3273% | 4.1% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.02914 | -42.0% | -1.2245% | -3.7% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.01491 | -61.3% | 0.9131% | 2.8% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | -0.03005 | 28.4% | -0.8532% | -2.6% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.01811 | 45.9% | 0.8314% | 2.5% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.01378 | 58.6% | 0.8079% | 2.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.01409 | 55.7% | 0.7845% | 2.4% |  |
| 2013-04-24 | VOCS@2005-12-07 | VOCS | 0.02107 | -37.1% | -0.7826% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.41 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **45,292**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
