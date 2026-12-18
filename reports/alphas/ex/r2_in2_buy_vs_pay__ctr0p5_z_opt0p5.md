# r2_in2_buy_vs_pay__ctr0p5_z_opt0p5

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, options valued at 0.5 of the stock price, decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.62 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 168% / 24% / 75% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.49 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.36% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.67 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.47 | 0.39 |
| residual Sharpe after momentum and reversal | 0.62 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.65 |
| rank IC x 100 | -0.06 | -0.03 |
| IC t-stat | -0.49 | -0.26 |
| P&L t-stat, gross, unsmoothed | 1.51 | 1.26 |
| Sharpe, gross, best-net half-life | 0.65 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.65 | **0.62** | -0.02 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.47 | 0.48 | -0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.04 | -0.06 | 0.04 | 0.01 | -0.04 | -0.07 | 0.01 | 0.03 | 0.06 | -0.01 | -0.01 | 0.03 | -0.02 | 0.02 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.47 | -0.33% | 1.00% | 7.9% |
| 2 | -0.04 | 0.47 | -0.08% | 0.75% | 5.9% |
| 5 | 0.05 | 0.51 | 0.11% | 0.64% | 5.1% |
| 10 | 0.15 | 0.56 | 0.29% | 0.55% | 4.4% |
| 20 | 0.22 | 0.59 | 0.41% | 0.46% | 3.7% |
| 40 | 0.26 | 0.61 | 0.48% | 0.38% | 3.0% |
| 60 | 0.31 | 0.65 | 0.56% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.08 | -0.08 | -0.08 | -0.06 | -0.05 | -0.08 | -0.09 | -0.10 | -0.10 | -0.12 | -0.14 | -0.14 | -0.18 | -0.18 | -0.24 | -0.24 | -0.24 | -0.27 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 0.23 | -0.04 | 0.00 | -0.57 | 0.23 | -0.04 |
| 2013 | -0.12 | -1.03 | -1.40 | -0.20 | -0.87 | -1.03 | -1.40 |
| 2014 | 0.07 | 0.66 | 0.26 | 0.11 | -0.57 | 0.66 | 0.26 |
| 2015 | -0.24 | 0.74 | 0.40 | -0.24 | -0.86 | 0.74 | 0.40 |
| 2016 | -0.16 | 2.56 | 2.21 | 1.20 | 0.59 | 2.56 | 2.21 |
| 2017 | 0.29 | 0.07 | -0.29 | 1.34 | 0.68 | 0.07 | -0.29 |
| 2018 | -0.30 | -0.71 | -1.05 | 0.14 | -0.60 | -0.71 | -1.05 |
| 2019 | -0.43 | 1.48 | 1.18 | 0.96 | 0.32 | 1.48 | 1.18 |
| 2020 | 0.14 | 1.76 | 1.42 | 0.78 | 0.17 | 1.76 | 1.42 |
| 2021 | -0.20 | 0.23 | -0.12 | 0.52 | -0.12 | 0.23 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.65

- Top 1% of name-days: 168% of the gross P&L (24% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 0.99% against 1.16%).
- Against the market: long side 0.78% a year (Sharpe 0.37), short side 0.36% (Sharpe 0.21; positive = its names lagged the market); long share 69%. Raw: long 8.67%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.57% | 0.46 | 0.33 |
| mid | 16% | 0.18% | 0.14 | 0.32 |
| high | 35% | 0.41% | 0.44 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.157% | 13.6% | 336 |
| AVII@2004-01-02 | SRPT | 0.132% | 11.4% | 2328 |
| ITCI@2014-01-31 | ITCI | 0.117% | 10.1% | 1595 |
| MNK@2013-07-01 | MNK | 0.113% | 9.8% | 1302 |
| UPWK@2018-10-03 | UPWK | 0.104% | 9.0% | 568 |
| LC@2014-12-11 | LC | -0.103% | -8.9% | 819 |
| TDG@2006-03-15 | TDG | 0.101% | 8.7% | 2517 |
| MDCO@2004-01-02 |  | 0.090% | 7.8% | 2034 |
| FFIN@2004-01-02 | FFIN | 0.089% | 7.7% | 2517 |
| NGM@2019-04-04 | NGM | 0.067% | 5.8% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00715 | 199.7% | 1.4282% | 12.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00506 | 193.5% | 0.9797% | 8.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00673 | -81.2% | -0.5466% | -4.7% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00607 | -64.1% | 0.3891% | 3.4% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00806 | 47.8% | -0.3854% | -3.3% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00728 | 48.3% | 0.3516% | 3.0% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00667 | -49.8% | -0.3318% | -2.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00366 | 87.7% | -0.3212% | -2.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00436 | 66.2% | -0.2885% | -2.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00254 | 112.2% | 0.2851% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: 233% of the gross P&L (30% of the absolute contributions); top 10 names: 79%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.89% against 0.92%).
- Against the market: long side 0.32% a year (Sharpe 0.13), short side 0.59% (Sharpe 0.29; positive = its names lagged the market); long share 35%. Raw: long 8.20%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 0.70% | 0.54 | 0.33 |
| mid | 11% | 0.11% | 0.07 | 0.32 |
| high | 13% | 0.12% | 0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MDCA@2004-01-02 | MDCA | 0.106% | 11.5% | 692 |
| GTHX@2017-05-17 | GTHX | 0.101% | 11.0% | 861 |
| KOD@2018-10-04 | KOD | 0.097% | 10.5% | 504 |
| MDCO@2004-01-02 |  | 0.096% | 10.5% | 2034 |
| LC@2014-12-11 | LC | -0.093% | -10.1% | 819 |
| AVII@2004-01-02 | SRPT | 0.088% | 9.5% | 2328 |
| MNK@2013-07-01 | MNK | 0.085% | 9.2% | 1302 |
| AXK@2004-01-02 | AXDX | 0.085% | 9.2% | 1302 |
| FFIN@2004-01-02 | FFIN | 0.083% | 9.0% | 2517 |
| SGEN@2004-01-02 | SGEN | 0.081% | 8.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00598 | 199.7% | 1.1948% | 13.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00579 | -81.2% | -0.4699% | -5.1% | yes |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00662 | -49.6% | -0.3283% | -3.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00339 | 95.1% | 0.3220% | 3.5% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00625 | -49.8% | -0.3110% | -3.4% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00487 | -62.3% | 0.3037% | 3.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00473 | -64.1% | 0.3031% | 3.3% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00634 | 47.3% | 0.2996% | 3.3% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00569 | -51.4% | -0.2922% | -3.2% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00685 | -42.0% | -0.2877% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.16 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **23,732**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
