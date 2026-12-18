# r2_in1_buy_scaled__ctr1_z

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; signed size ln((1 + bps) / 2), decayed over 40 sessions, z-scored.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.91 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.86 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 165% / 23% / 63% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 3.11 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0030 / -1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.66 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.66 |
| residual Sharpe after momentum and reversal | 0.91 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.59 |
| rank IC x 100 | 0.48 | -0.05 |
| IC t-stat | 3.11 | -0.46 |
| P&L t-stat, gross, unsmoothed | 2.18 | 1.98 |
| Sharpe, gross, best-net half-life | 0.87 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.37 |
| best-net half-life | 60 | 40 |
| style R² | 0.11 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.87 | **0.91** | 0.07 | -0.06 | 0.04 |
| unsmoothed (h0) | 0.73 | 0.81 | 0.05 | -0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.01 | 0.17 | -0.03 | -0.04 | 0.08 | 0.18 | 0.08 | 0.14 | -0.01 | -0.15 | -0.16 | -0.25 | -0.16 | 0.14 | 0.11 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.73 | -0.07% | 1.31% | 10.4% |
| 2 | 0.05 | 0.66 | 0.11% | 0.95% | 7.5% |
| 5 | 0.13 | 0.66 | 0.26% | 0.78% | 6.2% |
| 10 | 0.27 | 0.73 | 0.51% | 0.63% | 5.0% |
| 20 | 0.43 | 0.84 | 0.80% | 0.50% | 3.9% |
| 40 | 0.51 | 0.87 | 0.93% | 0.40% | 3.1% |
| 60 | 0.53 | 0.87 | 0.95% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.49 | 0.48 | 0.48 | 0.50 | 0.47 | 0.47 | 0.48 | 0.49 | 0.49 | 0.48 | 0.49 | 0.51 | 0.50 | 0.52 | 0.53 | 0.54 | 0.56 | 0.56 | 0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 0.93 | 0.63 | 1.25 | 0.58 | 0.80 | 0.52 |
| 2013 | 0.33 | -0.53 | -0.97 | -0.74 | -1.67 | -0.51 | -0.91 |
| 2014 | 1.11 | 0.34 | -0.13 | -0.45 | -1.42 | 0.55 | 0.10 |
| 2015 | 0.61 | 1.00 | 0.65 | 0.85 | 0.00 | 0.83 | 0.49 |
| 2016 | -0.25 | 1.38 | 1.01 | 0.33 | -0.36 | 1.36 | 1.00 |
| 2017 | 0.44 | 1.30 | 0.92 | 1.77 | 0.94 | 1.17 | 0.81 |
| 2018 | 0.04 | 0.43 | 0.03 | 0.10 | -0.79 | 0.39 | 0.02 |
| 2019 | 0.34 | 2.04 | 1.71 | 1.97 | 1.20 | 2.32 | 2.01 |
| 2020 | 0.10 | 1.81 | 1.50 | 2.23 | 1.63 | 1.71 | 1.41 |
| 2021 | 1.41 | -0.83 | -1.19 | -0.78 | -1.51 | -0.65 | -1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.87

- Top 1% of name-days: 165% of the gross P&L (23% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.42% against 1.57%).
- Against the market: long side 1.08% a year (Sharpe 0.60), short side 0.49% (Sharpe 0.26; positive = its names lagged the market); long share 69%. Raw: long 8.96%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.87% | 0.60 | 0.32 |
| mid | 4% | 0.06% | 0.04 | 0.30 |
| high | 41% | 0.64% | 0.60 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.174% | 11.0% | 2328 |
| BLNK@2018-02-14 | BLNK | 0.109% | 7.0% | 336 |
| MDCO@2004-01-02 |  | 0.106% | 6.7% | 2034 |
| MNK@2013-07-01 | MNK | 0.102% | 6.5% | 1302 |
| OPK@2007-06-13 | OPK | 0.091% | 5.8% | 1321 |
| TDG@2006-03-15 | TDG | 0.084% | 5.3% | 2517 |
| UPWK@2018-10-03 | UPWK | 0.083% | 5.3% | 568 |
| CWH@2016-10-07 | CWH | 0.083% | 5.3% | 1070 |
| TROX@2012-06-18 | TROX | 0.082% | 5.2% | 1658 |
| ITCI@2014-01-31 | ITCI | 0.080% | 5.1% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00832 | 199.7% | 1.6609% | 10.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00353 | 193.5% | 0.6829% | 4.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00668 | -81.2% | -0.5425% | -3.5% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00433 | 87.7% | 0.3802% | 2.4% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00716 | 47.8% | -0.3426% | -2.2% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00584 | -54.9% | 0.3204% | 2.0% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00612 | -49.8% | -0.3046% | -1.9% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.00792 | -36.0% | -0.2850% | -1.8% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00606 | 45.9% | 0.2783% | 1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00239 | 112.2% | 0.2680% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: 149% of the gross P&L (31% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.43% against 1.49%).
- Against the market: long side 0.91% a year (Sharpe 0.41), short side 0.59% (Sharpe 0.27; positive = its names lagged the market); long share 61%. Raw: long 8.78%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 1.15% | 0.74 | 0.32 |
| mid | 12% | 0.17% | 0.10 | 0.29 |
| high | 11% | 0.17% | 0.14 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.131% | 8.7% | 1302 |
| AVII@2004-01-02 | SRPT | 0.130% | 8.7% | 2328 |
| REXX@2007-07-25 | REXX | -0.112% | -7.5% | 839 |
| KOD@2018-10-04 | KOD | 0.097% | 6.5% | 504 |
| MDCO@2004-01-02 |  | 0.090% | 6.0% | 2034 |
| AAOI@2013-09-26 | AAOI | 0.079% | 5.3% | 1553 |
| MTDR@2012-02-02 | MTDR | -0.074% | -5.0% | 1992 |
| HIBB@2004-01-02 | HIBB | 0.073% | 4.9% | 2517 |
| ARVN@2018-09-27 | ARVN | 0.072% | 4.8% | 525 |
| TROX@2012-06-18 | TROX | 0.071% | 4.7% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00782 | 199.7% | 1.5616% | 10.5% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00950 | -62.3% | -0.5919% | -4.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00635 | 67.6% | 0.4291% | 2.9% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00833 | -44.1% | -0.3672% | -2.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00380 | 95.1% | 0.3608% | 2.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00427 | -81.2% | -0.3462% | -2.3% | yes |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.01901 | 18.1% | 0.3446% | 2.3% |  |
| 2020-07-29 | LTD@2004-01-02 | LB | -0.00857 | 35.4% | -0.3029% | -2.0% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.00842 | 35.7% | 0.3005% | 2.0% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.00753 | 39.3% | -0.2958% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.27 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **14,352**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
