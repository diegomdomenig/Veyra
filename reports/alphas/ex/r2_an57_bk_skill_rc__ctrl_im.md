# r2_an57_bk_skill_rc__ctrl_im

Control: brokers ranked by their day-0 impact IM_rc (mean a * ar[k'] over their rating changes realised by k-1) in place of the skill, x = a * max(0, 2p - 1).

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.73 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.88 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 18% / 27% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.66 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 3.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 0.11% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.85 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.47 | 0.38 |
| residual Sharpe after momentum and reversal | 0.73 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.90 |
| rank IC x 100 | 0.18 | 0.25 |
| IC t-stat | 3.66 | 5.05 |
| P&L t-stat, gross, unsmoothed | 1.51 | 1.27 |
| Sharpe, gross, best-net half-life | 0.88 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.53 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.88 | **0.73** | 0.15 | 0.04 | 0.16 |
| unsmoothed (h0) | 0.47 | 0.44 | 0.10 | -0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.06 | 0.04 | 0.06 | 0.02 | -0.07 | 0.37 | -0.13 | 0.10 | 0.01 | -0.18 | -0.12 | -0.14 | -0.10 | 0.15 | 0.23 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.47 | -0.75% | 1.68% | 13.4% |
| 2 | -0.06 | 0.54 | -0.15% | 1.20% | 9.5% |
| 5 | 0.07 | 0.61 | 0.17% | 0.96% | 7.6% |
| 10 | 0.20 | 0.69 | 0.43% | 0.78% | 6.2% |
| 20 | 0.33 | 0.77 | 0.64% | 0.60% | 4.8% |
| 40 | 0.45 | 0.85 | 0.82% | 0.47% | 3.7% |
| 60 | 0.50 | 0.88 | 0.90% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.18 | 0.17 | 0.16 | 0.15 | 0.18 | 0.18 | 0.17 | 0.13 | 0.09 | 0.09 | 0.07 | 0.08 | 0.08 | 0.08 | 0.08 | 0.10 | 0.10 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.58 | 0.17 | 0.32 | -0.60 | 0.58 | 0.17 |
| 2013 | 0.37 | 1.48 | 1.01 | 1.65 | 0.66 | 1.48 | 1.01 |
| 2014 | 0.16 | 2.13 | 1.72 | 1.24 | 0.41 | 2.13 | 1.72 |
| 2015 | 0.22 | 1.27 | 0.85 | 2.37 | 1.49 | 1.27 | 0.85 |
| 2016 | 0.17 | -0.67 | -1.03 | -0.30 | -1.10 | -0.67 | -1.03 |
| 2017 | 0.08 | 0.77 | 0.35 | 0.77 | -0.09 | 0.77 | 0.35 |
| 2018 | 0.22 | 0.70 | 0.31 | -0.99 | -1.82 | 0.70 | 0.31 |
| 2019 | 0.07 | 0.88 | 0.48 | 0.89 | 0.18 | 0.88 | 0.48 |
| 2020 | 0.16 | -0.30 | -0.62 | -0.59 | -1.19 | -0.30 | -0.62 |
| 2021 | 0.30 | 2.57 | 2.26 | 0.28 | -0.31 | 2.57 | 2.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.88

- Top 1% of name-days: 19% of the gross P&L (18% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.54% against 1.57%).
- Against the market: long side 1.41% a year (Sharpe 1.03), short side 0.11% (Sharpe 0.08; positive = its names lagged the market); long share 93%. Raw: long 9.28%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.33% | 0.40 | 0.20 |
| mid | 37% | 0.59% | 0.60 | 0.33 |
| high | 42% | 0.65% | 0.54 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.157% | 10.0% | 464 |
| SOLR@2008-07-24 |  | 0.101% | 6.4% | 317 |
| TNDM@2013-11-14 | TNDM | 0.086% | 5.5% | 903 |
| AR@2013-10-10 | AR | 0.072% | 4.6% | 630 |
| AMD@2004-01-02 | AMD | 0.072% | 4.6% | 1532 |
| AVII@2004-01-02 | SRPT | -0.069% | -4.4% | 2195 |
| FB@2012-05-18 | FB | 0.068% | 4.3% | 2162 |
| APHA@2018-11-02 |  | -0.068% | -4.3% | 102 |
| PRTA@2012-12-21 | PRTA | 0.057% | 3.6% | 1035 |
| ENDP@2004-01-02 | ENDP | -0.054% | -3.4% | 1906 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00391 | -92.8% | 0.3628% | 2.3% | yes |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00488 | 62.5% | 0.3050% | 1.9% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00434 | 65.0% | -0.2817% | -1.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00244 | 112.4% | -0.2742% | -1.7% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.00853 | 29.6% | 0.2527% | 1.6% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.00438 | -57.4% | 0.2514% | 1.6% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00369 | 67.1% | 0.2478% | 1.6% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00343 | 71.9% | 0.2465% | 1.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00247 | 97.6% | -0.2414% | -1.5% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00430 | -55.0% | 0.2367% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: -81% of the gross P&L (14% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.21% against 1.18%).
- Against the market: long side 1.75% a year (Sharpe 0.94), short side -0.58% (Sharpe -0.29; positive = its names lagged the market); long share 150%. Raw: long 9.63%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.33% | 0.26 | 0.18 |
| mid | 65% | 0.77% | 0.51 | 0.32 |
| high | 7% | 0.08% | 0.05 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.143% | 12.1% | 219 |
| AMD@2004-01-02 | AMD | 0.109% | 9.2% | 808 |
| AMC@2013-12-18 | AMC | -0.102% | -8.7% | 499 |
| TLRY@2018-07-19 | TLRY | 0.079% | 6.7% | 244 |
| VRX@2004-01-02 | BHC | 0.075% | 6.3% | 859 |
| ALLO@2018-10-11 | ALLO | -0.068% | -5.7% | 190 |
| APA@2004-01-02 | APA | -0.067% | -5.7% | 1104 |
| MYGN@2004-01-02 | MYGN | -0.067% | -5.7% | 950 |
| RRC@2004-01-02 | RRC | -0.064% | -5.4% | 1326 |
| RIG@2004-01-02 | RIG | 0.062% | 5.3% | 1140 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00959 | -92.8% | 0.8898% | 7.5% | yes |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00685 | 83.4% | -0.5714% | -4.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00593 | 95.2% | -0.5651% | -4.8% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01028 | 54.5% | -0.5599% | -4.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00694 | 74.6% | -0.5179% | -4.4% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.01118 | -46.1% | -0.5157% | -4.4% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00652 | 70.0% | 0.4570% | 3.9% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00871 | 51.2% | -0.4466% | -3.8% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00766 | 55.3% | 0.4235% | 3.6% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00782 | 48.9% | -0.3827% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.23 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **93,543**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
