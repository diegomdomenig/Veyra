# r2_in2_buy_vs_pay__ctrtier_z

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre by tier (officers 0.1, outside directors 0.75: about each tier's median r), decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.41 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 330% / 22% / 98% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.43 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.25 |
| residual Sharpe after momentum and reversal | 0.41 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.39 |
| rank IC x 100 | 0.23 | 0.06 |
| IC t-stat | 1.99 | 0.56 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.75 |
| Sharpe, gross, best-net half-life | 0.37 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.41** | -0.09 | 0.03 | 0.05 |
| unsmoothed (h0) | 0.27 | 0.31 | -0.07 | 0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.10 | -0.04 | -0.08 | 0.01 | 0.03 | -0.20 | -0.08 | -0.11 | 0.01 | 0.16 | 0.14 | 0.09 | 0.17 | -0.07 | 0.08 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.27 | -0.67% | 0.97% | 7.7% |
| 2 | -0.30 | 0.18 | -0.60% | 0.72% | 5.7% |
| 5 | -0.22 | 0.21 | -0.44% | 0.62% | 4.9% |
| 10 | -0.10 | 0.29 | -0.20% | 0.53% | 4.2% |
| 20 | -0.02 | 0.34 | -0.03% | 0.45% | 3.6% |
| 40 | 0.02 | 0.35 | 0.03% | 0.37% | 3.0% |
| 60 | 0.04 | 0.37 | 0.08% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.19 | 0.17 | 0.13 | 0.15 | 0.17 | 0.15 | 0.13 | 0.14 | 0.13 | 0.15 | 0.12 | 0.13 | 0.10 | 0.08 | 0.06 | 0.04 | 0.05 | 0.04 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 0.30 | 0.05 | 0.06 | -0.48 | 0.30 | 0.05 |
| 2013 | 0.42 | -0.29 | -0.66 | -0.20 | -0.94 | -0.29 | -0.66 |
| 2014 | 0.63 | 0.05 | -0.34 | -0.25 | -0.91 | 0.05 | -0.34 |
| 2015 | 0.07 | -0.38 | -0.68 | -1.31 | -1.87 | -0.38 | -0.68 |
| 2016 | -0.23 | 2.48 | 2.12 | 1.23 | 0.65 | 2.48 | 2.12 |
| 2017 | 0.40 | 0.25 | -0.11 | 0.79 | 0.13 | 0.25 | -0.11 |
| 2018 | -0.17 | -1.56 | -1.93 | -0.32 | -1.03 | -1.56 | -1.93 |
| 2019 | 0.02 | 1.88 | 1.59 | 1.55 | 0.97 | 1.88 | 1.59 |
| 2020 | 0.36 | 1.13 | 0.81 | 0.74 | 0.20 | 1.13 | 0.81 |
| 2021 | 0.21 | -0.63 | -0.96 | 0.27 | -0.31 | -0.63 | -0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: 330% of the gross P&L (22% of the absolute contributions); top 10 names: 98%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.56% against 0.67%).
- Against the market: long side 0.51% a year (Sharpe 0.24), short side 0.13% (Sharpe 0.09; positive = its names lagged the market); long share 80%. Raw: long 8.40%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.53% | 0.42 | 0.34 |
| mid | 31% | 0.21% | 0.17 | 0.32 |
| high | -11% | -0.07% | -0.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.156% | 23.2% | 336 |
| AVII@2004-01-02 | SRPT | 0.124% | 18.5% | 2328 |
| UPWK@2018-10-03 | UPWK | 0.106% | 15.9% | 568 |
| ITCI@2014-01-31 | ITCI | 0.106% | 15.8% | 1595 |
| LC@2014-12-11 | LC | -0.102% | -15.3% | 819 |
| TDG@2006-03-15 | TDG | 0.098% | 14.7% | 2517 |
| CD@2004-01-02 | CAR | 0.093% | 13.9% | 2517 |
| MDCO@2004-01-02 |  | 0.090% | 13.5% | 2034 |
| TROX@2012-06-18 | TROX | -0.082% | -12.3% | 1658 |
| NGM@2019-04-04 | NGM | 0.068% | 10.2% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00714 | 199.7% | 1.4259% | 21.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00473 | 193.5% | 0.9156% | 13.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00550 | -81.2% | -0.4461% | -6.7% | yes |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00845 | 51.3% | 0.4335% | 6.5% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00863 | 47.8% | -0.4127% | -6.2% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00717 | 48.3% | 0.3464% | 5.2% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00658 | -49.8% | -0.3274% | -4.9% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00555 | -50.5% | -0.2803% | -4.2% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.00746 | -36.0% | -0.2687% | -4.0% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00576 | 45.9% | 0.2646% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 424% of the gross P&L (30% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.59% against 0.55%).
- Against the market: long side 0.27% a year (Sharpe 0.11), short side 0.27% (Sharpe 0.14; positive = its names lagged the market); long share 50%. Raw: long 8.16%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 125% | 0.69% | 0.54 | 0.33 |
| mid | 27% | 0.15% | 0.10 | 0.32 |
| high | -52% | -0.29% | -0.26 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LC@2014-12-11 | LC | -0.116% | -21.0% | 819 |
| KOD@2018-10-04 | KOD | 0.105% | 19.0% | 504 |
| MDCO@2004-01-02 |  | 0.100% | 18.2% | 2034 |
| ARVN@2018-09-27 | ARVN | 0.091% | 16.6% | 525 |
| AXK@2004-01-02 | AXDX | 0.088% | 16.0% | 1302 |
| GTHX@2017-05-17 | GTHX | 0.088% | 15.9% | 861 |
| SGEN@2004-01-02 | SGEN | 0.081% | 14.7% | 2517 |
| SM@2004-01-02 | SM | -0.081% | -14.7% | 2307 |
| BAS@2005-12-09 | BAS | -0.079% | -14.2% | 1383 |
| MDCA@2004-01-02 | MDCA | 0.077% | 14.0% | 692 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00640 | 199.7% | 1.2789% | 23.2% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00901 | 47.8% | -0.4306% | -7.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00432 | 95.1% | 0.4106% | 7.4% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00675 | -49.6% | -0.3348% | -6.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00405 | -81.2% | -0.3288% | -6.0% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00493 | -64.1% | 0.3163% | 5.7% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00596 | -49.8% | -0.2966% | -5.4% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.00773 | -37.9% | -0.2931% | -5.3% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00561 | -51.4% | -0.2882% | -5.2% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00678 | -42.0% | -0.2850% | -5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.41 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **22,822**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
