# r2_fs42_bb_price_anchor__band10_avg

Control: __band10 with the anchor replaced by the mean log close of the same quarters (same names).

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.52 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.30 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 113% / 12% / -8% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.41 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 54% |
| event IC (scored names only), mean / t-stat | -0.0019 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / -0.69% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.17 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.16 | 0.09 |
| residual Sharpe after momentum and reversal | 0.52 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.20 |
| rank IC x 100 | -0.06 | 0.09 |
| IC t-stat | -0.41 | 0.53 |
| P&L t-stat, gross, unsmoothed | 0.50 | 0.29 |
| Sharpe, gross, best-net half-life | 0.27 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.18 |
| best-net half-life | 10 | 10 |
| style R² | 0.09 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.30 | **0.52** | -0.08 | -0.13 | 0.06 |
| unsmoothed (h0) | 0.16 | 0.34 | -0.06 | -0.11 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.11 | -0.09 | 0.07 | 0.00 | -0.03 | -0.14 | 0.23 | -0.08 | -0.03 | 0.06 | -0.00 | 0.03 | 0.05 | -0.03 | 0.09 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | 0.16 | -3.24% | 3.38% | 26.8% |
| 2 | -0.53 | 0.25 | -1.30% | 1.66% | 13.2% |
| 5 | -0.28 | 0.30 | -0.68% | 1.15% | 9.1% |
| 10 | -0.19 | 0.27 | -0.46% | 0.87% | 6.9% |
| 20 | -0.32 | 0.11 | -0.74% | 0.74% | 5.9% |
| 40 | -0.42 | -0.04 | -0.93% | 0.58% | 4.6% |
| 60 | -0.53 | -0.15 | -1.09% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.01 | 0.05 | -0.08 | -0.09 | -0.10 | -0.16 | -0.01 | -0.02 | 0.05 | -0.02 | -0.03 | 0.12 | 0.13 | 0.15 | 0.16 | 0.15 | 0.14 | 0.10 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.44 | -0.26 | 0.36 | -1.35 | 0.50 | -0.06 |
| 2013 | 0.28 | -0.39 | -1.08 | 0.66 | -1.06 | -0.59 | -1.18 |
| 2014 | 0.29 | 0.20 | -0.62 | -0.08 | -2.17 | 0.28 | -0.37 |
| 2015 | -0.06 | 1.13 | 0.51 | 0.91 | -0.99 | 1.28 | 0.79 |
| 2016 | -0.61 | -0.56 | -1.32 | -1.22 | -3.19 | -0.34 | -0.95 |
| 2017 | -0.69 | 0.67 | 0.06 | -0.09 | -1.64 | 0.51 | 0.03 |
| 2018 | -0.00 | 0.09 | -0.51 | -0.03 | -1.62 | -0.55 | -1.04 |
| 2019 | -0.25 | 0.16 | -0.50 | -0.64 | -2.37 | 0.38 | -0.13 |
| 2020 | 0.27 | -0.09 | -0.51 | 0.20 | -0.84 | 0.01 | -0.35 |
| 2021 | -0.00 | 1.16 | 0.72 | 1.04 | -0.25 | 0.99 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.30

- Top 1% of name-days: 113% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.71% against 0.73%).
- Against the market: long side 1.48% a year (Sharpe 0.51), short side -0.77% (Sharpe -0.31; positive = its names lagged the market); long share 207%. Raw: long 9.37%, short -8.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 0.67% | 0.55 | 0.22 |
| mid | -26% | -0.19% | -0.13 | 0.31 |
| high | 33% | 0.24% | 0.13 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UEIC@2004-01-02 | UEIC | -0.156% | -21.5% | 2105 |
| AAON@2004-01-02 | AAON | 0.126% | 17.4% | 1410 |
| CAT@2004-01-02 | CAT | -0.099% | -13.7% | 1245 |
| GNTX@2004-01-02 | GNTX | -0.092% | -12.7% | 1317 |
| IPGP@2006-12-13 | IPGP | -0.089% | -12.3% | 633 |
| ACOR@2006-02-10 | ACOR | 0.089% | 12.3% | 218 |
| MAN@2004-01-02 | MAN | -0.089% | -12.3% | 1083 |
| SSD@2004-01-02 | SSD | 0.086% | 11.8% | 433 |
| MAS@2004-01-02 | MAS | 0.083% | 11.4% | 1590 |
| KLIC@2004-01-02 | KLIC | 0.081% | 11.2% | 1310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-26 | AAON@2004-01-02 | AAON | 0.03379 | 13.2% | 0.4473% | 6.2% |  |
| 2017-03-01 | PANW@2012-07-20 | PANW | 0.01796 | -24.2% | -0.4339% | -6.0% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | -0.01154 | -35.2% | 0.4068% | 5.6% |  |
| 2020-03-24 | YUM@2004-01-02 | YUM | -0.01638 | 23.2% | -0.3808% | -5.3% |  |
| 2015-08-26 | CAM@2004-01-02 | CAM | 0.00863 | 41.1% | 0.3550% | 4.9% |  |
| 2020-12-14 | ALXN@2004-01-02 | ALXN | -0.01179 | 29.2% | -0.3443% | -4.8% |  |
| 2020-12-21 | GY@2004-01-02 | AJRD | 0.01328 | 25.5% | 0.3390% | 4.7% |  |
| 2020-03-24 | CRMT@2004-01-02 | CRMT | -0.01309 | 25.6% | -0.3353% | -4.6% |  |
| 2020-11-09 | CFR@2004-01-02 | CFR | 0.02126 | 15.2% | 0.3228% | 4.5% |  |
| 2021-01-06 | WFSL@2004-01-02 | WAFD | 0.03387 | 9.5% | 0.3204% | 4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 239% of the gross P&L (12% of the absolute contributions); top 10 names: 97%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.36% against 0.39%).
- Against the market: long side 1.18% a year (Sharpe 0.37), short side -0.80% (Sharpe -0.31; positive = its names lagged the market); long share 306%. Raw: long 9.07%, short -8.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 169% | 0.66% | 0.51 | 0.22 |
| mid | -147% | -0.57% | -0.41 | 0.30 |
| high | 78% | 0.30% | 0.16 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KLIC@2004-01-02 | KLIC | 0.137% | 35.3% | 1248 |
| QCOM@2004-01-02 | QCOM | -0.096% | -24.8% | 1493 |
| CAT@2004-01-02 | CAT | -0.093% | -23.9% | 1183 |
| FSS@2004-01-02 | FSS | 0.091% | 23.5% | 310 |
| CHCO@2004-01-02 | CHCO | 0.091% | 23.4% | 1297 |
| AAON@2004-01-02 | AAON | 0.084% | 21.7% | 1360 |
| SIGI@2004-01-02 | SIGI | 0.084% | 21.6% | 2218 |
| PRI@2010-04-01 | PRI | 0.081% | 21.0% | 1729 |
| TXRH@2004-10-05 | TXRH | -0.081% | -20.9% | 756 |
| INTU@2004-01-02 | INTU | 0.079% | 20.5% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | SWKS@2004-01-02 | SWKS | 0.03484 | -18.2% | -0.6339% | -16.4% |  |
| 2013-08-15 | VLTR@2004-07-29 | VLTR | 0.00957 | 54.8% | 0.5243% | 13.5% |  |
| 2020-03-13 | AAON@2004-01-02 | AAON | 0.01977 | 26.2% | 0.5189% | 13.4% |  |
| 2020-03-16 | GPN@2004-01-02 | GPN | 0.02661 | -19.2% | -0.5101% | -13.2% |  |
| 2020-03-16 | WLP@2004-01-02 | ANTM | 0.02845 | -17.1% | -0.4873% | -12.6% |  |
| 2020-03-16 | NUAN@2004-01-02 | NUAN | 0.02863 | -16.8% | -0.4811% | -12.4% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | -0.00933 | 50.4% | -0.4706% | -12.1% |  |
| 2020-03-16 | SLM@2004-01-02 | SLM | 0.02491 | -17.8% | -0.4432% | -11.4% |  |
| 2020-03-16 | ETSY@2015-04-16 | ETSY | 0.02914 | -15.0% | -0.4375% | -11.3% |  |
| 2015-08-26 | CAM@2004-01-02 | CAM | 0.01019 | 41.1% | 0.4190% | 10.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.42 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **56,240**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
