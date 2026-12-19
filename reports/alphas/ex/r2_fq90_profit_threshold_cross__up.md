# r2_fq90_profit_threshold_cross__up

Up-events only (catalogue form, streak 8): one-signed, long the new profit makers.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.09 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.25 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 532% / 47% / 294% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0107 / 0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 1.9% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.17 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.13 | 0.14 |
| residual Sharpe after momentum and reversal | 0.09 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.20 |
| rank IC x 100 | 0.12 | -0.24 |
| IC t-stat | 0.28 | -0.69 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.50 |
| Sharpe, gross, best-net half-life | 0.18 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.08 |
| best-net half-life | 2 | 2 |
| style R² | 0.10 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.18 | **0.09** | 0.13 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.13 | 0.04 | 0.13 | -0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.08 | -0.00 | -0.02 | 0.06 | 0.24 | 0.02 | 0.01 | 0.02 | -0.09 | -0.04 | -0.04 | -0.01 | 0.19 | 0.10 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.13 | -0.08% | 0.30% | 2.4% |
| 2 | 0.05 | 0.18 | 0.12% | 0.24% | 1.9% |
| 5 | -0.04 | 0.08 | -0.10% | 0.21% | 1.7% |
| 10 | -0.08 | 0.03 | -0.20% | 0.20% | 1.6% |
| 20 | -0.12 | -0.01 | -0.32% | 0.21% | 1.7% |
| 40 | -0.05 | 0.06 | -0.14% | 0.21% | 1.6% |
| 60 | -0.05 | 0.07 | -0.14% | 0.22% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.12 | -0.04 | 0.07 | 0.07 | -0.00 | -0.11 | 0.07 | 0.13 | 0.13 | 0.30 | 0.35 | 0.36 | 0.25 | 0.40 | 0.43 | 0.29 | 0.05 | 0.10 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | 0.18 | 0.00 | -0.19 | 0.29 | 0.08 | 0.00 | -0.19 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | -0.37 | -1.05 | -1.24 | -1.01 | -1.23 | -1.05 | -1.24 |
| 2018 | -1.20 | 0.07 | -0.17 | 0.00 | -0.26 | 0.07 | -0.17 |
| 2019 | -0.06 | 1.92 | 1.80 | 1.67 | 1.53 | 1.92 | 1.80 |
| 2020 | -0.04 | -0.70 | -0.81 | -0.70 | -0.85 | -0.70 | -0.81 |
| 2021 | 1.54 | 1.77 | 1.56 | 1.52 | 1.23 | 1.77 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.18

- Top 1% of name-days: 532% of the gross P&L (47% of the absolute contributions); top 10 names: 294%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.59% against 0.43%).
- Against the market: long side 0.49% a year (Sharpe 0.14), short side -0.06% (Sharpe -0.03; positive = its names lagged the market); long share 115%. Raw: long 3.62%, short -3.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -108% | -0.46% | -0.34 | 0.09 |
| mid | 9% | 0.04% | 0.02 | 0.11 |
| high | 199% | 0.85% | 0.66 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.382% | 89.2% | 311 |
| EXPI@2018-05-21 | EXPI | 0.287% | 67.1% | 279 |
| TSLA@2010-06-29 | TSLA | 0.249% | 58.3% | 759 |
| MARA@2014-07-28 | MARA | 0.210% | 49.1% | 237 |
| ASTM@2004-01-02 | VCEL | 0.200% | 46.7% | 367 |
| OSTK@2004-01-02 | OSTK | 0.182% | 42.5% | 615 |
| CENX@2004-01-02 | CENX | -0.151% | -35.3% | 448 |
| AMD@2004-01-02 | AMD | 0.124% | 28.9% | 678 |
| MDCA@2004-01-02 | MDCA | -0.116% | -27.1% | 269 |
| WLL@2004-01-02 | WLL | -0.110% | -25.7% | 534 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-29 | CARA@2014-01-31 | CARA | 0.02128 | -45.4% | -0.9673% | -22.6% |  |
| 2017-11-02 | KEM@2010-06-22 | KEM | 0.02246 | -35.6% | -0.8000% | -18.7% |  |
| 2020-08-19 | BMRN@2004-01-02 | BMRN | 0.01936 | -35.3% | -0.6831% | -16.0% |  |
| 2021-01-26 | OSTK@2004-01-02 | OSTK | 0.02160 | 28.2% | 0.6102% | 14.3% |  |
| 2017-12-06 | TROX@2012-06-18 | TROX | 0.02213 | -27.0% | -0.5982% | -14.0% |  |
| 2021-05-26 | OMI@2004-01-02 | OMI | 0.01650 | 36.2% | 0.5969% | 14.0% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00951 | 60.6% | 0.5763% | 13.5% |  |
| 2020-08-27 | FLGT@2016-09-29 | FLGT | 0.01929 | -28.1% | -0.5417% | -12.7% |  |
| 2021-02-01 | FLGT@2016-09-29 | FLGT | 0.02178 | 24.8% | 0.5405% | 12.6% |  |
| 2015-04-30 | GLUU@2007-03-22 | GLUU | 0.01932 | 25.2% | 0.4867% | 11.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: 810% of the gross P&L (47% of the absolute contributions); top 10 names: 457%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.44% against 0.29%).
- Against the market: long side 0.40% a year (Sharpe 0.12), short side -0.11% (Sharpe -0.06; positive = its names lagged the market); long share 137%. Raw: long 3.61%, short -3.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -223% | -0.64% | -0.49 | 0.09 |
| mid | 15% | 0.04% | 0.03 | 0.10 |
| high | 308% | 0.89% | 0.74 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.303% | 105.1% | 286 |
| TSLA@2010-06-29 | TSLA | 0.237% | 82.0% | 714 |
| MARA@2014-07-28 | MARA | 0.234% | 81.1% | 223 |
| EXPI@2018-05-21 | EXPI | 0.214% | 74.0% | 264 |
| ASTM@2004-01-02 | VCEL | 0.184% | 63.8% | 334 |
| OSTK@2004-01-02 | OSTK | 0.139% | 48.3% | 576 |
| CENX@2004-01-02 | CENX | -0.136% | -47.1% | 428 |
| MRNA@2018-12-07 | MRNA | 0.135% | 46.9% | 286 |
| AMD@2004-01-02 | AMD | 0.117% | 40.6% | 641 |
| MDCA@2004-01-02 | MDCA | -0.109% | -37.6% | 265 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-29 | CARA@2014-01-31 | CARA | 0.02129 | -45.4% | -0.9674% | -33.6% |  |
| 2017-11-02 | KEM@2010-06-22 | KEM | 0.02215 | -35.6% | -0.7890% | -27.4% |  |
| 2020-08-19 | BMRN@2004-01-02 | BMRN | 0.01935 | -35.3% | -0.6828% | -23.7% |  |
| 2021-01-26 | OSTK@2004-01-02 | OSTK | 0.02190 | 28.2% | 0.6185% | 21.5% |  |
| 2017-12-06 | TROX@2012-06-18 | TROX | 0.02213 | -27.0% | -0.5982% | -20.8% |  |
| 2021-05-26 | OMI@2004-01-02 | OMI | 0.01638 | 36.2% | 0.5926% | 20.6% |  |
| 2020-08-27 | FLGT@2016-09-29 | FLGT | 0.02022 | -28.1% | -0.5677% | -19.7% |  |
| 2021-02-01 | FLGT@2016-09-29 | FLGT | 0.02187 | 24.8% | 0.5428% | 18.8% |  |
| 2015-04-30 | GLUU@2007-03-22 | GLUU | 0.02009 | 25.2% | 0.5060% | 17.6% |  |
| 2021-06-03 | WKHS@2016-01-07 | WKHS | 0.01713 | 28.2% | 0.4832% | 16.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | -0.09 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **90,960**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
