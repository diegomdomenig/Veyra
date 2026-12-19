# r2_an34_pt_against_price__up_h21

As up (raise-after-fall leg, ungated z), DECAY 21.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.75 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.88 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 279% / 31% / 42% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.25 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0087 / -1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.26 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | 0.32 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.48% / -0.00% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 20% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.91 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.07 | 0.10 |
| residual Sharpe after momentum and reversal | 0.75 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.95 |
| rank IC x 100 | -0.13 | -0.08 |
| IC t-stat | -0.25 | -0.21 |
| P&L t-stat, gross, unsmoothed | 0.26 | 0.36 |
| Sharpe, gross, best-net half-life | 0.79 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.77 |
| best-net half-life | 40 | 40 |
| style R² | 0.07 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.79 | **0.75** | 0.04 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.07 | 0.03 | 0.03 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.13 | 0.03 | 0.02 | 0.05 | -0.03 | 0.06 | -0.06 | 0.13 | 0.02 | -0.14 | -0.10 | -0.11 | -0.09 | 0.11 | 0.07 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.07 | -0.47% | 0.55% | 4.4% |
| 2 | -0.04 | 0.17 | -0.09% | 0.38% | 3.0% |
| 5 | 0.14 | 0.33 | 0.27% | 0.32% | 2.5% |
| 10 | 0.34 | 0.53 | 0.64% | 0.28% | 2.3% |
| 20 | 0.55 | 0.72 | 1.01% | 0.24% | 1.9% |
| 40 | 0.61 | 0.79 | 1.15% | 0.23% | 1.8% |
| 60 | 0.51 | 0.69 | 1.00% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.10 | -0.10 | -0.00 | 0.20 | 0.05 | 0.31 | 0.45 | 0.31 | 0.22 | 0.08 | -0.07 | 0.03 | 0.39 | 0.39 | 0.62 | 0.56 | 0.06 | 0.36 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 1.86 | 1.68 | n/a | n/a | 1.86 | 1.68 |
| 2013 | -1.98 | 0.48 | 0.27 | 0.68 | 0.35 | 0.48 | 0.27 |
| 2014 | -1.08 | -0.61 | -0.86 | 0.83 | 0.07 | -0.61 | -0.86 |
| 2015 | nan | 1.33 | 1.21 | n/a | n/a | 1.33 | 1.21 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.72 | 0.53 | 0.27 | -1.14 | -1.51 | 0.53 | 0.27 |
| 2019 | 0.48 | 0.80 | 0.61 | -0.04 | -0.55 | 0.80 | 0.61 |
| 2020 | -0.67 | 1.67 | 1.46 | -0.01 | -0.46 | 1.67 | 1.46 |
| 2021 | 0.71 | 1.27 | 0.96 | 0.15 | -0.39 | 1.27 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.79

- Top 1% of name-days: 279% of the gross P&L (31% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.56% against 1.49%).
- Against the market: long side 1.48% a year (Sharpe 0.65), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 6.88%, short -5.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.35% | 0.29 | 0.10 |
| mid | 5% | 0.07% | 0.05 | 0.14 |
| high | 72% | 1.07% | 0.88 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.168% | 11.3% | 1038 |
| TRGP@2010-12-07 | TRGP | 0.118% | 7.9% | 1080 |
| CJES@2011-07-29 | CJES | -0.107% | -7.2% | 318 |
| CMG@2006-01-26 | CMG | 0.101% | 6.8% | 1080 |
| TASR@2004-01-02 | AXON | 0.088% | 5.9% | 1005 |
| RVLV@2019-06-07 | RVLV | 0.087% | 5.8% | 293 |
| FNKO@2017-11-02 | FNKO | -0.087% | -5.8% | 242 |
| MDV@2006-03-15 | MDVN | 0.085% | 5.7% | 393 |
| DCO@2004-01-02 | DCO | 0.084% | 5.7% | 453 |
| JBLU@2004-01-02 | JBLU | 0.082% | 5.5% | 1005 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-20 | STMP@2004-01-02 | STMP | 0.01639 | 65.5% | 1.0734% | 7.2% |  |
| 2019-09-27 | CNCE@2014-02-13 | CNCE | 0.02336 | -36.7% | -0.8567% | -5.8% |  |
| 2013-04-05 | RIGL@2004-01-02 | RIGL | 0.01599 | -40.2% | -0.6435% | -4.3% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00991 | 52.1% | 0.5167% | 3.5% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00800 | -61.3% | -0.4900% | -3.3% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00783 | 62.4% | 0.4880% | 3.3% |  |
| 2019-10-29 | PCG@2004-01-02 | PCG | 0.01473 | 32.4% | 0.4766% | 3.2% |  |
| 2020-02-06 | FNKO@2017-11-02 | FNKO | 0.01139 | -40.0% | -0.4557% | -3.1% |  |
| 2019-10-25 | PCG@2004-01-02 | PCG | 0.01483 | -30.6% | -0.4532% | -3.1% |  |
| 2019-10-10 | PCG@2004-01-02 | PCG | 0.01513 | -29.1% | -0.4397% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: 1719% of the gross P&L (42% of the absolute contributions); top 10 names: -330%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.24% against 0.14%).
- Against the market: long side 0.41% a year (Sharpe 0.17), short side -0.28% (Sharpe -0.21; positive = its names lagged the market); long share 327%. Raw: long 3.45%, short -3.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.09% | 0.07 | 0.04 |
| mid | 87% | 0.12% | 0.08 | 0.07 |
| high | -51% | -0.07% | -0.06 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WTW@2004-01-02 | WW | -0.132% | -96.9% | 506 |
| CNCE@2014-02-13 | CNCE | -0.126% | -92.9% | 162 |
| TSLA@2010-06-29 | TSLA | 0.114% | 83.9% | 506 |
| GPI@2004-01-02 | GPI | -0.110% | -81.1% | 506 |
| MNTA@2004-06-22 |  | 0.110% | 80.8% | 270 |
| RLGY@2012-10-11 | RLGY | -0.110% | -80.7% | 168 |
| MYOK@2015-10-29 |  | 0.103% | 75.5% | 246 |
| NCMI@2007-02-08 | NCMI | -0.102% | -75.2% | 122 |
| HOC@2004-01-02 | HFC | -0.098% | -72.4% | 506 |
| HAQ.U@2005-07-29 | ALT | -0.097% | -71.1% | 279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.01497 | 69.2% | 1.0351% | 76.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00986 | -89.9% | -0.8862% | -65.3% | yes |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.01771 | -48.2% | -0.8542% | -62.9% |  |
| 2019-09-27 | CNCE@2014-02-13 | CNCE | 0.02242 | -36.7% | -0.8222% | -60.5% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.01291 | 62.4% | 0.8053% | 59.3% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.01783 | -38.1% | -0.6785% | -50.0% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | 0.01140 | 58.6% | 0.6684% | 49.2% |  |
| 2021-03-09 | ACAD@2004-05-27 | ACAD | 0.01431 | -45.3% | -0.6488% | -47.8% |  |
| 2021-04-07 | FGEN@2014-11-14 | FGEN | 0.01504 | -43.0% | -0.6471% | -47.7% |  |
| 2013-03-20 | OMPI@2006-12-14 | OMPI | 0.02239 | 28.2% | 0.6314% | 46.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.22 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **92,395**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
