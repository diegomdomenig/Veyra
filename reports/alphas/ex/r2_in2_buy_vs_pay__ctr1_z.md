# r2_in2_buy_vs_pay__ctr1_z

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 1 (a year of equity pay), decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 23% / 42% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -1.43 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.44 | 0.13 |
| residual Sharpe after momentum and reversal | 0.45 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.28 |
| rank IC x 100 | -0.19 | 0.02 |
| IC t-stat | -1.43 | 0.17 |
| P&L t-stat, gross, unsmoothed | 1.41 | 0.45 |
| Sharpe, gross, best-net half-life | 0.56 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.45** | 0.16 | -0.00 | 0.14 |
| unsmoothed (h0) | 0.44 | 0.39 | 0.12 | -0.03 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | 0.14 | -0.00 | -0.01 | 0.03 | 0.33 | -0.01 | 0.24 | 0.07 | -0.19 | -0.28 | -0.26 | -0.28 | 0.17 | 0.21 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.44 | -0.39% | 1.01% | 8.0% |
| 2 | -0.03 | 0.47 | -0.06% | 0.76% | 6.0% |
| 5 | 0.04 | 0.49 | 0.08% | 0.65% | 5.1% |
| 10 | 0.12 | 0.52 | 0.25% | 0.56% | 4.4% |
| 20 | 0.18 | 0.53 | 0.35% | 0.47% | 3.7% |
| 40 | 0.21 | 0.53 | 0.41% | 0.39% | 3.1% |
| 60 | 0.25 | 0.56 | 0.50% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.19 | -0.22 | -0.22 | -0.23 | -0.24 | -0.24 | -0.25 | -0.27 | -0.25 | -0.27 | -0.30 | -0.29 | -0.34 | -0.36 | -0.38 | -0.39 | -0.38 | -0.37 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.04 | -0.23 | 0.27 | -0.31 | 0.04 | -0.23 |
| 2013 | -0.37 | -1.68 | -2.07 | -0.94 | -1.70 | -1.68 | -2.07 |
| 2014 | 0.32 | 1.61 | 1.24 | 1.05 | 0.36 | 1.61 | 1.24 |
| 2015 | -0.31 | 1.31 | 1.00 | 0.59 | -0.04 | 1.31 | 1.00 |
| 2016 | 0.31 | 0.64 | 0.33 | -0.18 | -0.79 | 0.64 | 0.33 |
| 2017 | -0.48 | 0.04 | -0.30 | 1.05 | 0.37 | 0.04 | -0.30 |
| 2018 | -0.49 | -0.57 | -0.87 | 0.12 | -0.59 | -0.57 | -0.87 |
| 2019 | -0.63 | 0.44 | 0.17 | -0.02 | -0.57 | 0.44 | 0.17 |
| 2020 | -0.51 | 2.28 | 2.01 | 1.64 | 1.11 | 2.28 | 2.01 |
| 2021 | 0.01 | 0.45 | 0.12 | 0.33 | -0.31 | 0.45 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: 32% of the gross P&L (23% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.84% against 1.11%).
- Against the market: long side 0.69% a year (Sharpe 0.39), short side 0.42% (Sharpe 0.18; positive = its names lagged the market); long share 62%. Raw: long 8.56%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.27% | 0.22 | 0.36 |
| mid | 18% | 0.20% | 0.15 | 0.33 |
| high | 57% | 0.64% | 0.70 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.121% | 10.9% | 336 |
| MNK@2013-07-01 | MNK | 0.116% | 10.4% | 1302 |
| AVII@2004-01-02 | SRPT | 0.113% | 10.2% | 2328 |
| ITCI@2014-01-31 | ITCI | 0.107% | 9.6% | 1595 |
| TDG@2006-03-15 | TDG | 0.092% | 8.3% | 2517 |
| LC@2014-12-11 | LC | -0.085% | -7.7% | 819 |
| UPWK@2018-10-03 | UPWK | 0.080% | 7.2% | 568 |
| ENPH@2012-03-30 | ENPH | -0.076% | -6.9% | 989 |
| FOSL@2004-01-02 | FOSL | -0.075% | -6.8% | 2053 |
| MDCO@2004-01-02 |  | 0.074% | 6.7% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00688 | 199.7% | 1.3743% | 12.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00442 | 193.5% | 0.8549% | 7.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00529 | 87.7% | -0.4637% | -4.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00480 | -81.2% | -0.3899% | -3.5% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00561 | -64.1% | 0.3594% | 3.2% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00749 | 47.8% | -0.3582% | -3.2% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00633 | -54.9% | 0.3474% | 3.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00413 | 76.3% | -0.3150% | -2.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00459 | 66.2% | -0.3040% | -2.7% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00476 | -62.3% | 0.2963% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -42% of the gross P&L (28% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.65% against 0.87%).
- Against the market: long side 0.43% a year (Sharpe 0.21), short side 0.45% (Sharpe 0.17; positive = its names lagged the market); long share 49%. Raw: long 8.31%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.35% | 0.28 | 0.34 |
| mid | 19% | 0.17% | 0.11 | 0.32 |
| high | 40% | 0.35% | 0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MDCA@2004-01-02 | MDCA | 0.108% | 12.3% | 692 |
| AVII@2004-01-02 | SRPT | 0.098% | 11.3% | 2328 |
| LC@2014-12-11 | LC | -0.098% | -11.2% | 819 |
| GTHX@2017-05-17 | GTHX | 0.095% | 10.9% | 861 |
| KOD@2018-10-04 | KOD | 0.085% | 9.7% | 504 |
| MDCO@2004-01-02 |  | 0.084% | 9.6% | 2034 |
| MNK@2013-07-01 | MNK | 0.083% | 9.5% | 1302 |
| OLN@2004-01-02 | OLN | -0.080% | -9.2% | 2517 |
| AAVL@2014-07-31 | ADVM | 0.077% | 8.8% | 650 |
| ENPH@2012-03-30 | ENPH | -0.075% | -8.6% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00621 | 199.7% | 1.2413% | 14.2% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00635 | -62.3% | 0.3957% | 4.5% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00593 | 62.1% | -0.3685% | -4.2% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00733 | 47.8% | -0.3506% | -4.0% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00642 | -49.6% | -0.3185% | -3.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00361 | -81.2% | -0.2932% | -3.4% | yes |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00622 | -42.0% | -0.2612% | -3.0% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00507 | -49.8% | -0.2522% | -2.9% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00489 | -51.4% | -0.2511% | -2.9% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.00532 | 46.6% | 0.2476% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.03 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **22,724**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
