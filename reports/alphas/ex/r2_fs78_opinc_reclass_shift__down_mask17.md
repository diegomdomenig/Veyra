# r2_fs78_opinc_reclass_shift__down_mask17

Downward leg only, the mask also covering fiscal years starting in 2017 (early adopters of ASU 2017-07).

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.61 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.63 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 313% / 49% / 89% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0088 / 1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.82 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.53% |
| daily turnover | 2.2% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.96% / 0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.67 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.59 | 0.66 |
| residual Sharpe after momentum and reversal | 0.61 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.70 |
| rank IC x 100 | 0.09 | 0.20 |
| IC t-stat | 0.44 | 1.00 |
| P&L t-stat, gross, unsmoothed | 1.82 | 2.05 |
| Sharpe, gross, best-net half-life | 0.59 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.56 |
| best-net half-life | 10 | 2 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.60 | **0.61** | 0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.59 | 0.59 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.06 | -0.01 | 0.00 | -0.02 | 0.03 | 0.02 | 0.06 | -0.03 | -0.02 | 0.04 | 0.05 | 0.04 | 0.05 | -0.09 | 0.03 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.43 | 0.59 | 1.38% | 0.33% | 2.6% |
| 2 | 0.46 | 0.60 | 1.47% | 0.29% | 2.3% |
| 5 | 0.44 | 0.58 | 1.44% | 0.28% | 2.2% |
| 10 | 0.46 | 0.59 | 1.53% | 0.28% | 2.2% |
| 20 | 0.44 | 0.57 | 1.46% | 0.27% | 2.2% |
| 40 | 0.38 | 0.52 | 1.25% | 0.26% | 2.1% |
| 60 | 0.34 | 0.48 | 1.11% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.12 | 0.09 | 0.12 | 0.16 | 0.16 | 0.14 | 0.14 | 0.16 | 0.21 | 0.23 | 0.24 | 0.28 | 0.24 | 0.27 | 0.26 | 0.25 | 0.29 | 0.30 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.51 | 0.70 | 0.44 | 0.66 | 0.38 | 0.52 | 0.28 |
| 2014 | 0.16 | 0.86 | 0.63 | 0.90 | 0.65 | 0.76 | 0.55 |
| 2015 | -0.32 | -0.20 | -0.40 | -0.17 | -0.39 | -0.14 | -0.33 |
| 2016 | 0.24 | 1.96 | 1.79 | 2.05 | 1.87 | 1.89 | 1.74 |
| 2017 | 0.23 | 2.16 | 1.98 | 1.89 | 1.69 | 2.35 | 2.17 |
| 2018 | -0.95 | -0.14 | -0.21 | 0.62 | 0.55 | 0.10 | 0.02 |
| 2019 | -0.72 | 1.43 | 1.36 | 1.43 | 1.36 | 1.44 | 1.37 |
| 2020 | 0.49 | 0.39 | 0.25 | -0.01 | -0.17 | 0.65 | 0.53 |
| 2021 | -0.65 | -0.85 | -0.98 | -0.72 | -0.86 | -1.09 | -1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.60

- Top 1% of name-days: 313% of the gross P&L (49% of the absolute contributions); top 10 names: 89%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.02% against 1.93%).
- Against the market: long side 1.87% a year (Sharpe 0.55), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 98%. Raw: long 8.14%, short -6.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.16% | 0.52 | 0.24 |
| mid | 34% | 0.67% | 0.30 | 0.22 |
| high | 5% | 0.10% | 0.05 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EB@2018-09-20 | EB | 0.375% | 19.4% | 446 |
| PANL@2004-01-02 | OLED | 0.311% | 16.1% | 1703 |
| BLNK@2018-02-14 | BLNK | 0.307% | 15.9% | 241 |
| TPLM@2010-11-05 | TPLM | -0.306% | -15.9% | 375 |
| DVN@2004-01-02 | DVN | -0.302% | -15.7% | 1005 |
| BEAT@2008-03-19 |  | 0.280% | 14.5% | 566 |
| DAR@2004-01-02 | DAR | 0.280% | 14.5% | 1703 |
| DGI@2009-05-14 |  | 0.266% | 13.8% | 1178 |
| COH@2004-01-02 | TPR | 0.251% | 13.0% | 1703 |
| SGMS@2004-01-02 | SGMS | 0.248% | 12.9% | 1703 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.04667 | 31.1% | 1.4492% | 7.5% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.03646 | 37.1% | 1.3537% | 7.0% |  |
| 2020-11-09 | EB@2018-09-20 | EB | 0.03916 | 32.2% | 1.2615% | 6.5% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.04299 | 25.8% | 1.1078% | 5.7% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.02244 | -45.8% | -1.0286% | -5.3% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.02587 | 37.4% | 0.9684% | 5.0% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.02569 | 37.0% | 0.9511% | 4.9% |  |
| 2021-01-28 | ZYME@2017-04-28 | ZYME | 0.04353 | -21.7% | -0.9455% | -4.9% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | 0.02603 | 36.0% | 0.9358% | 4.9% |  |
| 2021-06-09 | CCC@2018-11-02 | CLVT | 0.04375 | -19.6% | -0.8571% | -4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: 311% of the gross P&L (49% of the absolute contributions); top 10 names: 91%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.98% against 1.87%).
- Against the market: long side 1.86% a year (Sharpe 0.55), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 100%. Raw: long 7.95%, short -6.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.28% | 0.57 | 0.23 |
| mid | 25% | 0.47% | 0.22 | 0.22 |
| high | 6% | 0.12% | 0.06 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EB@2018-09-20 | EB | 0.420% | 22.5% | 438 |
| DVN@2004-01-02 | DVN | -0.318% | -17.0% | 1001 |
| PANL@2004-01-02 | OLED | 0.294% | 15.7% | 1691 |
| TPLM@2010-11-05 | TPLM | -0.294% | -15.7% | 375 |
| CELH@2017-05-24 | CELH | 0.288% | 15.4% | 190 |
| DGI@2009-05-14 |  | 0.286% | 15.3% | 1178 |
| BEAT@2008-03-19 | BEAT | 0.277% | 14.8% | 558 |
| DAR@2004-01-02 | DAR | 0.259% | 13.8% | 1691 |
| SGMS@2004-01-02 | SGMS | 0.256% | 13.7% | 1691 |
| VVI@2004-01-02 | VVI | 0.235% | 12.5% | 1684 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.04673 | 31.1% | 1.4509% | 7.8% |  |
| 2020-11-09 | EB@2018-09-20 | EB | 0.04495 | 32.2% | 1.4481% | 7.7% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.03665 | 37.1% | 1.3611% | 7.3% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.02666 | -45.8% | -1.2224% | -6.5% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.04302 | 25.8% | 1.1085% | 5.9% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.02614 | 37.4% | 0.9787% | 5.2% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | 0.02708 | 36.0% | 0.9737% | 5.2% |  |
| 2021-01-28 | ZYME@2017-04-28 | ZYME | 0.04354 | -21.7% | -0.9457% | -5.1% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.02478 | 37.0% | 0.9176% | 4.9% |  |
| 2020-08-06 | ASPS@2009-08-10 | ASPS | 0.02979 | -30.5% | -0.9077% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.29 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **40,336**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
