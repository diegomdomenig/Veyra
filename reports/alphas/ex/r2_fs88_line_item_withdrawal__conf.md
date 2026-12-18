# r2_fs88_line_item_withdrawal__conf

Confirmed withdrawals: also absent from the firm's next filing (any form), known at that filing.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.10** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.22 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.11 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1416% / 33% / -289% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.09 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.11 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | 0.02 |
| residual Sharpe after momentum and reversal | 0.22 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.11 |
| rank IC x 100 | 0.18 | -0.03 |
| IC t-stat | 1.00 | -0.17 |
| P&L t-stat, gross, unsmoothed | -0.09 | 0.06 |
| Sharpe, gross, best-net half-life | 0.10 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.09 |
| best-net half-life | 20 | 20 |
| style R² | 0.07 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.10 | **0.22** | -0.01 | -0.09 | 0.02 |
| unsmoothed (h0) | -0.03 | 0.10 | -0.01 | -0.10 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | 0.00 | -0.02 | 0.10 | -0.11 | -0.01 | -0.02 | 0.19 | 0.07 | 0.04 | 0.01 | -0.02 | -0.06 | 0.01 | 0.01 | 0.07 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | -0.03 | -0.79% | 0.51% | 4.0% |
| 2 | -0.22 | 0.03 | -0.54% | 0.40% | 3.2% |
| 5 | -0.18 | 0.06 | -0.44% | 0.37% | 2.9% |
| 10 | -0.16 | 0.08 | -0.38% | 0.34% | 2.7% |
| 20 | -0.13 | 0.10 | -0.31% | 0.32% | 2.5% |
| 40 | -0.20 | 0.04 | -0.43% | 0.30% | 2.4% |
| 60 | -0.18 | 0.07 | -0.38% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.15 | 0.11 | 0.09 | 0.09 | 0.07 | 0.08 | 0.08 | 0.08 | 0.10 | 0.10 | 0.11 | 0.13 | 0.15 | 0.15 | 0.12 | 0.15 | 0.13 | 0.11 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -2.61 | 0.29 | 0.17 | 0.26 | 0.12 | 0.29 | 0.17 |
| 2013 | 0.89 | 0.08 | -0.11 | 0.23 | 0.02 | 0.08 | -0.11 |
| 2014 | 0.80 | -1.16 | -1.41 | -0.86 | -1.17 | -1.16 | -1.41 |
| 2015 | -0.48 | 1.42 | 1.11 | 0.92 | 0.52 | 1.42 | 1.11 |
| 2016 | -0.93 | 0.34 | 0.07 | 0.19 | -0.14 | 0.34 | 0.07 |
| 2017 | 0.96 | 1.02 | 0.76 | 0.22 | -0.12 | 1.02 | 0.76 |
| 2018 | 0.26 | 1.18 | 0.86 | 0.28 | -0.12 | 1.18 | 0.86 |
| 2019 | 0.58 | -1.46 | -1.76 | -0.40 | -0.77 | -1.46 | -1.76 |
| 2020 | 1.57 | 0.00 | -0.19 | -0.32 | -0.54 | 0.00 | -0.19 |
| 2021 | -1.20 | -0.26 | -0.52 | -0.21 | -0.49 | -0.26 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.10

- Top 1% of name-days: -1416% of the gross P&L (33% of the absolute contributions); top 10 names: -289%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.24% against 0.23%).
- Against the market: long side 0.14% a year (Sharpe 0.12), short side 0.10% (Sharpe 0.04; positive = its names lagged the market); long share 58%. Raw: long 6.62%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.20% | 0.12 | 0.24 |
| mid | -122% | -0.28% | -0.19 | 0.28 |
| high | 136% | 0.31% | 0.22 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.250% | -108.1% | 2226 |
| YHOO@2004-01-02 | AABA | -0.193% | -83.4% | 1136 |
| OMI@2004-01-02 | OMI | -0.148% | -63.8% | 2076 |
| UNXLD@2010-12-10 | UNXL | 0.129% | 55.5% | 316 |
| SWKS@2004-01-02 | SWKS | -0.116% | -50.2% | 2226 |
| AKS@2004-01-02 | AKS | 0.116% | 49.9% | 692 |
| SPAR@2004-01-02 | SHYF | -0.114% | -49.2% | 442 |
| AGS@2018-01-26 | AGS | 0.107% | 46.1% | 253 |
| FMI@2013-09-25 |  | -0.102% | -43.8% | 862 |
| CRR@2004-01-02 | CRR | -0.099% | -42.5% | 1430 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-13 | AKS@2004-01-02 | AKS | -0.03921 | -17.6% | 0.6894% | 29.8% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.01094 | 59.3% | -0.6486% | -28.0% |  |
| 2013-09-05 | KDN@2004-01-02 | KDN | -0.02809 | 22.9% | -0.6419% | -27.7% |  |
| 2013-10-31 | CRR@2004-01-02 | CRR | -0.02165 | 28.3% | -0.6130% | -26.5% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00747 | 81.4% | -0.6079% | -26.3% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.01344 | 42.9% | -0.5770% | -24.9% |  |
| 2017-04-25 | LXU@2004-01-02 | LXU | -0.01800 | 30.7% | -0.5534% | -23.9% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00800 | 65.8% | -0.5262% | -22.7% |  |
| 2013-11-08 | UNXLD@2010-12-10 | UNXL | -0.02589 | -19.4% | 0.5018% | 21.7% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.01033 | 43.0% | -0.4439% | -19.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 6224% of the gross P&L (37% of the absolute contributions); top 10 names: 138%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.05% against -0.07%).
- Against the market: long side 0.29% a year (Sharpe 0.24), short side -0.34% (Sharpe -0.13; positive = its names lagged the market); long share -580%. Raw: long 6.68%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -699% | 0.47% | 0.25 | 0.24 |
| mid | 1099% | -0.74% | -0.47 | 0.27 |
| high | -300% | 0.20% | 0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.297% | 441.2% | 2186 |
| MPET@2004-01-02 | TELL | 0.169% | -250.6% | 522 |
| AGS@2018-01-26 | AGS | 0.155% | -229.8% | 253 |
| ATRO@2004-01-02 | ATRO | 0.147% | -218.1% | 1890 |
| OMI@2004-01-02 | OMI | -0.140% | 208.0% | 2036 |
| GCO@2004-01-02 | GCO | 0.140% | -207.6% | 2186 |
| KBH@2004-01-02 | KBH | -0.139% | 206.6% | 2186 |
| SWKS@2004-01-02 | SWKS | -0.125% | 185.5% | 2186 |
| LRN@2007-12-13 | LRN | -0.121% | 179.3% | 2186 |
| WFR@2004-01-02 | SUNE | 0.119% | -176.3% | 606 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.01516 | 59.3% | -0.8991% | 133.7% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | -0.01404 | -51.0% | 0.7163% | -106.5% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00830 | 81.4% | -0.6756% | 100.5% |  |
| 2013-10-31 | CRR@2004-01-02 | CRR | -0.02322 | 28.3% | -0.6574% | 97.7% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.01521 | 42.9% | -0.6527% | 97.0% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.01489 | 43.0% | -0.6400% | 95.2% |  |
| 2012-11-13 | AKS@2004-01-02 | AKS | -0.03582 | -17.6% | 0.6299% | -93.6% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00894 | 65.8% | -0.5883% | 87.5% |  |
| 2020-03-18 | AGS@2018-01-26 | AGS | -0.01422 | -41.3% | 0.5879% | -87.4% |  |
| 2017-04-25 | LXU@2004-01-02 | LXU | -0.01901 | 30.7% | -0.5844% | 86.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.11 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **48,330**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
