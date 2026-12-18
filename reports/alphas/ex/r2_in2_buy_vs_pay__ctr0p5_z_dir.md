# r2_in2_buy_vs_pay__ctr0p5_z_dir

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, outside directors only, decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.49 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 293% / 22% / 100% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.56 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.61 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.34 |
| residual Sharpe after momentum and reversal | 0.57 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.60 |
| rank IC x 100 | 0.19 | 0.04 |
| IC t-stat | 1.56 | 0.33 |
| P&L t-stat, gross, unsmoothed | 0.89 | 1.00 |
| Sharpe, gross, best-net half-life | 0.49 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.57** | -0.11 | 0.03 | 0.08 |
| unsmoothed (h0) | 0.30 | 0.33 | -0.10 | 0.04 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.12 | -0.09 | -0.10 | 0.04 | -0.00 | -0.26 | -0.07 | -0.17 | -0.01 | 0.20 | 0.17 | 0.12 | 0.21 | -0.13 | 0.13 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.30 | -0.54% | 0.91% | 7.2% |
| 2 | -0.21 | 0.24 | -0.44% | 0.68% | 5.4% |
| 5 | -0.13 | 0.27 | -0.28% | 0.59% | 4.7% |
| 10 | -0.04 | 0.33 | -0.08% | 0.51% | 4.0% |
| 20 | 0.05 | 0.39 | 0.10% | 0.43% | 3.4% |
| 40 | 0.12 | 0.44 | 0.23% | 0.36% | 2.9% |
| 60 | 0.17 | 0.49 | 0.32% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.18 | 0.18 | 0.16 | 0.17 | 0.20 | 0.18 | 0.17 | 0.17 | 0.16 | 0.19 | 0.16 | 0.15 | 0.13 | 0.11 | 0.07 | 0.06 | 0.05 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 0.46 | 0.21 | -0.18 | -0.68 | 0.46 | 0.21 |
| 2013 | 0.19 | -1.10 | -1.45 | -0.69 | -1.37 | -1.10 | -1.45 |
| 2014 | 0.47 | 0.04 | -0.32 | -0.51 | -1.04 | 0.04 | -0.32 |
| 2015 | 0.16 | 0.19 | -0.11 | -0.68 | -1.21 | 0.19 | -0.11 |
| 2016 | -0.10 | 3.07 | 2.72 | 1.63 | 1.08 | 3.07 | 2.72 |
| 2017 | 0.39 | -0.01 | -0.36 | 0.79 | 0.15 | -0.01 | -0.36 |
| 2018 | -0.07 | -0.77 | -1.16 | 0.00 | -0.65 | -0.77 | -1.16 |
| 2019 | 0.08 | 2.63 | 2.33 | 2.56 | 1.96 | 2.63 | 2.33 |
| 2020 | 0.42 | 0.72 | 0.44 | 0.43 | -0.06 | 0.72 | 0.44 |
| 2021 | 0.05 | -0.71 | -1.03 | -0.19 | -0.74 | -0.71 | -1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: 293% of the gross P&L (22% of the absolute contributions); top 10 names: 100%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.83% against 0.90%).
- Against the market: long side 0.86% a year (Sharpe 0.40), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 8.75%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.51% | 0.45 | 0.32 |
| mid | 38% | 0.34% | 0.28 | 0.32 |
| high | 6% | 0.05% | 0.06 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.164% | 18.2% | 336 |
| AVII@2004-01-02 | SRPT | 0.146% | 16.2% | 2328 |
| CD@2004-01-02 | CAR | 0.124% | 13.7% | 2517 |
| UPWK@2018-10-03 | UPWK | 0.114% | 12.7% | 568 |
| ITCI@2014-01-31 | ITCI | 0.113% | 12.5% | 1595 |
| MDCO@2004-01-02 |  | 0.089% | 9.9% | 2034 |
| TDG@2006-03-15 | TDG | 0.089% | 9.9% | 2517 |
| GME@2004-01-02 | GME | -0.085% | -9.4% | 2285 |
| FFIN@2004-01-02 | FFIN | 0.081% | 9.0% | 2517 |
| GMCR@2004-01-02 |  | 0.071% | 7.8% | 1068 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00743 | 199.7% | 1.4832% | 16.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00495 | 193.5% | 0.9585% | 10.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00684 | -81.2% | -0.5555% | -6.2% | yes |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00773 | 48.3% | 0.3733% | 4.1% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00707 | -49.8% | -0.3518% | -3.9% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00702 | 47.8% | -0.3356% | -3.7% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00656 | -50.5% | -0.3311% | -3.7% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00691 | 45.9% | 0.3173% | 3.5% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00437 | 71.9% | 0.3146% | 3.5% |  |
| 2020-11-05 | UPWK@2018-10-03 | UPWK | 0.00653 | 43.6% | 0.2844% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 495% of the gross P&L (30% of the absolute contributions); top 10 names: 99%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.74% against 0.62%).
- Against the market: long side 0.52% a year (Sharpe 0.20), short side 0.08% (Sharpe 0.05; positive = its names lagged the market); long share 87%. Raw: long 8.40%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 129% | 0.79% | 0.65 | 0.31 |
| mid | -26% | -0.16% | -0.11 | 0.31 |
| high | -3% | -0.02% | -0.01 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.122% | 19.8% | 525 |
| KOD@2018-10-04 | KOD | 0.115% | 18.8% | 504 |
| MDCO@2004-01-02 |  | 0.108% | 17.5% | 2034 |
| AXK@2004-01-02 | AXDX | 0.106% | 17.3% | 1302 |
| REXX@2007-07-25 | REXX | -0.106% | -17.2% | 839 |
| GTHX@2017-05-17 | GTHX | 0.090% | 14.6% | 861 |
| SGEN@2004-01-02 | SGEN | 0.088% | 14.3% | 2517 |
| AVII@2004-01-02 | SRPT | 0.084% | 13.7% | 2328 |
| BAS@2005-12-09 | BAS | -0.074% | -12.0% | 1383 |
| MDCA@2004-01-02 | MDCA | 0.074% | 12.0% | 692 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00615 | 199.7% | 1.2285% | 20.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00653 | 95.1% | 0.6206% | 10.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00591 | -81.2% | -0.4798% | -7.8% | yes |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00723 | -49.6% | -0.3587% | -5.8% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00749 | 47.3% | 0.3542% | 5.8% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00706 | -49.8% | -0.3511% | -5.7% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00489 | 67.6% | 0.3306% | 5.4% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00690 | 47.8% | -0.3299% | -5.4% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00750 | -42.0% | -0.3153% | -5.1% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00611 | -51.4% | -0.3142% | -5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.31 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **23,284**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
