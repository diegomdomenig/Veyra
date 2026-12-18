# r2_fs88_line_item_withdrawal__raw

As the main score, tag switches kept (the catalogue's 'item absent' as extracted).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.16** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.19 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.10 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -894% / 26% / -90% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0027 / -0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / 0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | -0.05 |
| residual Sharpe after momentum and reversal | 0.19 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.16 |
| rank IC x 100 | 0.19 | -0.14 |
| IC t-stat | 1.21 | -0.97 |
| P&L t-stat, gross, unsmoothed | -0.10 | -0.18 |
| Sharpe, gross, best-net half-life | 0.16 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.16 | **0.19** | 0.03 | -0.04 | 0.01 |
| unsmoothed (h0) | -0.03 | -0.01 | 0.04 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.00 | 0.03 | 0.01 | -0.07 | -0.02 | 0.08 | 0.09 | 0.08 | 0.05 | -0.03 | -0.08 | -0.09 | -0.03 | 0.05 | 0.04 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | -0.03 | -0.86% | 0.55% | 4.4% |
| 2 | -0.35 | -0.04 | -0.78% | 0.44% | 3.5% |
| 5 | -0.34 | -0.05 | -0.75% | 0.39% | 3.1% |
| 10 | -0.34 | -0.06 | -0.72% | 0.35% | 2.8% |
| 20 | -0.28 | -0.00 | -0.57% | 0.32% | 2.6% |
| 40 | -0.18 | 0.10 | -0.34% | 0.30% | 2.3% |
| 60 | -0.13 | 0.16 | -0.24% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.21 | 0.21 | 0.19 | 0.21 | 0.22 | 0.23 | 0.24 | 0.21 | 0.21 | 0.20 | 0.22 | 0.24 | 0.22 | 0.23 | 0.20 | 0.17 | 0.14 | 0.16 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 0.84 | 0.66 | 0.36 | 0.11 | 0.84 | 0.66 |
| 2013 | 0.61 | 0.80 | 0.54 | 1.15 | 0.72 | 0.80 | 0.54 |
| 2014 | 0.49 | -0.75 | -1.04 | -0.28 | -0.71 | -0.75 | -1.04 |
| 2015 | -0.55 | 1.37 | 1.06 | 0.75 | 0.42 | 1.37 | 1.06 |
| 2016 | -0.55 | -0.64 | -0.91 | -0.46 | -0.77 | -0.64 | -0.91 |
| 2017 | 0.62 | 0.08 | -0.22 | -0.44 | -0.82 | 0.08 | -0.22 |
| 2018 | 0.53 | 0.33 | -0.01 | -0.45 | -0.80 | 0.33 | -0.01 |
| 2019 | 0.46 | 0.07 | -0.28 | 0.38 | -0.04 | 0.07 | -0.28 |
| 2020 | 0.67 | -0.01 | -0.32 | -1.32 | -1.67 | -0.01 | -0.32 |
| 2021 | -0.28 | -0.49 | -0.81 | 0.32 | -0.04 | -0.49 | -0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.16

- Top 1% of name-days: -894% of the gross P&L (26% of the absolute contributions); top 10 names: -90%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.18% against 0.28%).
- Against the market: long side 0.11% a year (Sharpe 0.10), short side 0.18% (Sharpe 0.09; positive = its names lagged the market); long share 38%. Raw: long 7.69%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.16% | 0.14 | 0.26 |
| mid | 28% | 0.08% | 0.06 | 0.30 |
| high | 15% | 0.04% | 0.04 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.163% | -57.2% | 2415 |
| YHOO@2004-01-02 | AABA | -0.149% | -52.4% | 1325 |
| AKS@2004-01-02 | AKS | 0.140% | 49.2% | 779 |
| BIIB@2004-01-02 | BIIB | -0.108% | -37.9% | 2415 |
| WFR@2004-01-02 | SUNE | 0.107% | 37.5% | 671 |
| UNXLD@2010-12-10 | UNXL | 0.107% | 37.5% | 423 |
| GOOG@2004-08-19 | GOOG | -0.103% | -36.1% | 881 |
| OMI@2004-01-02 | OMI | -0.087% | -30.7% | 2265 |
| CRR@2004-01-02 | CRR | -0.081% | -28.5% | 1619 |
| NTN@2004-01-02 | BTX | 0.080% | 28.1% | 127 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-11 | AKS@2004-01-02 | AKS | -0.03953 | -14.0% | 0.5521% | 19.4% |  |
| 2012-08-03 | ITT@2004-01-02 | ITT | -0.03812 | 11.5% | -0.4382% | -15.4% |  |
| 2012-06-27 | AKS@2004-01-02 | AKS | -0.04020 | 10.5% | -0.4213% | -14.8% |  |
| 2012-11-13 | AKS@2004-01-02 | AKS | -0.02218 | -17.6% | 0.3900% | 13.7% |  |
| 2013-10-31 | CRR@2004-01-02 | CRR | -0.01284 | 28.3% | -0.3637% | -12.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00411 | -87.3% | 0.3589% | 12.6% | yes |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.00602 | 59.3% | -0.3572% | -12.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00357 | 98.0% | -0.3501% | -12.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00395 | 81.4% | -0.3216% | -11.3% |  |
| 2013-01-31 | CBT@2004-01-02 | CBT | -0.02480 | -12.9% | 0.3193% | 11.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 7032% of the gross P&L (33% of the absolute contributions); top 10 names: 1051%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.11% against -0.06%).
- Against the market: long side 0.35% a year (Sharpe 0.30), short side -0.40% (Sharpe -0.17; positive = its names lagged the market); long share -825%. Raw: long 8.08%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 326% | -0.21% | -0.14 | 0.26 |
| mid | -182% | 0.12% | 0.08 | 0.31 |
| high | -44% | 0.03% | 0.02 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BIIB@2004-01-02 | BIIB | -0.172% | 266.8% | 2408 |
| WFR@2004-01-02 | SUNE | 0.161% | -250.0% | 671 |
| EXBD@2004-01-02 |  | -0.119% | 184.5% | 1231 |
| SGMS@2004-01-02 | SGMS | -0.118% | 183.4% | 2408 |
| GOOG@2004-08-19 | GOOG | -0.111% | 172.5% | 874 |
| MRO@2004-01-02 | MRO | -0.109% | 168.9% | 2345 |
| FMI@2013-09-25 |  | -0.108% | 167.0% | 862 |
| INSP@2004-01-02 | BCOR | -0.102% | 158.1% | 2408 |
| NTN@2004-01-02 | BTX | 0.092% | -142.8% | 127 |
| CRS@2004-01-02 | CRS | -0.092% | 142.4% | 2408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01225 | -87.3% | 1.0701% | -165.8% | yes |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00944 | 80.4% | -0.7585% | 117.6% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | -0.01171 | -64.7% | 0.7572% | -117.4% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01221 | 45.6% | -0.5571% | 86.3% |  |
| 2012-06-11 | AKS@2004-01-02 | AKS | -0.03954 | -14.0% | 0.5522% | -85.6% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.01236 | 41.7% | -0.5157% | 79.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00519 | 98.0% | -0.5084% | 78.8% |  |
| 2013-01-31 | CBT@2004-01-02 | CBT | -0.03542 | -12.9% | 0.4559% | -70.7% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.01202 | 37.7% | -0.4526% | 70.1% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | -0.00725 | 62.4% | -0.4524% | 70.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.16 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **48,106**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
