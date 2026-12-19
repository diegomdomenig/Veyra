# r2_nw71_busy_day_distraction__sign

As main with x = sign(z[k]) B[k] (direction only).

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.30 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -81% / 20% / -12% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.47 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / 0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.16 |
| best-gross half-life | 40 | 2 |
| Sharpe, gross, unsmoothed | 0.11 | 0.14 |
| residual Sharpe after momentum and reversal | 0.35 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.09 |
| rank IC x 100 | 0.07 | 0.07 |
| IC t-stat | 1.47 | 1.48 |
| P&L t-stat, gross, unsmoothed | 0.33 | 0.41 |
| Sharpe, gross, best-net half-life | 0.35 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.36 | **0.35** | 0.11 | -0.05 | 0.10 |
| unsmoothed (h0) | 0.11 | 0.35 | 0.02 | -0.32 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.15 | -0.07 | 0.11 | -0.05 | -0.05 | 0.30 | 0.07 | 0.12 | 0.13 | -0.13 | -0.11 | -0.03 | -0.02 | 0.07 | 0.13 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.47 | 0.11 | -5.74% | 5.90% | 46.8% |
| 2 | -0.91 | 0.21 | -2.85% | 3.26% | 25.9% |
| 5 | -0.77 | 0.16 | -1.98% | 2.14% | 17.0% |
| 10 | -0.64 | 0.15 | -1.38% | 1.44% | 11.5% |
| 20 | -0.42 | 0.23 | -0.78% | 0.95% | 7.6% |
| 40 | -0.19 | 0.36 | -0.31% | 0.67% | 5.3% |
| 60 | -0.14 | 0.35 | -0.23% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.06 | 0.03 | 0.04 | 0.06 | 0.07 | 0.05 | 0.03 | -0.01 | 0.04 | 0.00 | 0.02 | 0.03 | 0.06 | 0.06 | 0.06 | -0.01 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -0.27 | -0.91 | -0.03 | -1.96 | -0.08 | -0.65 |
| 2013 | 0.20 | 0.59 | -0.08 | 0.08 | -2.14 | 0.56 | -0.04 |
| 2014 | -0.18 | 0.40 | -0.27 | -0.34 | -2.58 | 0.42 | -0.19 |
| 2015 | 0.18 | 0.40 | -0.20 | 0.67 | -1.11 | 0.33 | -0.20 |
| 2016 | -0.06 | 0.70 | 0.14 | -0.70 | -2.30 | 0.93 | 0.42 |
| 2017 | -0.02 | 0.75 | 0.16 | 1.03 | -0.76 | 1.10 | 0.58 |
| 2018 | 0.01 | 1.17 | 0.62 | -1.32 | -3.02 | 1.22 | 0.72 |
| 2019 | 0.09 | -0.63 | -1.14 | 0.24 | -1.12 | -0.68 | -1.14 |
| 2020 | 0.23 | -0.16 | -0.59 | 0.24 | -0.77 | -0.52 | -0.93 |
| 2021 | 0.15 | 0.87 | 0.40 | 0.92 | -0.53 | 0.70 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.36

- Top 1% of name-days: -81% of the gross P&L (20% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.49% against 0.60%).
- Against the market: long side -0.08% a year (Sharpe -0.05), short side 0.68% (Sharpe 0.41; positive = its names lagged the market); long share -13%. Raw: long 7.80%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 0.56% | 0.58 | 0.25 |
| mid | 39% | 0.23% | 0.22 | 0.32 |
| high | -32% | -0.19% | -0.19 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.084% | 13.9% | 2517 |
| MNK@2013-07-01 | MNK | 0.074% | 12.3% | 1257 |
| CMTL@2004-01-02 | CMTL | -0.068% | -11.3% | 2517 |
| FCEL@2004-01-02 | FCEL | -0.064% | -10.7% | 271 |
| IMMU@2004-01-02 |  | 0.064% | 10.6% | 926 |
| PBYI@2012-10-19 | PBYI | -0.057% | -9.4% | 1847 |
| AVRO@2018-06-21 | AVRO | -0.056% | -9.3% | 336 |
| TLRY@2018-07-19 | TLRY | -0.052% | -8.6% | 582 |
| CCw@2015-06-19 | CC | 0.052% | 8.6% | 1358 |
| DVAX@2004-02-19 | DVAX | -0.050% | -8.3% | 1008 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00428 | 101.1% | -0.4326% | -7.2% |  |
| 2016-11-03 | ERII@2008-07-02 | ERII | -0.01740 | -22.6% | 0.3925% | 6.5% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | 0.01316 | 27.4% | 0.3604% | 6.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00112 | 295.4% | -0.3306% | -5.5% |  |
| 2020-08-11 | ARCT@2017-11-16 | ARCT | -0.01982 | -16.4% | 0.3250% | 5.4% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00584 | -48.4% | -0.2827% | -4.7% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00430 | 64.4% | 0.2770% | 4.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00222 | 121.7% | 0.2696% | 4.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00349 | -75.9% | 0.2646% | 4.4% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00363 | -72.0% | 0.2616% | 4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -433% of the gross P&L (13% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.24% against 0.41%).
- Against the market: long side -0.59% a year (Sharpe -0.18), short side 1.02% (Sharpe 0.30; positive = its names lagged the market); long share -141%. Raw: long 7.28%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 340% | 1.40% | 0.64 | 0.22 |
| mid | 119% | 0.49% | 0.19 | 0.29 |
| high | -359% | -1.48% | -0.61 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.245% | 59.4% | 106 |
| RVNC@2014-02-06 | RVNC | -0.185% | -44.8% | 231 |
| MRNA@2018-12-07 | MRNA | 0.166% | 40.1% | 370 |
| AVII@2004-01-02 | SRPT | -0.165% | -39.9% | 649 |
| AERI@2013-10-25 | AERI | 0.159% | 38.5% | 316 |
| TSLA@2010-06-29 | TSLA | 0.158% | 38.2% | 1417 |
| ITEK@2015-02-18 | RCKT | 0.152% | 36.8% | 112 |
| FSLR@2006-11-17 | FSLR | -0.145% | -35.1% | 379 |
| FCAU@2014-10-13 | STLA | -0.138% | -33.4% | 403 |
| BIIB@2004-01-02 | BIIB | -0.137% | -33.1% | 765 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02448 | 57.0% | 1.3954% | 33.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.01252 | 83.4% | 1.0440% | 25.3% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.01555 | 67.1% | 1.0437% | 25.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00838 | 121.7% | 1.0195% | 24.7% |  |
| 2012-09-24 | QSC@2004-01-02 | QCOR | 0.02577 | -36.7% | -0.9451% | -22.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.01362 | 68.1% | 0.9269% | 22.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01187 | 77.5% | -0.9207% | -22.3% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.01537 | 57.0% | -0.8758% | -21.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00820 | 99.8% | 0.8185% | 19.8% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.01531 | -50.7% | -0.7762% | -18.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.06 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **81,251**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
