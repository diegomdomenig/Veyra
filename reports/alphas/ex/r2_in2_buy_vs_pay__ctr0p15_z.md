# r2_in2_buy_vs_pay__ctr0p15_z

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.15, decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.41 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.27 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 487% / 20% / 128% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.87 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / -0.01% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | 0.32 |
| residual Sharpe after momentum and reversal | 0.41 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.40 |
| rank IC x 100 | 0.22 | 0.06 |
| IC t-stat | 1.87 | 0.57 |
| P&L t-stat, gross, unsmoothed | 0.60 | 0.95 |
| Sharpe, gross, best-net half-life | 0.26 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **0.41** | -0.17 | 0.03 | 0.19 |
| unsmoothed (h0) | 0.20 | 0.27 | -0.14 | 0.05 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.17 | -0.15 | -0.11 | 0.06 | -0.01 | -0.38 | -0.09 | -0.22 | -0.04 | 0.30 | 0.27 | 0.22 | 0.32 | -0.18 | 0.28 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.20 | -0.71% | 0.85% | 6.8% |
| 2 | -0.35 | 0.11 | -0.68% | 0.64% | 5.1% |
| 5 | -0.29 | 0.12 | -0.57% | 0.55% | 4.4% |
| 10 | -0.21 | 0.16 | -0.42% | 0.48% | 3.8% |
| 20 | -0.15 | 0.19 | -0.30% | 0.41% | 3.3% |
| 40 | -0.10 | 0.23 | -0.18% | 0.35% | 2.8% |
| 60 | -0.05 | 0.26 | -0.10% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.21 | 0.21 | 0.20 | 0.20 | 0.22 | 0.21 | 0.20 | 0.21 | 0.20 | 0.23 | 0.19 | 0.19 | 0.18 | 0.18 | 0.16 | 0.14 | 0.13 | 0.10 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.35 | 0.07 | -0.21 | -0.77 | 0.35 | 0.07 |
| 2013 | 0.39 | -0.11 | -0.48 | 0.64 | -0.02 | -0.11 | -0.48 |
| 2014 | 0.33 | -0.44 | -0.84 | -0.28 | -0.92 | -0.44 | -0.84 |
| 2015 | -0.10 | -0.44 | -0.74 | -1.21 | -1.75 | -0.44 | -0.74 |
| 2016 | -0.27 | 2.80 | 2.45 | 1.73 | 1.15 | 2.80 | 2.45 |
| 2017 | 0.48 | -0.26 | -0.66 | 0.61 | -0.03 | -0.26 | -0.66 |
| 2018 | 0.19 | -1.19 | -1.55 | -0.16 | -0.82 | -1.19 | -1.55 |
| 2019 | 0.62 | 2.11 | 1.81 | 1.55 | 0.92 | 2.11 | 1.81 |
| 2020 | 0.48 | -0.13 | -0.38 | -0.44 | -0.88 | -0.13 | -0.38 |
| 2021 | -0.17 | -0.16 | -0.50 | 0.36 | -0.19 | -0.16 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: 487% of the gross P&L (20% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.47% against 0.48%).
- Against the market: long side 0.45% a year (Sharpe 0.21), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 102%. Raw: long 8.34%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 0.40% | 0.35 | 0.34 |
| mid | 49% | 0.23% | 0.20 | 0.32 |
| high | -33% | -0.16% | -0.18 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.139% | 29.1% | 336 |
| AVII@2004-01-02 | SRPT | 0.117% | 24.6% | 2328 |
| UPWK@2018-10-03 | UPWK | 0.093% | 19.4% | 568 |
| ITCI@2014-01-31 | ITCI | 0.089% | 18.8% | 1595 |
| FFIN@2004-01-02 | FFIN | 0.087% | 18.2% | 2517 |
| TDG@2006-03-15 | TDG | 0.085% | 17.9% | 2517 |
| GME@2004-01-02 | GME | -0.084% | -17.7% | 2285 |
| CD@2004-01-02 | CAR | 0.078% | 16.4% | 2517 |
| MDCO@2004-01-02 |  | 0.076% | 16.0% | 2034 |
| TROX@2012-06-18 | TROX | -0.070% | -14.8% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00613 | 199.7% | 1.2243% | 25.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00387 | 193.5% | 0.7495% | 15.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00559 | -81.2% | -0.4534% | -9.5% | yes |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00644 | 48.3% | 0.3111% | 6.5% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00577 | 51.3% | 0.2960% | 6.2% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00582 | -50.5% | -0.2940% | -6.2% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00575 | -49.8% | -0.2861% | -6.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00349 | 71.9% | 0.2511% | 5.3% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00496 | 45.9% | 0.2278% | 4.8% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.00387 | -58.3% | -0.2254% | -4.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: 770% of the gross P&L (25% of the absolute contributions); top 10 names: 123%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.58% against 0.39%).
- Against the market: long side 0.22% a year (Sharpe 0.09), short side 0.15% (Sharpe 0.10; positive = its names lagged the market); long share 60%. Raw: long 8.11%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 157% | 0.61% | 0.54 | 0.33 |
| mid | -48% | -0.19% | -0.15 | 0.32 |
| high | -9% | -0.04% | -0.03 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOD@2018-10-04 | KOD | 0.094% | 24.1% | 504 |
| ARVN@2018-09-27 | ARVN | 0.089% | 22.7% | 525 |
| REXX@2007-07-25 | REXX | -0.086% | -22.1% | 839 |
| MDCO@2004-01-02 |  | 0.085% | 21.7% | 2034 |
| AVII@2004-01-02 | SRPT | 0.080% | 20.6% | 2328 |
| AXK@2004-01-02 | AXDX | 0.078% | 20.1% | 1302 |
| SM@2004-01-02 | SM | -0.078% | -20.1% | 2307 |
| FFIN@2004-01-02 | FFIN | 0.076% | 19.6% | 2517 |
| GTHX@2017-05-17 | GTHX | 0.076% | 19.5% | 861 |
| SGEN@2004-01-02 | SGEN | 0.068% | 17.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00507 | 199.7% | 1.0133% | 26.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00516 | 95.1% | 0.4902% | 12.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00483 | -81.2% | -0.3921% | -10.1% | yes |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00495 | -62.3% | -0.3084% | -7.9% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00572 | -49.6% | -0.2837% | -7.3% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00540 | -49.8% | -0.2688% | -6.9% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00567 | 47.3% | 0.2682% | 6.9% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00510 | -51.4% | -0.2622% | -6.7% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00373 | 67.6% | 0.2523% | 6.5% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00591 | -42.0% | -0.2482% | -6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.31 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **22,640**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
