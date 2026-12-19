# r2_an78_sr_defended_drop__h42

As main, DECAY over 42 sessions.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.05 / -0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.09 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -73% / 22% / 84% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.59 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / -0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.29 | -0.31 |
| residual Sharpe after momentum and reversal | -0.05 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | -0.01 |
| rank IC x 100 | 0.03 | 0.07 |
| IC t-stat | 0.59 | 1.34 |
| P&L t-stat, gross, unsmoothed | -0.97 | -1.00 |
| Sharpe, gross, best-net half-life | 0.15 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **-0.05** | 0.28 | -0.00 | 0.27 |
| unsmoothed (h0) | -0.29 | -0.36 | 0.26 | -0.06 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.23 | -0.02 | 0.02 | 0.06 | 0.51 | -0.01 | 0.26 | 0.03 | -0.27 | -0.24 | -0.29 | -0.26 | 0.21 | 0.32 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | -0.29 | -3.75% | 2.11% | 16.8% |
| 2 | -0.64 | -0.27 | -2.88% | 1.41% | 11.2% |
| 5 | -0.63 | -0.30 | -2.53% | 1.08% | 8.6% |
| 10 | -0.55 | -0.24 | -1.93% | 0.83% | 6.6% |
| 20 | -0.38 | -0.10 | -1.17% | 0.62% | 4.9% |
| 40 | -0.21 | 0.06 | -0.56% | 0.47% | 3.7% |
| 60 | -0.12 | 0.15 | -0.29% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | 0.05 | 0.04 | 0.05 | 0.04 | 0.05 | 0.06 | 0.08 | 0.05 | 0.02 | 0.01 | 0.04 | 0.03 | 0.02 | -0.01 | -0.00 | 0.01 | 0.03 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -1.20 | -1.49 | -0.02 | -0.65 | -1.20 | -1.49 |
| 2013 | 0.14 | 0.35 | -0.04 | 0.28 | -0.45 | 0.35 | -0.04 |
| 2014 | -0.12 | 2.14 | 1.80 | 0.44 | 0.12 | 2.14 | 1.80 |
| 2015 | -0.13 | -0.64 | -0.90 | -1.59 | -2.13 | -0.64 | -0.90 |
| 2016 | -0.06 | -0.48 | -0.78 | -0.37 | -0.96 | -0.48 | -0.78 |
| 2017 | -0.05 | 1.00 | 0.72 | -0.42 | -0.95 | 1.00 | 0.72 |
| 2018 | -0.04 | 0.53 | 0.25 | -1.30 | -1.85 | 0.53 | 0.25 |
| 2019 | -0.04 | -0.31 | -0.55 | -1.53 | -2.09 | -0.31 | -0.55 |
| 2020 | 0.27 | -0.11 | -0.34 | -0.24 | -0.67 | -0.11 | -0.34 |
| 2021 | 0.24 | 0.72 | 0.49 | 1.06 | 0.59 | 0.72 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -73% of the gross P&L (22% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.21% against 0.36%).
- Against the market: long side 0.63% a year (Sharpe 0.31), short side -0.28% (Sharpe -0.15; positive = its names lagged the market); long share 179%. Raw: long 8.50%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.05% | 0.05 | 0.22 |
| mid | 117% | 0.42% | 0.31 | 0.33 |
| high | -31% | -0.11% | -0.06 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.158% | 43.8% | 270 |
| TSLA@2010-06-29 | TSLA | 0.144% | 40.1% | 2505 |
| SAGE@2014-07-18 | SAGE | 0.090% | 24.9% | 1081 |
| MFRM@2011-11-18 |  | -0.081% | -22.4% | 960 |
| ENDP@2004-01-02 | ENDP | -0.076% | -21.0% | 1865 |
| EPZM@2013-05-31 | EPZM | -0.073% | -20.3% | 885 |
| TWLO@2016-06-23 | TWLO | 0.072% | 19.9% | 1039 |
| DKS@2004-01-02 | DKS | -0.071% | -19.7% | 2513 |
| ZYNE@2015-08-05 | ZYNE | 0.070% | 19.4% | 336 |
| ETSY@2015-04-16 | ETSY | 0.070% | 19.4% | 1296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00795 | -92.8% | 0.7374% | 20.5% | yes |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.01492 | 49.0% | 0.7306% | 20.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00329 | 193.5% | 0.6366% | 17.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00555 | 114.4% | -0.6345% | -17.6% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.01058 | 52.5% | 0.5556% | 15.5% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00993 | -55.0% | 0.5464% | 15.2% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00923 | -51.9% | 0.4784% | 13.3% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00837 | 51.2% | -0.4289% | -11.9% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | 0.00693 | -60.6% | -0.4197% | -11.7% |  |
| 2021-11-02 | PTIE@2004-01-02 | SAVA | 0.01554 | 25.9% | 0.4031% | 11.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: 86% of the gross P&L (14% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -1.38% against -1.39%).
- Against the market: long side -0.12% a year (Sharpe -0.03), short side -1.27% (Sharpe -0.31; positive = its names lagged the market); long share 9%. Raw: long 7.75%, short -9.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | -0.63% | -0.27 | 0.20 |
| mid | 24% | -0.33% | -0.11 | 0.33 |
| high | 31% | -0.43% | -0.12 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.658% | -47.4% | 99 |
| PBYI@2012-10-19 | PBYI | -0.353% | 25.4% | 379 |
| VRX@2004-01-02 | BHC | -0.280% | 20.2% | 329 |
| FSLR@2006-11-17 | FSLR | 0.251% | -18.1% | 558 |
| ENPH@2012-03-30 | ENPH | 0.213% | -15.4% | 228 |
| OCN@2004-01-02 | OCN | 0.184% | -13.3% | 232 |
| LBIO@2015-02-26 | IOVA | -0.179% | 12.9% | 126 |
| PCG@2004-01-02 | PCG | -0.168% | 12.1% | 371 |
| MDV@2006-03-15 | MDVN | 0.167% | -12.0% | 168 |
| GMED@2012-08-03 | GMED | -0.154% | 11.1% | 168 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.05045 | -92.8% | 4.6797% | -33.7% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01130 | 295.4% | -3.3371% | 24.1% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.05099 | 51.2% | -2.6130% | 18.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.04203 | -51.9% | 2.1791% | -15.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.02555 | 74.6% | -1.9061% | 13.7% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | -0.04492 | -37.2% | 1.6716% | -12.1% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.02753 | -55.7% | -1.5337% | 11.1% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.03910 | 35.7% | -1.3961% | 10.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.02295 | -55.0% | 1.2622% | -9.1% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.02818 | -40.7% | 1.1458% | -8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.07 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **94,019**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
