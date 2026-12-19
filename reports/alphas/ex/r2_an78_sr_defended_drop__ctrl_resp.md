# r2_an78_sr_defended_drop__ctrl_resp

Control: shocks with a defending or capitulating broker at +1 whatever the verdict, against every other universe name at 0.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.76 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.85 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 305% / 28% / 9% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.28% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.52 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.69 | 0.48 |
| residual Sharpe after momentum and reversal | 0.76 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.57 |
| rank IC x 100 | 0.27 | -0.07 |
| IC t-stat | 1.66 | -0.51 |
| P&L t-stat, gross, unsmoothed | 2.18 | 1.58 |
| Sharpe, gross, best-net half-life | 0.62 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.31 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.75 | **0.76** | -0.11 | 0.07 | 0.06 |
| unsmoothed (h0) | 0.69 | 0.64 | -0.09 | 0.11 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.05 | -0.31 | 0.04 | -0.01 | 0.04 | -0.47 | -0.02 | -0.10 | 0.00 | 0.20 | 0.20 | 0.25 | 0.19 | -0.14 | 0.31 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.69 | -0.32% | 1.77% | 14.0% |
| 2 | 0.07 | 0.75 | 0.17% | 1.31% | 10.4% |
| 5 | 0.09 | 0.71 | 0.20% | 1.06% | 8.4% |
| 10 | 0.16 | 0.70 | 0.31% | 0.82% | 6.5% |
| 20 | 0.17 | 0.62 | 0.33% | 0.61% | 4.8% |
| 40 | 0.07 | 0.46 | 0.13% | 0.46% | 3.7% |
| 60 | 0.05 | 0.40 | 0.10% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.27 | 0.27 | 0.24 | 0.23 | 0.19 | 0.15 | 0.10 | 0.12 | 0.15 | 0.12 | 0.12 | 0.09 | 0.06 | 0.02 | 0.05 | 0.09 | 0.03 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.49 | 1.61 | 0.85 | 1.01 | 0.10 | 1.01 | 0.50 |
| 2013 | 0.51 | -0.98 | -1.76 | -1.05 | -2.02 | -0.43 | -0.99 |
| 2014 | 0.80 | 1.86 | 1.20 | 2.17 | 1.37 | 0.77 | 0.30 |
| 2015 | 0.38 | -1.19 | -1.92 | -0.98 | -1.82 | -0.09 | -0.58 |
| 2016 | 0.19 | 0.69 | -0.14 | 0.88 | -0.12 | 1.50 | 0.98 |
| 2017 | -0.31 | -1.41 | -2.15 | -1.62 | -2.52 | -1.29 | -1.80 |
| 2018 | -0.86 | 2.75 | 1.89 | 3.13 | 2.08 | 1.55 | 1.04 |
| 2019 | -0.44 | 0.74 | 0.03 | 0.41 | -0.41 | 0.96 | 0.42 |
| 2020 | 0.70 | 1.01 | 0.52 | 1.07 | 0.48 | 1.04 | 0.71 |
| 2021 | 0.32 | 1.98 | 1.44 | 1.64 | 0.95 | 0.88 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.75

- Top 1% of name-days: 305% of the gross P&L (28% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.90% against 1.73%).
- Against the market: long side 1.18% a year (Sharpe 0.47), short side 0.55% (Sharpe 0.39; positive = its names lagged the market); long share 68%. Raw: long 8.82%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.11% | 0.08 | 0.25 |
| mid | 16% | 0.28% | 0.20 | 0.32 |
| high | 77% | 1.34% | 0.84 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| P@2011-06-15 |  | 0.117% | 6.7% | 1635 |
| SOLR@2008-07-24 |  | -0.111% | -6.4% | 506 |
| MSTR@2004-01-02 | MSTR | 0.097% | 5.6% | 2491 |
| VRX@2004-01-02 | BHC | -0.095% | -5.5% | 2491 |
| MWK@2019-06-12 | ATER | 0.084% | 4.8% | 169 |
| MRTX@2013-07-15 | MRTX | -0.078% | -4.5% | 1086 |
| ORCL@2004-01-02 | ORCL | 0.078% | 4.5% | 2491 |
| PCG@2004-01-02 | PCG | 0.075% | 4.3% | 2491 |
| GME@2004-01-02 | GME | -0.075% | -4.3% | 2285 |
| ARCT@2017-11-16 | ARCT | 0.073% | 4.2% | 357 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00934 | -92.8% | -0.8665% | -5.0% | yes |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.01426 | 40.2% | 0.5733% | 3.3% |  |
| 2015-01-13 | OCN@2004-01-02 | OCN | 0.01369 | -36.2% | -0.4954% | -2.9% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.00994 | -49.5% | -0.4916% | -2.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00656 | 74.6% | 0.4893% | 2.8% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.00919 | 51.2% | 0.4708% | 2.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00646 | 71.9% | 0.4649% | 2.7% |  |
| 2021-01-07 | ARCT@2017-11-16 | ARCT | 0.01277 | 35.6% | 0.4553% | 2.6% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | 0.01194 | 35.7% | 0.4262% | 2.5% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00729 | 58.5% | 0.4259% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 323% of the gross P&L (30% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.81% against 1.69%).
- Against the market: long side 1.14% a year (Sharpe 0.41), short side 0.56% (Sharpe 0.38; positive = its names lagged the market); long share 67%. Raw: long 8.65%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.15% | 0.10 | 0.25 |
| mid | 15% | 0.25% | 0.17 | 0.32 |
| high | 76% | 1.29% | 0.75 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| P@2011-06-15 |  | 0.125% | 7.4% | 1635 |
| PCG@2004-01-02 | PCG | 0.112% | 6.6% | 2485 |
| MSTR@2004-01-02 | MSTR | 0.107% | 6.3% | 2485 |
| VRX@2004-01-02 | BHC | -0.102% | -6.0% | 2485 |
| ARCT@2017-11-16 | ARCT | 0.099% | 5.8% | 355 |
| SOLR@2008-07-24 |  | -0.090% | -5.3% | 506 |
| ACIA@2016-05-13 |  | 0.086% | 5.1% | 955 |
| MRTX@2013-07-15 | MRTX | -0.082% | -4.9% | 1080 |
| ORCL@2004-01-02 | ORCL | 0.077% | 4.6% | 2485 |
| SIG@2004-11-16 | SIG | 0.076% | 4.5% | 2485 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-07 | ARCT@2017-11-16 | ARCT | 0.02437 | 35.6% | 0.8688% | 5.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00891 | -92.8% | -0.8261% | -4.9% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00922 | 74.6% | 0.6880% | 4.1% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.01589 | 40.2% | 0.6388% | 3.8% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.01218 | -49.5% | -0.6026% | -3.6% |  |
| 2015-01-13 | OCN@2004-01-02 | OCN | 0.01579 | -36.2% | -0.5711% | -3.4% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.01778 | 31.5% | 0.5593% | 3.3% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00766 | 71.9% | 0.5512% | 3.3% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | 0.01146 | 45.6% | 0.5230% | 3.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00556 | 87.0% | 0.4835% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.27 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **94,145**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
