# r2_fq88_qmj_legs__safe_fall

SAFE leg held only on sessions after a falling market (equal-weighted universe return over the previous 63 sessions below 0); no position otherwise.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.02** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.22 / 1.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 11% / 17% |
| rank IC (1 session ahead), mean | 0.0078 |
| IC information ratio, annualised | 2.86 |
| IC t-stat (Newey-West, 10 lags) | 3.86 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0078 / 3.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.30% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.02 | 0.34 |
| residual Sharpe after momentum and reversal | 1.22 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.38 |
| rank IC x 100 | 0.78 | 0.76 |
| IC t-stat | 3.86 | 2.43 |
| P&L t-stat, gross, unsmoothed | 2.33 | 0.90 |
| Sharpe, gross, best-net half-life | 0.84 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.06 |
| best-net half-life | 2 | 2 |
| style R² | 0.32 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.02 | **1.22** | 0.01 | -0.07 | 0.06 |
| unsmoothed (h0) | 1.02 | 1.22 | 0.01 | -0.07 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.27 | -0.21 | -0.01 | 0.01 | 0.07 | -0.26 | 0.06 | 0.24 | 0.06 | 0.07 | -0.02 | -0.16 | 0.04 | -0.41 | -0.04 | 0.32 | 1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 1.02 | 0.40% | 0.63% | 5.0% |
| 2 | 0.44 | 0.84 | 0.50% | 0.38% | 3.0% |
| 5 | 0.22 | 0.57 | 0.27% | 0.33% | 2.6% |
| 10 | 0.37 | 0.68 | 0.46% | 0.28% | 2.2% |
| 20 | 0.23 | 0.55 | 0.30% | 0.29% | 2.3% |
| 40 | 0.23 | 0.53 | 0.34% | 0.27% | 2.1% |
| 60 | 0.07 | 0.38 | 0.11% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.78 | 0.59 | 0.69 | 0.62 | 0.66 | 0.49 | 0.43 | 0.22 | 0.25 | 0.23 | 0.20 | 0.15 | 0.25 | 0.16 | 0.26 | 0.30 | 0.32 | 0.27 | 0.27 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.77 | 0.62 | 0.15 | 0.62 | 0.15 | 0.31 | -0.16 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 1.01 | 1.41 | 0.01 | 1.41 | 0.01 | 0.88 | 0.03 |
| 2015 | 1.15 | 2.45 | 1.90 | 2.45 | 1.90 | 2.24 | 1.86 |
| 2016 | 0.80 | 1.57 | 0.84 | 1.57 | 0.84 | 1.14 | 0.70 |
| 2017 | -0.48 | -0.88 | -2.53 | -0.88 | -2.53 | -0.38 | -1.10 |
| 2018 | 0.94 | 1.56 | 0.98 | 1.56 | 0.98 | 1.72 | 1.35 |
| 2019 | 0.13 | -0.12 | -1.47 | -0.12 | -1.47 | -1.07 | -1.67 |
| 2020 | 1.19 | 1.46 | 1.30 | 1.46 | 1.30 | 1.30 | 1.15 |
| 2021 | 0.32 | 0.46 | -0.85 | 0.46 | -0.85 | 1.32 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.02

- Top 1% of name-days: 27% of the gross P&L (11% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.10% against 1.09%).
- Against the market: long side 0.66% a year (Sharpe 0.85), short side 0.43% (Sharpe 0.59; positive = its names lagged the market); long share 61%. Raw: long 2.68%, short -1.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.84% | 1.27 | 0.08 |
| mid | 4% | 0.05% | 0.06 | 0.08 |
| high | 18% | 0.20% | 0.45 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | 0.030% | 2.8% | 178 |
| NNBR@2004-02-06 | NNBR | 0.025% | 2.3% | 349 |
| MW@2004-01-02 | TLRD | 0.025% | 2.3% | 464 |
| MTSI@2012-03-15 | MTSI | -0.024% | -2.2% | 471 |
| UFPI@2004-01-02 | UFPI | 0.023% | 2.1% | 609 |
| SOLR@2008-07-24 |  | 0.022% | 2.0% | 80 |
| NEOG@2004-01-02 | NEOG | 0.021% | 1.9% | 550 |
| RGEN@2004-01-02 | RGEN | 0.021% | 1.9% | 519 |
| USNA@2004-01-02 | USNA | 0.021% | 1.9% | 609 |
| EDMC@2009-10-02 | EDMC | 0.019% | 1.7% | 60 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00146 | -92.8% | 0.1356% | 1.2% | yes |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00127 | 86.9% | 0.1104% | 1.0% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00159 | 68.7% | 0.1093% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00081 | 130.0% | -0.1049% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00042 | 230.9% | -0.0969% | -0.9% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00150 | -59.5% | 0.0893% | 0.8% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | 0.00136 | -64.9% | -0.0886% | -0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00057 | 146.0% | -0.0838% | -0.8% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00129 | 62.9% | 0.0813% | 0.7% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00134 | 60.2% | -0.0807% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.34 | 0.51 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **87,677**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
