# r2_an57_bk_skill_rc__ctrl_muted_eq

Control: muted's events unweighted (x = a, sign(x) * z1530[k] < 0.66), DECAY 21.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.71 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.96 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 20% / 32% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.33 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 3.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.99% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.86% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.77 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.66 | 0.67 |
| residual Sharpe after momentum and reversal | 0.71 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.86 |
| rank IC x 100 | 0.10 | 0.11 |
| IC t-stat | 2.33 | 2.25 |
| P&L t-stat, gross, unsmoothed | 2.37 | 2.52 |
| Sharpe, gross, best-net half-life | 0.89 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.89 | **0.71** | 0.06 | 0.10 | 0.05 |
| unsmoothed (h0) | 0.66 | 0.51 | 0.06 | 0.19 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.23 | 0.09 | 0.02 | 0.02 | 0.03 | 0.15 | -0.23 | 0.02 | -0.12 | -0.11 | 0.02 | -0.05 | 0.04 | 0.05 | 0.18 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.66 | -1.03% | 3.36% | 26.7% |
| 2 | -0.08 | 0.59 | -0.27% | 2.09% | 16.6% |
| 5 | 0.15 | 0.72 | 0.46% | 1.52% | 12.0% |
| 10 | 0.29 | 0.80 | 0.79% | 1.10% | 8.8% |
| 20 | 0.42 | 0.87 | 0.97% | 0.78% | 6.2% |
| 40 | 0.49 | 0.89 | 1.00% | 0.56% | 4.5% |
| 60 | 0.51 | 0.89 | 0.99% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.08 | 0.07 | 0.06 | 0.07 | 0.09 | 0.10 | 0.09 | 0.08 | 0.06 | 0.08 | 0.10 | 0.10 | 0.11 | 0.08 | 0.11 | 0.09 | 0.09 | 0.09 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.27 | 0.89 | 0.48 | -0.62 | 1.27 | 0.89 |
| 2013 | 0.26 | 1.24 | 0.74 | 1.97 | 0.70 | 1.24 | 0.74 |
| 2014 | 0.10 | 0.81 | 0.42 | -0.38 | -1.42 | 0.81 | 0.42 |
| 2015 | 0.08 | 0.79 | 0.36 | 0.69 | -0.32 | 0.79 | 0.36 |
| 2016 | -0.00 | -0.86 | -1.32 | -0.00 | -0.88 | -0.86 | -1.32 |
| 2017 | 0.21 | 1.13 | 0.69 | 1.95 | 0.97 | 1.13 | 0.69 |
| 2018 | 0.29 | 0.86 | 0.46 | 0.93 | -0.13 | 0.86 | 0.46 |
| 2019 | 0.00 | 1.84 | 1.40 | 0.01 | -1.03 | 1.84 | 1.40 |
| 2020 | -0.01 | -0.33 | -0.61 | 0.37 | -0.26 | -0.33 | -0.61 |
| 2021 | 0.05 | 2.70 | 2.38 | 1.01 | 0.25 | 2.70 | 2.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.89

- Top 1% of name-days: 27% of the gross P&L (20% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.82% against 1.73%).
- Against the market: long side 0.80% a year (Sharpe 0.45), short side 0.86% (Sharpe 0.49; positive = its names lagged the market); long share 48%. Raw: long 8.67%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.27% | 0.37 | 0.13 |
| mid | 56% | 0.96% | 0.91 | 0.30 |
| high | 29% | 0.49% | 0.35 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.115% | 6.7% | 2517 |
| AMD@2004-01-02 | AMD | 0.089% | 5.2% | 1532 |
| ESPR@2013-06-26 | ESPR | 0.087% | 5.1% | 1750 |
| TNDM@2013-11-14 | TNDM | 0.085% | 4.9% | 903 |
| SPWRA@2008-09-30 | SPWR | 0.085% | 4.9% | 2331 |
| WLL@2004-01-02 | WLL | 0.084% | 4.9% | 1971 |
| SM@2004-01-02 | SM | -0.081% | -4.7% | 2191 |
| ACHN@2006-10-26 | ACHN | 0.081% | 4.7% | 936 |
| TLRY@2018-07-19 | TLRY | 0.076% | 4.4% | 410 |
| ENPH@2012-03-30 | ENPH | -0.069% | -4.0% | 712 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00563 | 85.8% | -0.4835% | -2.8% |  |
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.02030 | -23.7% | -0.4802% | -2.8% |  |
| 2018-08-07 | ASTM@2004-01-02 | VCEL | 0.01663 | 25.0% | 0.4157% | 2.4% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00668 | 52.5% | -0.3506% | -2.0% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00564 | -53.9% | -0.3038% | -1.8% |  |
| 2021-06-02 | DPHC@2019-04-17 | RIDE | -0.01476 | 19.7% | -0.2915% | -1.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00298 | 96.0% | 0.2863% | 1.7% |  |
| 2014-09-29 | ATHL@2013-08-02 | ATHL | 0.01130 | 24.8% | 0.2802% | 1.6% |  |
| 2012-05-08 | FOSL@2004-01-02 | FOSL | -0.00687 | -37.6% | 0.2580% | 1.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00233 | 97.6% | -0.2275% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: 4% of the gross P&L (13% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.79% against 2.58%).
- Against the market: long side 1.53% a year (Sharpe 0.48), short side 1.04% (Sharpe 0.32; positive = its names lagged the market); long share 60%. Raw: long 9.41%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.96% | 0.62 | 0.10 |
| mid | 51% | 1.31% | 0.59 | 0.27 |
| high | 12% | 0.31% | 0.11 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.297% | -11.5% | 603 |
| RIMM@2004-01-02 | BB | 0.168% | 6.5% | 403 |
| FSLR@2006-11-17 | FSLR | 0.145% | 5.6% | 580 |
| EOG@2004-01-02 | EOG | 0.137% | 5.3% | 883 |
| TRGP@2010-12-07 | TRGP | 0.134% | 5.2% | 428 |
| HP@2004-01-02 | HP | -0.132% | -5.1% | 856 |
| SPR@2006-11-21 | SPR | 0.130% | 5.0% | 437 |
| VRX@2004-01-02 | BHC | 0.130% | 5.0% | 333 |
| RCL@2004-01-02 | RCL | 0.128% | 5.0% | 102 |
| MRO@2004-01-02 | MRO | 0.127% | 4.9% | 672 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01522 | -87.3% | 1.3288% | 5.2% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00750 | 130.4% | -0.9786% | -3.8% |  |
| 2017-09-07 | BCRX@2004-01-02 | BCRX | 0.04626 | 20.4% | 0.9420% | 3.7% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.01874 | 48.9% | -0.9171% | -3.6% |  |
| 2015-10-06 | PMCS@2004-01-02 | PMCS | 0.02708 | 33.2% | 0.8981% | 3.5% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.02482 | 35.4% | -0.8789% | -3.4% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.01577 | -53.9% | -0.8495% | -3.3% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01320 | -51.5% | 0.6794% | 2.6% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00856 | 76.6% | -0.6552% | -2.5% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.01394 | -46.1% | -0.6432% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.15 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **93,599**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
