# r2_fq16_loss_firm_rd_driven__x28

Main score without SIC 28 (chemicals and drugs): is it only drug developers?.

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.00 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.02 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 13% / 35% |
| rank IC (1 session ahead), mean | 0.0063 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.74 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0074 / 4.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.82 |
| Sharpe, net, traded one session later | 0.83 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 3.82% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.63% / 0.87% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.79 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.82 | 0.64 |
| residual Sharpe after momentum and reversal | 1.00 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.86 |
| rank IC x 100 | 0.63 | 0.96 |
| IC t-stat | 3.74 | 4.59 |
| P&L t-stat, gross, unsmoothed | 2.48 | 1.88 |
| Sharpe, gross, best-net half-life | 0.97 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.82 | 0.67 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.97 | **1.00** | 0.14 | -0.10 | 0.03 |
| unsmoothed (h0) | 0.82 | 0.83 | 0.14 | -0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.15 | -0.06 | 0.04 | 0.01 | -0.08 | 0.11 | 0.10 | 0.10 | 0.10 | -0.11 | -0.13 | 0.04 | -0.11 | 0.09 | 0.08 | 0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.65 | 0.82 | 3.26% | 0.62% | 4.9% |
| 2 | 0.69 | 0.85 | 3.47% | 0.54% | 4.3% |
| 5 | 0.71 | 0.86 | 3.53% | 0.51% | 4.1% |
| 10 | 0.70 | 0.85 | 3.46% | 0.50% | 3.9% |
| 20 | 0.67 | 0.82 | 3.26% | 0.49% | 3.9% |
| 40 | 0.78 | 0.93 | 3.70% | 0.47% | 3.7% |
| 60 | 0.82 | 0.97 | 3.82% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.63 | 0.64 | 0.68 | 0.68 | 0.68 | 0.68 | 0.68 | 0.65 | 0.65 | 0.66 | 0.66 | 0.64 | 0.63 | 0.60 | 0.62 | 0.62 | 0.62 | 0.61 | 0.63 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 1.22 | 1.06 | 0.86 | 0.69 | 1.22 | 1.06 |
| 2013 | -0.19 | -0.24 | -0.40 | -0.36 | -0.55 | -0.24 | -0.40 |
| 2014 | 1.54 | 1.12 | 0.97 | 1.27 | 1.10 | 1.12 | 0.97 |
| 2015 | 0.59 | 1.61 | 1.44 | 1.51 | 1.33 | 1.61 | 1.44 |
| 2016 | 0.10 | 0.48 | 0.30 | 0.67 | 0.49 | 0.48 | 0.30 |
| 2017 | -0.12 | -1.05 | -1.18 | -0.85 | -0.99 | -1.05 | -1.18 |
| 2018 | 1.16 | 2.19 | 2.05 | 1.87 | 1.72 | 2.19 | 2.05 |
| 2019 | 0.42 | 0.92 | 0.75 | 0.51 | 0.32 | 0.92 | 0.75 |
| 2020 | 0.80 | 1.54 | 1.39 | 1.06 | 0.88 | 1.54 | 1.39 |
| 2021 | 2.03 | 1.82 | 1.66 | 1.74 | 1.55 | 1.82 | 1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.97

- Top 1% of name-days: 36% of the gross P&L (13% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 4.49% against 4.53%).
- Against the market: long side 3.63% a year (Sharpe 0.69), short side 0.87% (Sharpe 0.16; positive = its names lagged the market); long share 81%. Raw: long 11.48%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.61% | 0.53 | 0.40 |
| mid | 37% | 1.66% | 0.57 | 0.33 |
| high | 28% | 1.26% | 0.51 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRM@2004-06-23 | CRM | 0.401% | 8.9% | 1283 |
| DYAX@2004-01-02 |  | 0.293% | 6.5% | 544 |
| FLGT@2016-09-29 | FLGT | 0.291% | 6.4% | 208 |
| EXAS@2004-01-02 | EXAS | -0.291% | -6.4% | 2354 |
| STRP@2013-08-01 |  | -0.244% | -5.4% | 557 |
| DNDN@2004-01-02 | DNDN | 0.234% | 5.2% | 207 |
| RNG@2013-09-27 | RNG | 0.230% | 5.1% | 1616 |
| SQ@2015-11-19 | SQ | 0.226% | 5.0% | 1171 |
| AVAN@2008-04-07 | CLDX | 0.220% | 4.9% | 921 |
| ROKU@2017-09-28 | ROKU | 0.218% | 4.8% | 775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.01567 | 168.1% | -2.6342% | -5.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01334 | -92.8% | 1.2374% | 2.7% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00792 | 151.2% | -1.1972% | -2.6% |  |
| 2012-07-10 | MAKO@2008-02-14 | MAKO | -0.02099 | -43.1% | 0.9039% | 2.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00957 | 92.8% | 0.8873% | 2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00999 | 87.7% | -0.8760% | -1.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00996 | 86.9% | -0.8650% | -1.9% |  |
| 2015-04-01 | DYAX@2004-01-02 | DYAX | 0.01527 | 53.7% | 0.8197% | 1.8% |  |
| 2012-02-24 | OEH@2004-01-02 | OEH | 0.06528 | 12.5% | 0.8188% | 1.8% |  |
| 2012-02-24 | CRM@2004-06-23 | CRM | 0.08450 | 9.0% | 0.7612% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: 13% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 4.15% against 4.13%).
- Against the market: long side 3.45% a year (Sharpe 0.63), short side 0.66% (Sharpe 0.11; positive = its names lagged the market); long share 84%. Raw: long 11.30%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.97% | 0.58 | 0.41 |
| mid | 24% | 0.98% | 0.31 | 0.33 |
| high | 29% | 1.18% | 0.44 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRM@2004-06-23 | CRM | 0.387% | 9.4% | 1043 |
| DYAX@2004-01-02 |  | 0.337% | 8.2% | 544 |
| STRP@2013-08-01 |  | -0.326% | -7.9% | 557 |
| EXAS@2004-01-02 | EXAS | -0.318% | -7.7% | 2232 |
| RNG@2013-09-27 | RNG | 0.246% | 6.0% | 1616 |
| DNDN@2004-01-02 | DNDN | 0.234% | 5.7% | 207 |
| MGG@2004-01-02 | MGM | -0.210% | -5.1% | 203 |
| ROKU@2017-09-28 | ROKU | 0.205% | 5.0% | 655 |
| ARRY@2004-01-02 |  | 0.202% | 4.9% | 976 |
| OKTA@2017-04-07 | OKTA | -0.199% | -4.8% | 946 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.01556 | 168.1% | -2.6151% | -6.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.01074 | 151.2% | -1.6239% | -3.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01531 | -92.8% | 1.4203% | 3.4% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01112 | 92.8% | 1.0311% | 2.5% |  |
| 2012-02-27 | DNDN@2004-01-02 | DNDN | -0.05012 | -20.5% | 1.0288% | 2.5% |  |
| 2015-04-01 | DYAX@2004-01-02 | DYAX | 0.01901 | 53.7% | 1.0204% | 2.5% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.01075 | 86.9% | -0.9338% | -2.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01062 | 87.7% | -0.9314% | -2.3% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.01783 | 51.7% | 0.9214% | 2.2% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01516 | -55.0% | 0.8337% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.89 | 0.40 | 1.07 |

## Trials

Trials in this window, every evaluation counted: **51,494**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
