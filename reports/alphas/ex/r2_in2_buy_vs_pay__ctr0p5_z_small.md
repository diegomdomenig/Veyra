# r2_in2_buy_vs_pay__ctr0p5_z_small

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, decayed over 60 sessions, z-scored, traded in the less liquid half only.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.42 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.51 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 128% / 26% / 27% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.99.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.31 | 0.16 |
| residual Sharpe after momentum and reversal | 0.42 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.39 |
| rank IC x 100 | 0.11 | 0.01 |
| IC t-stat | 1.10 | 0.13 |
| P&L t-stat, gross, unsmoothed | 1.01 | 0.52 |
| Sharpe, gross, best-net half-life | 0.47 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.42** | 0.03 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.31 | 0.30 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | 0.03 | -0.02 | -0.02 | 0.04 | 0.06 | -0.04 | 0.09 | 0.02 | -0.03 | -0.05 | -0.06 | -0.03 | 0.04 | 0.02 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.31 | -0.56% | 1.19% | 9.4% |
| 2 | -0.04 | 0.36 | -0.10% | 0.84% | 6.7% |
| 5 | 0.07 | 0.42 | 0.20% | 0.71% | 5.6% |
| 10 | 0.14 | 0.45 | 0.37% | 0.60% | 4.8% |
| 20 | 0.14 | 0.43 | 0.37% | 0.51% | 4.0% |
| 40 | 0.16 | 0.42 | 0.40% | 0.42% | 3.4% |
| 60 | 0.22 | 0.47 | 0.54% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.15 | 0.16 | 0.16 | 0.17 | 0.16 | 0.13 | 0.14 | 0.14 | 0.15 | 0.16 | 0.20 | 0.14 | 0.16 | 0.13 | 0.12 | 0.12 | 0.09 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 0.19 | -0.09 | -0.68 | -1.27 | 0.19 | -0.09 |
| 2013 | 0.20 | -1.88 | -2.14 | -1.39 | -1.88 | -1.88 | -2.14 |
| 2014 | 0.26 | 1.20 | 0.91 | -0.39 | -1.00 | 1.20 | 0.91 |
| 2015 | -0.29 | -0.35 | -0.60 | -1.13 | -1.65 | -0.35 | -0.60 |
| 2016 | -0.27 | 1.11 | 0.86 | 0.57 | 0.08 | 1.11 | 0.86 |
| 2017 | 0.68 | -0.11 | -0.36 | 0.34 | -0.21 | -0.11 | -0.36 |
| 2018 | -0.09 | -0.14 | -0.40 | 0.98 | 0.41 | -0.14 | -0.40 |
| 2019 | -0.00 | 1.21 | 1.01 | 1.64 | 1.18 | 1.21 | 1.01 |
| 2020 | 0.50 | 2.52 | 2.25 | 1.45 | 0.99 | 2.52 | 2.25 |
| 2021 | 0.25 | 0.21 | -0.07 | 1.20 | 0.68 | 0.21 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: 128% of the gross P&L (26% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.19% against 1.18%).
- Against the market: long side 0.99% a year (Sharpe 0.32), short side 0.16% (Sharpe 0.06; positive = its names lagged the market); long share 86%. Raw: long 8.89%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 1.05% | 0.48 | 0.67 |
| mid | 2% | 0.02% | 0.01 | 0.32 |
| high | 9% | 0.11% | 0.57 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.200% | 16.9% | 1594 |
| FFIN@2004-01-02 | FFIN | 0.167% | 14.2% | 2517 |
| MTDR@2012-02-02 | MTDR | -0.130% | -11.0% | 1991 |
| TROX@2012-06-18 | TROX | -0.129% | -10.9% | 1655 |
| FOSL@2004-01-02 | FOSL | -0.114% | -9.6% | 830 |
| UPWK@2018-10-03 | UPWK | 0.109% | 9.3% | 567 |
| NGM@2019-04-04 | NGM | 0.109% | 9.2% | 441 |
| AXK@2004-01-02 | AXDX | 0.108% | 9.1% | 1301 |
| HMST@2012-02-10 | HMST | 0.105% | 8.9% | 1257 |
| CLN@2004-01-02 | CLSN | -0.102% | -8.6% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00954 | 193.5% | 1.8467% | 15.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.01120 | -81.2% | -0.9092% | -7.7% | yes |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.01216 | -49.8% | -0.6050% | -5.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00666 | 87.7% | -0.5841% | -5.0% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.01124 | 47.8% | -0.5375% | -4.6% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.01043 | 51.3% | 0.5348% | 4.5% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00883 | -59.5% | 0.5254% | 4.5% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00775 | 66.2% | -0.5129% | -4.3% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.01092 | 45.9% | 0.5014% | 4.3% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.01349 | -36.0% | -0.4855% | -4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: 150% of the gross P&L (29% of the absolute contributions); top 10 names: 91%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.05% against 0.88%).
- Against the market: long side 0.67% a year (Sharpe 0.18), short side 0.19% (Sharpe 0.06; positive = its names lagged the market); long share 78%. Raw: long 8.56%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 161% | 1.41% | 0.58 | 0.67 |
| mid | -61% | -0.54% | -0.29 | 0.33 |
| high | 0% | 0.00% | 0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MDCA@2004-01-02 | MDCA | 0.202% | 23.1% | 691 |
| AXK@2004-01-02 | AXDX | 0.198% | 22.6% | 1301 |
| GTHX@2017-05-17 | GTHX | 0.190% | 21.7% | 860 |
| ARVN@2018-09-27 | ARVN | 0.174% | 19.9% | 427 |
| KOD@2018-10-04 | KOD | 0.161% | 18.4% | 394 |
| FFIN@2004-01-02 | FFIN | 0.152% | 17.4% | 2482 |
| REXX@2007-07-25 | REXX | -0.142% | -16.2% | 838 |
| TROX@2012-06-18 | TROX | -0.138% | -15.8% | 1487 |
| MTDR@2012-02-02 | MTDR | -0.134% | -15.3% | 614 |
| CUTR@2004-03-31 | CUTR | 0.130% | 14.9% | 1006 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00932 | 95.1% | 0.8857% | 10.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00933 | -81.2% | -0.7577% | -8.7% | yes |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.01469 | -49.6% | -0.7287% | -8.3% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.01235 | -49.8% | -0.6145% | -7.0% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.01206 | 47.8% | -0.5767% | -6.6% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.01226 | 46.6% | 0.5708% | 6.5% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.01423 | -37.9% | -0.5397% | -6.2% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.01235 | -42.0% | -0.5190% | -5.9% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01003 | -51.4% | -0.5153% | -5.9% |  |
| 2015-08-11 | WRLD@2004-01-02 | WRLD | 0.01498 | -34.4% | -0.5149% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.00 | 1.10 |

## Trials

Trials in this window, every evaluation counted: **23,060**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
