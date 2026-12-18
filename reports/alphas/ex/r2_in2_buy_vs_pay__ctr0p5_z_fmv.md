# r2_in2_buy_vs_pay__ctr0p5_z_fmv

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, PAY also counting stock awards reported at a price near the market, decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.73 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.74 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 157% / 24% / 63% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.44% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.75 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.55 | 0.47 |
| residual Sharpe after momentum and reversal | 0.73 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.72 |
| rank IC x 100 | -0.06 | -0.02 |
| IC t-stat | -0.47 | -0.24 |
| P&L t-stat, gross, unsmoothed | 1.77 | 1.54 |
| Sharpe, gross, best-net half-life | 0.77 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.77 | **0.73** | 0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.55 | 0.54 | -0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.00 | -0.06 | 0.04 | 0.01 | 0.02 | -0.05 | 0.06 | 0.04 | 0.01 | -0.07 | -0.06 | -0.04 | 0.01 | 0.02 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.55 | -0.18% | 1.01% | 8.1% |
| 2 | 0.01 | 0.52 | 0.02% | 0.76% | 6.0% |
| 5 | 0.09 | 0.54 | 0.18% | 0.65% | 5.1% |
| 10 | 0.19 | 0.60 | 0.37% | 0.56% | 4.4% |
| 20 | 0.28 | 0.65 | 0.55% | 0.47% | 3.7% |
| 40 | 0.37 | 0.72 | 0.70% | 0.39% | 3.1% |
| 60 | 0.44 | 0.77 | 0.81% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.09 | -0.08 | -0.09 | -0.07 | -0.06 | -0.07 | -0.09 | -0.10 | -0.09 | -0.10 | -0.12 | -0.11 | -0.16 | -0.18 | -0.23 | -0.23 | -0.23 | -0.24 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 0.61 | 0.35 | 0.04 | -0.54 | 0.61 | 0.35 |
| 2013 | -0.23 | -0.62 | -0.98 | -0.46 | -1.14 | -0.62 | -0.98 |
| 2014 | 0.02 | 0.62 | 0.23 | 0.16 | -0.52 | 0.62 | 0.23 |
| 2015 | -0.11 | 1.49 | 1.16 | 0.09 | -0.56 | 1.49 | 1.16 |
| 2016 | -0.20 | 1.86 | 1.51 | 1.00 | 0.40 | 1.86 | 1.51 |
| 2017 | 0.10 | 0.23 | -0.11 | 1.54 | 0.90 | 0.23 | -0.11 |
| 2018 | -0.30 | -0.52 | -0.85 | -0.08 | -0.82 | -0.52 | -0.85 |
| 2019 | -0.47 | 1.34 | 1.05 | 0.85 | 0.23 | 1.34 | 1.05 |
| 2020 | 0.10 | 2.08 | 1.73 | 1.45 | 0.85 | 2.08 | 1.73 |
| 2021 | 0.08 | 0.16 | -0.19 | 0.52 | -0.15 | 0.16 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.77

- Top 1% of name-days: 157% of the gross P&L (24% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.24% against 1.42%).
- Against the market: long side 0.96% a year (Sharpe 0.46), short side 0.44% (Sharpe 0.25; positive = its names lagged the market); long share 69%. Raw: long 8.85%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.59% | 0.45 | 0.34 |
| mid | 31% | 0.44% | 0.31 | 0.32 |
| high | 27% | 0.39% | 0.42 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.160% | 11.3% | 336 |
| AVII@2004-01-02 | SRPT | 0.140% | 9.9% | 2328 |
| ITCI@2014-01-31 | ITCI | 0.122% | 8.6% | 1595 |
| MNK@2013-07-01 | MNK | 0.117% | 8.2% | 1302 |
| UPWK@2018-10-03 | UPWK | 0.108% | 7.6% | 568 |
| LC@2014-12-11 | LC | -0.107% | -7.6% | 819 |
| TDG@2006-03-15 | TDG | 0.105% | 7.4% | 2517 |
| MDCO@2004-01-02 |  | 0.093% | 6.6% | 2034 |
| FFIN@2004-01-02 | FFIN | 0.082% | 5.8% | 2517 |
| TROX@2012-06-18 | TROX | 0.080% | 5.6% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00718 | 199.7% | 1.4333% | 10.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00522 | 193.5% | 1.0092% | 7.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00704 | -81.2% | -0.5713% | -4.0% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00628 | -64.1% | 0.4030% | 2.8% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00829 | 47.8% | -0.3964% | -2.8% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00744 | 48.3% | 0.3594% | 2.5% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00685 | 51.3% | 0.3510% | 2.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00389 | 87.7% | -0.3409% | -2.4% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00678 | -49.8% | -0.3374% | -2.4% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00674 | 45.9% | 0.3096% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 208% of the gross P&L (31% of the absolute contributions); top 10 names: 72%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.05% against 1.09%).
- Against the market: long side 0.43% a year (Sharpe 0.18), short side 0.64% (Sharpe 0.31; positive = its names lagged the market); long share 40%. Raw: long 8.32%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 0.82% | 0.62 | 0.33 |
| mid | 14% | 0.15% | 0.10 | 0.32 |
| high | 11% | 0.12% | 0.10 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.112% | 10.3% | 525 |
| MDCA@2004-01-02 | MDCA | 0.110% | 10.1% | 692 |
| GTHX@2017-05-17 | GTHX | 0.105% | 9.7% | 861 |
| MDCO@2004-01-02 |  | 0.104% | 9.5% | 2034 |
| AXK@2004-01-02 | AXDX | 0.100% | 9.2% | 1302 |
| KOD@2018-10-04 | KOD | 0.100% | 9.2% | 504 |
| LC@2014-12-11 | LC | -0.098% | -9.0% | 819 |
| AVII@2004-01-02 | SRPT | 0.088% | 8.1% | 2328 |
| MNK@2013-07-01 | MNK | 0.084% | 7.8% | 1302 |
| SGEN@2004-01-02 | SGEN | 0.082% | 7.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00600 | 199.7% | 1.1980% | 11.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00593 | 95.1% | 0.5636% | 5.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00591 | -81.2% | -0.4800% | -4.4% | yes |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00688 | -49.6% | -0.3413% | -3.1% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00673 | 47.3% | 0.3180% | 2.9% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00630 | -49.8% | -0.3134% | -2.9% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00473 | -64.1% | 0.3032% | 2.8% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00630 | 47.8% | -0.3012% | -2.8% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.00752 | -39.2% | 0.2945% | 2.7% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00573 | -51.4% | -0.2942% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.14 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **23,802**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
