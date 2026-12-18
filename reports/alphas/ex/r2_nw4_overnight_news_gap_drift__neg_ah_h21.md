# r2_nw4_overnight_news_gap_drift__neg_ah_h21

As __neg_h21 with the article after the close of t-1 only (AH slot: the complement of __neg_pre_h21).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.09** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.12 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1000% / 21% / -150% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.52 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0074 / -1.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.12% / 0.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.06 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.09 | -0.15 |
| residual Sharpe after momentum and reversal | 0.26 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.12 |
| rank IC x 100 | -0.31 | -0.27 |
| IC t-stat | -1.52 | -1.43 |
| P&L t-stat, gross, unsmoothed | -0.28 | -0.44 |
| Sharpe, gross, best-net half-life | 0.09 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.09 | **0.26** | -0.10 | -0.04 | 0.06 |
| unsmoothed (h0) | -0.09 | -0.05 | -0.05 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | -0.15 | 0.04 | -0.05 | -0.10 | -0.22 | 0.11 | -0.20 | 0.00 | 0.11 | 0.14 | 0.24 | 0.16 | -0.16 | 0.13 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.09 | -2.40% | 2.00% | 15.8% |
| 2 | -0.49 | 0.04 | -1.28% | 1.19% | 9.4% |
| 5 | -0.50 | -0.04 | -1.27% | 0.97% | 7.7% |
| 10 | -0.47 | -0.06 | -1.14% | 0.76% | 6.1% |
| 20 | -0.41 | -0.05 | -0.90% | 0.55% | 4.3% |
| 40 | -0.30 | 0.03 | -0.59% | 0.41% | 3.3% |
| 60 | -0.23 | 0.09 | -0.44% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.26 | -0.34 | -0.51 | -0.35 | -0.31 | -0.28 | -0.20 | -0.16 | -0.27 | -0.25 | -0.10 | -0.08 | -0.14 | -0.17 | -0.15 | 0.02 | -0.16 | -0.17 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.81 | -0.76 | -1.20 | -1.19 | -2.31 | -0.76 | -1.20 |
| 2013 | -0.35 | -0.08 | -0.57 | 0.68 | -0.43 | -0.08 | -0.57 |
| 2014 | -1.02 | -1.07 | -1.51 | -1.42 | -2.44 | -1.07 | -1.51 |
| 2015 | 0.78 | -0.08 | -0.45 | -1.23 | -2.06 | -0.08 | -0.45 |
| 2016 | -0.44 | 1.04 | 0.62 | 0.63 | -0.21 | 1.04 | 0.62 |
| 2017 | -0.28 | -0.03 | -0.38 | -0.51 | -1.54 | -0.03 | -0.38 |
| 2018 | 0.22 | 2.18 | 1.85 | 1.21 | 0.16 | 2.18 | 1.85 |
| 2019 | -0.90 | -0.38 | -0.67 | -0.67 | -1.32 | -0.38 | -0.67 |
| 2020 | 1.41 | -0.64 | -0.89 | -0.02 | -0.54 | -0.64 | -0.89 |
| 2021 | -1.56 | 0.64 | 0.39 | 1.14 | 0.52 | 0.64 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.09

- Top 1% of name-days: -1000% of the gross P&L (21% of the absolute contributions); top 10 names: -150%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.21% against 0.18%).
- Against the market: long side -0.12% a year (Sharpe -0.11), short side 0.32% (Sharpe 0.14; positive = its names lagged the market); long share -63%. Raw: long 7.74%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 161% | 0.29% | 0.26 | 0.29 |
| mid | 6% | 0.01% | 0.01 | 0.34 |
| high | -66% | -0.12% | -0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FCEL@2004-01-02 | FCEL | -0.162% | -89.8% | 267 |
| APPY@2007-08-28 | RIOT | 0.119% | 66.0% | 419 |
| CDLX@2018-02-09 | CDLX | -0.112% | -62.2% | 583 |
| MARA@2014-07-28 | MARA | -0.109% | -60.4% | 231 |
| GRWG@2019-12-02 | GRWG | -0.084% | -46.3% | 267 |
| CASA@2017-12-15 | CASA | 0.076% | 42.2% | 220 |
| TERP@2014-07-18 |  | 0.075% | 41.7% | 1281 |
| NEO@2012-12-10 | NEO | -0.075% | -41.6% | 775 |
| PSNL@2019-06-20 | PSNL | 0.074% | 41.3% | 231 |
| WFII@2004-01-02 | KTOS | -0.074% | -41.2% | 1215 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.01668 | 47.2% | -0.7867% | -43.7% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.01537 | 42.4% | -0.6519% | -36.2% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.01459 | 42.9% | -0.6258% | -34.8% |  |
| 2017-05-25 | BCRX@2004-01-02 | BCRX | -0.01543 | 31.2% | -0.4814% | -26.7% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00883 | -54.2% | 0.4782% | 26.6% |  |
| 2020-03-16 | TWST@2018-10-31 | TWST | -0.02000 | -22.9% | 0.4570% | 25.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00445 | 101.1% | -0.4497% | -25.0% |  |
| 2020-12-23 | FCEL@2004-01-02 | FCEL | -0.01524 | 24.9% | -0.3794% | -21.1% |  |
| 2018-08-10 | RDFN@2017-07-28 | RDFN | -0.01556 | -22.4% | 0.3483% | 19.3% |  |
| 2020-03-04 | CDLX@2018-02-09 | CDLX | -0.00910 | -36.7% | 0.3342% | 18.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: 1602% of the gross P&L (42% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.32% against -0.23%).
- Against the market: long side -0.32% a year (Sharpe -0.22), short side 0.11% (Sharpe 0.04; positive = its names lagged the market); long share 153%. Raw: long 5.09%, short -5.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -158% | 0.36% | 0.23 | 0.20 |
| mid | 69% | -0.16% | -0.10 | 0.23 |
| high | 188% | -0.43% | -0.29 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RLYP@2013-11-15 |  | -0.122% | 52.9% | 345 |
| PRTA@2012-12-21 | PRTA | 0.120% | -52.0% | 1228 |
| AKS@2004-01-02 | AKS | -0.116% | 50.5% | 669 |
| ADXS@2013-10-17 | ADXS | -0.108% | 46.9% | 489 |
| PCG@2004-01-02 | PCG | -0.105% | 45.7% | 1715 |
| CVM@2004-01-02 | CVM | 0.095% | -41.1% | 261 |
| GTHX@2017-05-17 | GTHX | 0.087% | -37.8% | 418 |
| TALO@2018-05-10 | TALO | 0.085% | -37.0% | 261 |
| MOH@2004-01-02 | MOH | -0.085% | 36.9% | 1715 |
| MARA@2014-07-28 | MARA | -0.085% | 36.9% | 119 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01358 | 74.6% | -1.0129% | 44.1% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | -0.01686 | -41.2% | 0.6953% | -30.2% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.01256 | 54.5% | -0.6837% | 29.7% |  |
| 2021-06-28 | CVM@2004-01-02 | CVM | -0.01484 | -45.4% | 0.6740% | -29.3% |  |
| 2018-12-20 | GTHX@2017-05-17 | GTHX | -0.01434 | -42.6% | 0.6103% | -26.5% |  |
| 2013-05-06 | MBI@2004-01-02 | MBI | -0.01308 | 45.4% | -0.5937% | 25.8% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.01023 | 56.9% | -0.5818% | 25.3% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.01362 | 42.4% | -0.5778% | 25.1% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.01500 | -36.9% | 0.5536% | -24.1% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.01159 | 47.2% | -0.5466% | 23.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.50 | -0.26 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **44,984**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
