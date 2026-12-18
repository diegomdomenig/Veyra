# r2_in2_buy_vs_pay__ctr1_z_fmv

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 1, PAY also counting stock awards reported at a price near the market, decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 23% / 36% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.60 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.44 | 0.15 |
| residual Sharpe after momentum and reversal | 0.54 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.30 |
| rank IC x 100 | -0.22 | -0.02 |
| IC t-stat | -1.60 | -0.18 |
| P&L t-stat, gross, unsmoothed | 1.42 | 0.49 |
| Sharpe, gross, best-net half-life | 0.63 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.54** | 0.19 | -0.01 | 0.18 |
| unsmoothed (h0) | 0.44 | 0.40 | 0.14 | -0.04 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.10 | 0.16 | 0.01 | -0.01 | 0.03 | 0.38 | 0.01 | 0.27 | 0.07 | -0.23 | -0.31 | -0.28 | -0.31 | 0.19 | 0.26 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.44 | -0.35% | 1.00% | 7.9% |
| 2 | -0.02 | 0.47 | -0.05% | 0.75% | 6.0% |
| 5 | 0.05 | 0.48 | 0.09% | 0.64% | 5.1% |
| 10 | 0.13 | 0.52 | 0.28% | 0.55% | 4.4% |
| 20 | 0.22 | 0.56 | 0.45% | 0.46% | 3.7% |
| 40 | 0.28 | 0.59 | 0.58% | 0.39% | 3.1% |
| 60 | 0.34 | 0.63 | 0.69% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.22 | -0.24 | -0.26 | -0.26 | -0.26 | -0.24 | -0.26 | -0.28 | -0.26 | -0.29 | -0.30 | -0.30 | -0.34 | -0.35 | -0.37 | -0.38 | -0.37 | -0.35 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.31 | 0.03 | 0.10 | -0.49 | 0.31 | 0.03 |
| 2013 | -0.54 | -1.31 | -1.70 | -1.03 | -1.81 | -1.31 | -1.70 |
| 2014 | 0.37 | 1.29 | 0.92 | 0.91 | 0.23 | 1.29 | 0.92 |
| 2015 | -0.24 | 1.86 | 1.58 | 0.98 | 0.40 | 1.86 | 1.58 |
| 2016 | 0.34 | 0.22 | -0.08 | -0.33 | -0.93 | 0.22 | -0.08 |
| 2017 | -0.63 | -0.09 | -0.42 | 1.05 | 0.38 | -0.09 | -0.42 |
| 2018 | -0.51 | -0.27 | -0.55 | 0.07 | -0.63 | -0.27 | -0.55 |
| 2019 | -0.72 | 0.19 | -0.08 | -0.32 | -0.86 | 0.19 | -0.08 |
| 2020 | -0.72 | 2.27 | 2.01 | 1.89 | 1.39 | 2.27 | 2.01 |
| 2021 | 0.22 | 0.74 | 0.42 | 0.49 | -0.17 | 0.74 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: 38% of the gross P&L (23% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.00% against 1.30%).
- Against the market: long side 0.75% a year (Sharpe 0.43), short side 0.55% (Sharpe 0.23; positive = its names lagged the market); long share 58%. Raw: long 8.63%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.30% | 0.24 | 0.36 |
| mid | 32% | 0.41% | 0.29 | 0.33 |
| high | 46% | 0.59% | 0.64 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.119% | 9.2% | 336 |
| MNK@2013-07-01 | MNK | 0.114% | 8.8% | 1302 |
| AVII@2004-01-02 | SRPT | 0.112% | 8.6% | 2328 |
| ITCI@2014-01-31 | ITCI | 0.107% | 8.2% | 1595 |
| TDG@2006-03-15 | TDG | 0.091% | 7.0% | 2517 |
| LC@2014-12-11 | LC | -0.087% | -6.7% | 819 |
| TROX@2012-06-18 | TROX | 0.085% | 6.5% | 1658 |
| UPWK@2018-10-03 | UPWK | 0.079% | 6.1% | 568 |
| ENPH@2012-03-30 | ENPH | -0.076% | -5.9% | 989 |
| FOSL@2004-01-02 | FOSL | -0.075% | -5.8% | 2053 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00670 | 199.7% | 1.3392% | 10.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00440 | 193.5% | 0.8518% | 6.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00525 | 87.7% | -0.4602% | -3.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00489 | -81.2% | -0.3968% | -3.1% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00556 | -64.1% | 0.3564% | 2.8% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00745 | 47.8% | -0.3563% | -2.8% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00625 | -54.9% | 0.3429% | 2.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00401 | 76.3% | -0.3064% | -2.4% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00448 | 66.2% | -0.2965% | -2.3% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00472 | -62.3% | 0.2941% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -50% of the gross P&L (28% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.65% against 0.90%).
- Against the market: long side 0.44% a year (Sharpe 0.22), short side 0.47% (Sharpe 0.17; positive = its names lagged the market); long share 48%. Raw: long 8.31%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.36% | 0.29 | 0.35 |
| mid | 24% | 0.22% | 0.15 | 0.33 |
| high | 36% | 0.33% | 0.30 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MDCA@2004-01-02 | MDCA | 0.106% | 11.8% | 692 |
| AVII@2004-01-02 | SRPT | 0.099% | 11.0% | 2328 |
| LC@2014-12-11 | LC | -0.098% | -10.8% | 819 |
| GTHX@2017-05-17 | GTHX | 0.094% | 10.4% | 861 |
| MDCO@2004-01-02 |  | 0.084% | 9.3% | 2034 |
| KOD@2018-10-04 | KOD | 0.083% | 9.2% | 504 |
| OLN@2004-01-02 | OLN | -0.081% | -9.0% | 2517 |
| MNK@2013-07-01 | MNK | 0.081% | 9.0% | 1302 |
| AAVL@2014-07-31 | ADVM | 0.077% | 8.5% | 650 |
| ENPH@2012-03-30 | ENPH | -0.074% | -8.2% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00619 | 199.7% | 1.2372% | 13.7% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00648 | -62.3% | 0.4039% | 4.5% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00581 | 62.1% | -0.3607% | -4.0% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00722 | 47.8% | -0.3450% | -3.8% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00631 | -49.6% | -0.3130% | -3.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00374 | -81.2% | -0.3034% | -3.4% | yes |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00617 | -42.0% | -0.2595% | -2.9% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00507 | -49.8% | -0.2524% | -2.8% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00480 | -51.4% | -0.2466% | -2.7% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00378 | -64.1% | 0.2422% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.09 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **24,166**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
