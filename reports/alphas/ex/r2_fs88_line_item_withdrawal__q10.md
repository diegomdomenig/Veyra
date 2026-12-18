# r2_fs88_line_item_withdrawal__q10

As the main score, withdrawals in 10-Qs only.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.09 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1221% / 33% / -147% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / 0.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.18 | -0.19 |
| residual Sharpe after momentum and reversal | 0.17 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.17 |
| rank IC x 100 | 0.15 | -0.12 |
| IC t-stat | 0.84 | -0.69 |
| P&L t-stat, gross, unsmoothed | -0.60 | -0.64 |
| Sharpe, gross, best-net half-life | 0.11 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.11 | **0.17** | 0.02 | -0.05 | 0.01 |
| unsmoothed (h0) | -0.18 | -0.18 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.00 | -0.03 | 0.04 | -0.06 | -0.04 | 0.02 | 0.10 | 0.05 | 0.08 | -0.01 | -0.04 | -0.03 | 0.01 | 0.00 | 0.03 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.18 | -1.32% | 0.56% | 4.5% |
| 2 | -0.40 | -0.17 | -1.18% | 0.44% | 3.5% |
| 5 | -0.34 | -0.12 | -0.98% | 0.40% | 3.2% |
| 10 | -0.28 | -0.06 | -0.79% | 0.38% | 3.0% |
| 20 | -0.18 | 0.04 | -0.47% | 0.35% | 2.8% |
| 40 | -0.15 | 0.08 | -0.37% | 0.32% | 2.5% |
| 60 | -0.12 | 0.11 | -0.28% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.18 | 0.17 | 0.16 | 0.18 | 0.18 | 0.18 | 0.19 | 0.16 | 0.12 | 0.14 | 0.16 | 0.14 | 0.12 | 0.13 | 0.10 | 0.11 | 0.09 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.15 | 0.34 | 0.17 | 0.02 | -0.18 | 0.34 | 0.17 |
| 2013 | 0.65 | 1.02 | 0.84 | 0.67 | 0.43 | 1.02 | 0.84 |
| 2014 | 0.22 | -0.96 | -1.18 | -0.52 | -0.85 | -0.96 | -1.18 |
| 2015 | -0.49 | 0.86 | 0.61 | 0.86 | 0.62 | 0.86 | 0.61 |
| 2016 | 0.03 | -0.77 | -1.00 | -1.83 | -2.11 | -0.77 | -1.00 |
| 2017 | 1.12 | -0.71 | -0.96 | -1.16 | -1.48 | -0.71 | -0.96 |
| 2018 | 0.75 | 0.90 | 0.63 | 0.41 | 0.13 | 0.90 | 0.63 |
| 2019 | 0.59 | -0.68 | -0.96 | -0.08 | -0.42 | -0.68 | -0.96 |
| 2020 | 0.13 | -0.08 | -0.33 | -1.63 | -1.87 | -0.08 | -0.33 |
| 2021 | -0.95 | 0.92 | 0.68 | 1.64 | 1.35 | 0.92 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.11

- Top 1% of name-days: -1221% of the gross P&L (33% of the absolute contributions); top 10 names: -147%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.21% against 0.26%).
- Against the market: long side -0.23% a year (Sharpe -0.20), short side 0.50% (Sharpe 0.20; positive = its names lagged the market); long share -82%. Raw: long 7.27%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -91% | -0.24% | -0.15 | 0.26 |
| mid | 115% | 0.30% | 0.19 | 0.30 |
| high | 76% | 0.20% | 0.16 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNXLD@2010-12-10 | UNXL | 0.293% | 112.3% | 376 |
| SGMS@2004-01-02 | SGMS | -0.222% | -85.1% | 2368 |
| WFR@2004-01-02 | SUNE | 0.211% | 80.6% | 666 |
| IMMU@2004-01-02 |  | -0.157% | -59.9% | 926 |
| GOOG@2004-08-19 | GOOG | -0.147% | -56.1% | 834 |
| NTN@2004-01-02 | BTX | 0.145% | 55.3% | 127 |
| LXU@2004-01-02 | LXU | -0.133% | -50.8% | 1443 |
| OMI@2004-01-02 | OMI | -0.127% | -48.4% | 2218 |
| SWKS@2004-01-02 | SWKS | -0.126% | -48.2% | 2368 |
| CRR@2004-01-02 | CRR | -0.123% | -46.9% | 1572 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.03576 | -26.0% | 0.9297% | 35.6% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.03525 | -23.1% | 0.8145% | 31.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00765 | 98.0% | -0.7493% | -28.7% |  |
| 2013-07-08 | UNXLD@2010-12-10 | UNXL | -0.03603 | 16.1% | -0.5801% | -22.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00642 | -87.3% | 0.5604% | 21.5% | yes |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00627 | 81.4% | -0.5101% | -19.5% |  |
| 2013-10-31 | CRR@2004-01-02 | CRR | -0.01787 | 28.3% | -0.5059% | -19.4% |  |
| 2013-05-08 | ICUI@2004-01-02 | ICUI | -0.03931 | 12.7% | -0.4973% | -19.1% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.01039 | 47.8% | -0.4967% | -19.0% |  |
| 2013-01-31 | CBT@2004-01-02 | CBT | -0.03822 | -12.9% | 0.4920% | 18.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 983% of the gross P&L (42% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.59% against -0.53%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side -0.51% (Sharpe -0.16; positive = its names lagged the market); long share 1%. Raw: long 7.09%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 159% | -0.85% | -0.41 | 0.26 |
| mid | -41% | 0.22% | 0.11 | 0.30 |
| high | -19% | 0.10% | 0.06 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | 0.268% | -50.2% | 666 |
| UNXLD@2010-12-10 | UNXL | 0.200% | -37.4% | 376 |
| LXU@2004-01-02 | LXU | -0.191% | 35.7% | 1371 |
| FCEL@2004-01-02 | FCEL | 0.188% | -35.1% | 273 |
| SGMS@2004-01-02 | SGMS | -0.187% | 34.9% | 2296 |
| LRN@2007-12-13 | LRN | -0.182% | 34.1% | 2296 |
| TPX@2004-01-02 | TPX | -0.169% | 31.6% | 2296 |
| SYNA@2004-01-02 | SYNA | -0.158% | 29.6% | 2296 |
| AIR@2004-01-02 | AIR | 0.154% | -28.8% | 2296 |
| TGI@2004-01-02 | TGI | -0.150% | 28.0% | 2296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01857 | -87.3% | 1.6220% | -30.4% | yes |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.02439 | 36.4% | -0.8887% | 16.6% |  |
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.03332 | -26.0% | 0.8663% | -16.2% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01856 | 45.6% | -0.8466% | 15.9% |  |
| 2021-03-01 | WIFI@2011-05-04 | WIFI | -0.03304 | 25.1% | -0.8289% | 15.5% |  |
| 2020-03-18 | AIR@2004-01-02 | AIR | -0.02443 | -33.8% | 0.8248% | -15.5% |  |
| 2020-03-09 | BCEI@2011-12-15 | BCEI | -0.02418 | -33.0% | 0.7978% | -14.9% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.03315 | -23.1% | 0.7659% | -14.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00767 | 98.0% | -0.7516% | 14.1% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.01789 | 41.7% | -0.7464% | 14.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.29 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **49,128**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
