# r2_in2_buy_vs_pay__ctr0p3_z_fmv

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.3, PAY also counting stock awards reported at a price near the market, decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.65 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 276% / 21% / 68% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.92 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.65 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.46 |
| residual Sharpe after momentum and reversal | 0.65 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.64 |
| rank IC x 100 | 0.11 | -0.01 |
| IC t-stat | 0.92 | -0.12 |
| P&L t-stat, gross, unsmoothed | 1.23 | 1.39 |
| Sharpe, gross, best-net half-life | 0.57 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.65** | -0.10 | 0.03 | 0.08 |
| unsmoothed (h0) | 0.40 | 0.44 | -0.09 | 0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.11 | -0.11 | -0.10 | 0.06 | -0.00 | -0.25 | -0.08 | -0.12 | -0.01 | 0.20 | 0.15 | 0.12 | 0.19 | -0.12 | 0.12 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.40 | -0.40% | 0.92% | 7.3% |
| 2 | -0.17 | 0.31 | -0.34% | 0.69% | 5.5% |
| 5 | -0.11 | 0.32 | -0.21% | 0.59% | 4.7% |
| 10 | -0.02 | 0.37 | -0.04% | 0.51% | 4.1% |
| 20 | 0.07 | 0.44 | 0.14% | 0.43% | 3.4% |
| 40 | 0.17 | 0.51 | 0.30% | 0.36% | 2.9% |
| 60 | 0.24 | 0.57 | 0.42% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.08 | 0.09 | 0.08 | 0.09 | 0.11 | 0.08 | 0.09 | 0.09 | 0.09 | 0.12 | 0.08 | 0.09 | 0.07 | 0.07 | 0.04 | 0.02 | 0.01 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.64 | 0.37 | -0.12 | -0.69 | 0.64 | 0.37 |
| 2013 | 0.05 | -0.15 | -0.51 | 0.05 | -0.61 | -0.15 | -0.51 |
| 2014 | 0.21 | 0.04 | -0.37 | -0.06 | -0.75 | 0.04 | -0.37 |
| 2015 | -0.01 | 0.54 | 0.22 | -0.75 | -1.35 | 0.54 | 0.22 |
| 2016 | -0.38 | 2.51 | 2.13 | 1.50 | 0.91 | 2.51 | 2.13 |
| 2017 | 0.45 | 0.06 | -0.31 | 1.39 | 0.76 | 0.06 | -0.31 |
| 2018 | -0.04 | -0.92 | -1.28 | -0.24 | -0.93 | -0.92 | -1.28 |
| 2019 | 0.09 | 1.93 | 1.62 | 1.41 | 0.75 | 1.93 | 1.62 |
| 2020 | 0.42 | 0.75 | 0.45 | 0.39 | -0.11 | 0.75 | 0.45 |
| 2021 | -0.09 | -0.02 | -0.36 | 0.45 | -0.16 | -0.02 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: 276% of the gross P&L (21% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.92% against 1.00%).
- Against the market: long side 0.81% a year (Sharpe 0.38), short side 0.16% (Sharpe 0.13; positive = its names lagged the market); long share 84%. Raw: long 8.70%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.56% | 0.46 | 0.34 |
| mid | 36% | 0.36% | 0.29 | 0.32 |
| high | 8% | 0.08% | 0.09 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.154% | 15.4% | 336 |
| AVII@2004-01-02 | SRPT | 0.132% | 13.2% | 2328 |
| ITCI@2014-01-31 | ITCI | 0.108% | 10.7% | 1595 |
| UPWK@2018-10-03 | UPWK | 0.105% | 10.5% | 568 |
| TDG@2006-03-15 | TDG | 0.097% | 9.6% | 2517 |
| FFIN@2004-01-02 | FFIN | 0.087% | 8.7% | 2517 |
| MDCO@2004-01-02 |  | 0.087% | 8.7% | 2034 |
| GME@2004-01-02 | GME | -0.086% | -8.6% | 2285 |
| LC@2014-12-11 | LC | -0.080% | -7.9% | 819 |
| MNK@2013-07-01 | MNK | 0.079% | 7.9% | 1302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00669 | 199.7% | 1.3366% | 13.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00465 | 193.5% | 0.8992% | 9.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00632 | -81.2% | -0.5128% | -5.1% | yes |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00718 | 48.3% | 0.3467% | 3.5% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00671 | 51.3% | 0.3443% | 3.4% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00637 | -49.8% | -0.3172% | -3.2% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00609 | -50.5% | -0.3075% | -3.1% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00396 | 71.9% | 0.2847% | 2.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00438 | -64.1% | 0.2812% | 2.8% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00604 | 45.9% | 0.2773% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 415% of the gross P&L (28% of the absolute contributions); top 10 names: 96%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.88% against 0.78%).
- Against the market: long side 0.46% a year (Sharpe 0.18), short side 0.30% (Sharpe 0.18; positive = its names lagged the market); long share 61%. Raw: long 8.35%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | 0.81% | 0.66 | 0.33 |
| mid | -11% | -0.08% | -0.06 | 0.32 |
| high | 6% | 0.05% | 0.04 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.111% | 14.3% | 525 |
| KOD@2018-10-04 | KOD | 0.101% | 13.0% | 504 |
| MDCO@2004-01-02 |  | 0.098% | 12.7% | 2034 |
| AXK@2004-01-02 | AXDX | 0.096% | 12.3% | 1302 |
| GTHX@2017-05-17 | GTHX | 0.094% | 12.1% | 861 |
| MDCA@2004-01-02 | MDCA | 0.087% | 11.2% | 692 |
| AVII@2004-01-02 | SRPT | 0.085% | 11.0% | 2328 |
| REXX@2007-07-25 | REXX | -0.084% | -10.9% | 839 |
| FFIN@2004-01-02 | FFIN | 0.078% | 10.0% | 2517 |
| SGEN@2004-01-02 | SGEN | 0.078% | 10.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00543 | 199.7% | 1.0837% | 14.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00624 | 95.1% | 0.5930% | 7.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00531 | -81.2% | -0.4312% | -5.6% | yes |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00631 | -49.6% | -0.3130% | -4.0% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00643 | 47.3% | 0.3042% | 3.9% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00600 | -49.8% | -0.2984% | -3.8% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00561 | -51.4% | -0.2881% | -3.7% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.00587 | 46.6% | 0.2731% | 3.5% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00404 | 67.6% | 0.2731% | 3.5% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00638 | -42.0% | -0.2679% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.24 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **24,124**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
