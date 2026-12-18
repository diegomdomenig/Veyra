# r2_xs21_ea_insider_contra_response__out_ctr1_all

Control: every buy outside the post-release window (no release in K-15 .. K), x = ln((1 + bps) / 2) (signed size alone), DEC(x, 40).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 155% / 25% / 24% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 2.05 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0043 / -1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / 0.57% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.14 |
| residual Sharpe after momentum and reversal | 0.48 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.23 |
| rank IC x 100 | 0.33 | -0.20 |
| IC t-stat | 2.05 | -1.50 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.42 |
| Sharpe, gross, best-net half-life | 0.48 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.48** | 0.10 | -0.05 | 0.06 |
| unsmoothed (h0) | 0.19 | 0.25 | 0.06 | -0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.06 | 0.14 | 0.01 | -0.03 | 0.06 | 0.19 | 0.08 | 0.11 | 0.04 | -0.15 | -0.17 | -0.19 | -0.18 | 0.13 | 0.11 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.19 | -1.25% | 1.47% | 11.7% |
| 2 | -0.44 | 0.08 | -1.07% | 1.01% | 8.0% |
| 5 | -0.37 | 0.07 | -0.86% | 0.78% | 6.2% |
| 10 | -0.22 | 0.16 | -0.50% | 0.63% | 5.0% |
| 20 | -0.02 | 0.33 | -0.05% | 0.50% | 4.0% |
| 40 | 0.12 | 0.45 | 0.25% | 0.40% | 3.2% |
| 60 | 0.16 | 0.48 | 0.31% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.38 | 0.42 | 0.38 | 0.40 | 0.43 | 0.42 | 0.41 | 0.41 | 0.39 | 0.37 | 0.38 | 0.42 | 0.38 | 0.42 | 0.46 | 0.46 | 0.39 | 0.35 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 0.62 | 0.32 | 1.14 | 0.45 | 0.62 | 0.32 |
| 2013 | 0.42 | -1.56 | -1.93 | -1.61 | -2.35 | -1.56 | -1.93 |
| 2014 | 1.08 | 1.67 | 1.30 | 1.14 | 0.42 | 1.67 | 1.30 |
| 2015 | 0.57 | 1.11 | 0.75 | 0.51 | -0.24 | 1.11 | 0.75 |
| 2016 | 0.38 | 0.49 | 0.14 | 0.39 | -0.34 | 0.49 | 0.14 |
| 2017 | 0.25 | 0.61 | 0.27 | 1.85 | 1.06 | 0.61 | 0.27 |
| 2018 | -0.59 | 0.67 | 0.33 | -0.99 | -1.74 | 0.67 | 0.33 |
| 2019 | -0.15 | 1.35 | 1.06 | -0.37 | -1.04 | 1.35 | 1.06 |
| 2020 | -0.04 | 0.92 | 0.67 | 1.38 | 0.83 | 0.92 | 0.67 |
| 2021 | 0.96 | -1.33 | -1.63 | -1.84 | -2.49 | -1.33 | -1.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: 155% of the gross P&L (25% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.80% against 0.93%).
- Against the market: long side 0.37% a year (Sharpe 0.20), short side 0.57% (Sharpe 0.26; positive = its names lagged the market); long share 39%. Raw: long 8.24%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.57% | 0.43 | 0.33 |
| mid | -30% | -0.28% | -0.20 | 0.32 |
| high | 68% | 0.63% | 0.60 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LC@2014-12-11 | LC | -0.133% | -14.4% | 819 |
| MNK@2013-07-01 | MNK | 0.112% | 12.1% | 1302 |
| OPK@2007-06-13 | OPK | 0.109% | 11.8% | 1321 |
| AVII@2004-01-02 | SRPT | 0.100% | 10.8% | 2328 |
| ITCI@2014-01-31 | ITCI | 0.085% | 9.2% | 1595 |
| MDCO@2004-01-02 |  | 0.076% | 8.2% | 2034 |
| INSY@2013-05-02 | INSY | 0.074% | 8.0% | 1176 |
| CLN@2004-01-02 | CLSN | -0.070% | -7.6% | 21 |
| FAST@2004-01-02 | FAST | -0.070% | -7.6% | 2517 |
| ZONA@2004-01-02 | RPRX | -0.064% | -6.9% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00688 | 199.7% | 1.3732% | 14.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00383 | 193.5% | 0.7419% | 8.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00943 | 76.3% | -0.7199% | -7.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00760 | -81.2% | -0.6171% | -6.7% | yes |
| 2021-07-29 | LC@2014-12-11 | LC | -0.01040 | 47.8% | -0.4974% | -5.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00376 | 119.6% | 0.4500% | 4.9% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00669 | -54.9% | 0.3670% | 4.0% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00554 | -64.0% | -0.3543% | -3.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00277 | 112.2% | 0.3104% | 3.4% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00608 | -50.5% | 0.3070% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: 88% of the gross P&L (38% of the absolute contributions); top 10 names: 150%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.53% against 0.47%).
- Against the market: long side 0.14% a year (Sharpe 0.06), short side 0.33% (Sharpe 0.12; positive = its names lagged the market); long share 30%. Raw: long 8.00%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.32% | 0.18 | 0.33 |
| mid | 10% | 0.05% | 0.03 | 0.31 |
| high | 23% | 0.11% | 0.08 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.139% | 29.5% | 1302 |
| SGEN@2004-01-02 | SGEN | 0.128% | 27.3% | 2515 |
| OPK@2007-06-13 | OPK | 0.120% | 25.6% | 1321 |
| INSY@2013-05-02 | INSY | 0.117% | 25.0% | 1176 |
| LC@2014-12-11 | LC | -0.114% | -24.4% | 817 |
| NNBR@2004-02-06 | NNBR | 0.112% | 23.9% | 1153 |
| CWEI@2004-01-02 |  | 0.111% | 23.6% | 1340 |
| LTD@2004-01-02 |  | -0.110% | -23.5% | 2431 |
| MNK@2013-07-01 | MNK | 0.101% | 21.5% | 1302 |
| MRNA@2018-12-07 | MRNA | 0.100% | 21.2% | 523 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00623 | 199.7% | 1.2439% | 26.5% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.01661 | -64.0% | -1.0635% | -22.7% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01103 | -62.3% | -0.6870% | -14.6% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | -0.01742 | 35.7% | -0.6211% | -13.2% |  |
| 2020-02-25 | MRNA@2018-12-07 | MRNA | 0.02225 | 27.8% | 0.6187% | 13.2% |  |
| 2020-02-26 | CVM@2004-01-02 | CVM | 0.01768 | -33.8% | -0.5968% | -12.7% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | -0.01055 | -55.8% | 0.5880% | 12.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00770 | 76.3% | -0.5875% | -12.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00677 | -81.2% | -0.5494% | -11.7% | yes |
| 2018-11-08 | NNBR@2004-02-06 | NNBR | -0.01290 | -34.4% | 0.4435% | 9.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.14 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **45,110**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
