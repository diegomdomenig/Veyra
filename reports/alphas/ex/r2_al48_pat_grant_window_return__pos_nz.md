# r2_al48_pat_grant_window_return__pos_nz

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week have no score; sum max(r_g, 0) / sqrt(weeks) over 26 weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.59 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.66 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 12% / 24% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.50 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.99% / -0.72% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.55.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.27 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.49 | 0.22 |
| residual Sharpe after momentum and reversal | 0.59 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.39 |
| rank IC x 100 | 0.19 | 0.62 |
| IC t-stat | 2.06 | 3.68 |
| P&L t-stat, gross, unsmoothed | 1.50 | 0.68 |
| Sharpe, gross, best-net half-life | 0.63 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.10 |
| best-net half-life | 40 | 40 |
| style R² | 0.12 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.63 | **0.59** | 0.13 | -0.03 | 0.09 |
| unsmoothed (h0) | 0.49 | 0.53 | 0.10 | -0.07 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.06 | 0.05 | 0.02 | 0.03 | -0.02 | 0.26 | 0.07 | -0.03 | 0.12 | -0.11 | -0.09 | -0.13 | -0.07 | -0.00 | 0.12 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.49 | 0.03% | 0.71% | 5.6% |
| 2 | 0.07 | 0.45 | 0.14% | 0.52% | 4.1% |
| 5 | 0.10 | 0.44 | 0.19% | 0.44% | 3.5% |
| 10 | 0.19 | 0.51 | 0.38% | 0.39% | 3.1% |
| 20 | 0.26 | 0.56 | 0.52% | 0.35% | 2.8% |
| 40 | 0.34 | 0.63 | 0.67% | 0.32% | 2.5% |
| 60 | 0.31 | 0.59 | 0.61% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.17 | 0.18 | 0.16 | 0.15 | 0.16 | 0.15 | 0.16 | 0.16 | 0.16 | 0.17 | 0.17 | 0.18 | 0.18 | 0.20 | 0.19 | 0.20 | 0.22 | 0.22 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.74 | 0.43 | -0.08 | -0.64 | 0.74 | 0.43 |
| 2013 | 0.49 | 1.70 | 1.36 | 2.14 | 1.53 | 1.70 | 1.36 |
| 2014 | 0.27 | -0.18 | -0.46 | 0.43 | -0.11 | -0.18 | -0.46 |
| 2015 | 0.07 | 0.46 | 0.16 | 0.72 | 0.20 | 0.46 | 0.16 |
| 2016 | -0.06 | 0.19 | -0.14 | -0.62 | -1.13 | 0.19 | -0.14 |
| 2017 | 0.11 | 0.05 | -0.23 | -0.38 | -0.84 | 0.05 | -0.23 |
| 2018 | 0.76 | 1.98 | 1.71 | 1.76 | 1.32 | 1.98 | 1.71 |
| 2019 | 0.14 | 0.42 | 0.13 | 0.08 | -0.41 | 0.42 | 0.13 |
| 2020 | 0.10 | 0.39 | 0.14 | 0.74 | 0.36 | 0.39 | 0.14 |
| 2021 | -0.08 | 0.73 | 0.43 | 0.30 | -0.14 | 0.73 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.63

- Top 1% of name-days: 76% of the gross P&L (12% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.23% against 1.24%).
- Against the market: long side 1.99% a year (Sharpe 0.72), short side -0.72% (Sharpe -0.31; positive = its names lagged the market); long share 157%. Raw: long 9.84%, short -8.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.24% | 0.21 | 0.24 |
| mid | 0% | 0.00% | 0.00 | 0.31 |
| high | 81% | 1.00% | 0.84 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.125% | -10.1% | 1302 |
| SQ@2015-11-19 | SQ | 0.111% | 8.9% | 1279 |
| ISIS@2004-01-02 | IONS | 0.083% | 6.7% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.082% | 6.6% | 2331 |
| SNPS@2004-01-02 | SNPS | 0.081% | 6.6% | 2517 |
| TEX@2004-01-02 | TEX | -0.077% | -6.2% | 2511 |
| CDN@2004-01-02 | CDNS | 0.075% | 6.1% | 2517 |
| PCLN@2004-01-02 | BKNG | -0.075% | -6.0% | 1938 |
| PRTA@2012-12-21 | PRTA | 0.075% | 6.0% | 1327 |
| ITCI@2014-01-31 | ITCI | 0.072% | 5.8% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00232 | 295.4% | -0.6863% | -5.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00162 | 281.1% | -0.4550% | -3.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00228 | 193.5% | 0.4405% | 3.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00572 | 76.3% | 0.4363% | 3.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00261 | 145.0% | -0.3782% | -3.1% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00517 | 72.7% | 0.3759% | 3.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00298 | 112.2% | -0.3347% | -2.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00466 | 68.6% | 0.3200% | 2.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00228 | 130.4% | 0.2978% | 2.4% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.00538 | 54.5% | 0.2929% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.90% against 0.98%).
- Against the market: long side 1.87% a year (Sharpe 0.68), short side -0.88% (Sharpe -0.37; positive = its names lagged the market); long share 189%. Raw: long 9.73%, short -8.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.14% | 0.12 | 0.24 |
| mid | -2% | -0.02% | -0.02 | 0.31 |
| high | 88% | 0.86% | 0.72 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.126% | -12.8% | 1302 |
| PRTA@2012-12-21 | PRTA | 0.102% | 10.4% | 1300 |
| SQ@2015-11-19 | SQ | 0.088% | 9.0% | 1279 |
| PBYI@2012-10-19 | PBYI | -0.084% | -8.5% | 1725 |
| ISIS@2004-01-02 | IONS | 0.077% | 7.8% | 2517 |
| LPSN@2004-01-02 | LPSN | 0.076% | 7.7% | 1779 |
| AOS@2004-01-02 | AOS | -0.073% | -7.4% | 2455 |
| IRBT@2005-11-09 | IRBT | 0.070% | 7.1% | 2517 |
| CPS@2013-10-17 | CPS | 0.068% | 6.9% | 1405 |
| SNPS@2004-01-02 | SNPS | 0.068% | 6.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00390 | 130.4% | 0.5088% | 5.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00162 | 281.1% | -0.4565% | -4.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00520 | 84.2% | 0.4378% | 4.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00141 | 295.4% | -0.4152% | -4.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00600 | 68.6% | 0.4118% | 4.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00526 | 76.3% | 0.4015% | 4.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00301 | 112.2% | -0.3378% | -3.4% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00447 | 72.7% | 0.3249% | 3.3% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | 0.00547 | 59.0% | 0.3224% | 3.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00222 | 145.0% | -0.3216% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.02 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **43,458**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
