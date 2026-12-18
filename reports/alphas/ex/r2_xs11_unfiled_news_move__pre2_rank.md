# r2_xs11_unfiled_news_move__pre2_rank

As __pre2 with the rank transform.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.14** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.12 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.11 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 37% / 20% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 1.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.93 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.71 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | 4.58% |
| daily turnover | 16.1% |
| cost-model cost a year | 9.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / 5.43% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.52.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.87 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | 0.92 | 0.67 |
| residual Sharpe after momentum and reversal | 1.12 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.79 |
| rank IC x 100 | 0.06 | 0.09 |
| IC t-stat | 1.28 | 1.88 |
| P&L t-stat, gross, unsmoothed | 2.93 | 2.18 |
| Sharpe, gross, best-net half-life | 1.08 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 | 0.61 |
| best-net half-life | 5 | 40 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.14 | **1.12** | -0.06 | 0.09 | 0.00 |
| unsmoothed (h0) | 0.92 | 0.90 | -0.05 | 0.10 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | 0.05 | -0.06 | 0.04 | 0.03 | -0.06 | -0.03 | -0.05 | -0.04 | 0.06 | 0.07 | 0.04 | 0.03 | 0.01 | 0.02 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.92 | 1.99% | 5.63% | 44.7% |
| 2 | 0.71 | 1.14 | 5.38% | 3.06% | 24.3% |
| 5 | 0.72 | 1.08 | 4.58% | 2.03% | 16.1% |
| 10 | 0.70 | 1.02 | 3.59% | 1.36% | 10.8% |
| 20 | 0.54 | 0.81 | 2.22% | 0.88% | 7.0% |
| 40 | 0.31 | 0.56 | 1.07% | 0.61% | 4.8% |
| 60 | 0.25 | 0.49 | 0.82% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.13 | 0.12 | 0.08 | 0.06 | 0.08 | 0.07 | 0.06 | 0.05 | 0.03 | 0.05 | 0.08 | 0.03 | 0.05 | 0.08 | 0.08 | 0.01 | 0.00 | 0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -0.32 | -0.93 | -1.16 | -2.13 | -0.31 | -0.77 |
| 2013 | -0.05 | -1.25 | -1.96 | -1.00 | -2.08 | -0.33 | -0.90 |
| 2014 | 0.24 | 1.34 | 0.74 | 2.67 | 1.77 | 1.01 | 0.50 |
| 2015 | 0.22 | 0.74 | 0.22 | 1.22 | 0.40 | 0.67 | 0.24 |
| 2016 | 0.22 | 2.11 | 1.72 | 1.17 | 0.63 | 2.59 | 2.28 |
| 2017 | -0.09 | -0.48 | -0.99 | -1.66 | -2.45 | 0.00 | -0.40 |
| 2018 | 0.17 | 0.97 | 0.65 | 0.55 | -0.00 | 1.19 | 0.93 |
| 2019 | 0.08 | 3.05 | 2.75 | 3.11 | 2.56 | 2.70 | 2.41 |
| 2020 | 0.12 | 2.44 | 2.14 | 2.03 | 1.62 | 1.63 | 1.37 |
| 2021 | -0.04 | 1.27 | 0.84 | 1.62 | 0.99 | 0.44 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.14

- Top 1% of name-days: 88% of the gross P&L (37% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 8.04% against 8.67%).
- Against the market: long side 2.74% a year (Sharpe 0.43), short side 5.90% (Sharpe 1.05; positive = its names lagged the market); long share 32%. Raw: long 8.74%, short -0.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 2.46% | 0.62 | 0.15 |
| mid | 12% | 1.02% | 0.22 | 0.25 |
| high | 60% | 5.18% | 1.03 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RIMM@2004-01-02 | BB | -0.497% | -5.7% | 1297 |
| PTLA@2013-05-22 | PTLA | -0.468% | -5.4% | 233 |
| TSRO@2012-06-28 |  | 0.452% | 5.2% | 455 |
| ALNY@2004-05-28 | ALNY | 0.394% | 4.5% | 1529 |
| CRBP@2015-04-16 | CRBP | 0.368% | 4.2% | 136 |
| SHOP@2015-05-21 | SHOP | 0.312% | 3.6% | 303 |
| ARDX@2014-06-19 | ARDX | 0.308% | 3.6% | 22 |
| SNCR@2006-06-15 | SNCR | 0.303% | 3.5% | 350 |
| SSRI@2004-01-02 | SSRM | 0.300% | 3.5% | 223 |
| EBIX@2004-01-02 | EBIX | 0.294% | 3.4% | 794 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.07773 | 58.5% | 4.5450% | 5.3% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.10845 | -41.8% | -4.5347% | -5.2% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.08696 | 51.3% | 4.4592% | 5.2% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.05667 | 43.1% | 2.4408% | 2.8% |  |
| 2021-04-30 | ARDX@2014-06-19 | ARDX | -0.16698 | -13.3% | 2.2185% | 2.6% |  |
| 2019-08-08 | SYMC@2004-01-02 | SYMC | 0.15996 | 12.3% | 1.9671% | 2.3% |  |
| 2020-02-06 | MDP@2004-01-02 | MDP | 0.12921 | 15.1% | 1.9468% | 2.2% |  |
| 2020-01-10 | PTLA@2013-05-22 | PTLA | 0.04725 | -40.3% | -1.9062% | -2.2% |  |
| 2020-09-23 | ACB@2018-10-23 | ACB | 0.06397 | -29.4% | -1.8790% | -2.2% |  |
| 2017-10-06 | SNCR@2006-06-15 | SNCR | 0.05616 | 32.0% | 1.7968% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.92

- Top 1% of name-days: 71% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 7.24% against 7.83%).
- Against the market: long side 2.45% a year (Sharpe 0.36), short side 5.35% (Sharpe 0.85; positive = its names lagged the market); long share 31%. Raw: long 8.25%, short -0.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 2.26% | 0.52 | 0.14 |
| mid | -1% | -0.06% | -0.01 | 0.23 |
| high | 72% | 5.63% | 0.99 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 | TSRO | 0.505% | 6.5% | 78 |
| DB@2004-01-02 | DB | -0.467% | -6.0% | 281 |
| CRBP@2015-04-16 | CRBP | 0.452% | 5.8% | 18 |
| AGIO@2013-07-24 | AGIO | 0.439% | 5.6% | 47 |
| SNCR@2006-06-15 | SNCR | 0.397% | 5.1% | 29 |
| MDCA@2004-01-02 | MDCA | -0.386% | -4.9% | 10 |
| SSRI@2004-01-02 | SSRM | 0.382% | 4.9% | 45 |
| SGMO@2004-01-02 | SGMO | 0.374% | 4.8% | 54 |
| RIMM@2004-01-02 | BB | -0.367% | -4.7% | 277 |
| WPI@2004-01-02 | AGN | 0.365% | 4.7% | 239 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.11349 | -41.8% | -4.7454% | -6.1% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.09181 | 51.3% | 4.7084% | 6.0% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.07995 | 58.5% | 4.6752% | 6.0% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.12905 | 26.3% | -3.3922% | -4.3% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.05726 | 43.1% | 2.4662% | 3.2% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.05994 | 40.9% | 2.4487% | 3.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.02621 | -89.9% | 2.3559% | 3.0% | yes |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.03854 | -59.5% | -2.2940% | -2.9% |  |
| 2021-08-11 | MRNA@2018-12-07 | MRNA | -0.13327 | -15.6% | 2.0841% | 2.7% |  |
| 2020-09-23 | ACB@2018-10-23 | ACB | 0.07007 | -29.4% | -2.0580% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.01 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **17,376**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
