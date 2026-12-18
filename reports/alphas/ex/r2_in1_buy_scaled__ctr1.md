# r2_in1_buy_scaled__ctr1

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; signed size ln((1 + bps) / 2): purchases above 1 bp of market cap count for, smaller ones against; decayed over 40 sessions.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.82 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.74 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 153% / 19% / 28% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 3.07 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.43% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.48 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.48 |
| residual Sharpe after momentum and reversal | 0.82 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.43 |
| rank IC x 100 | 0.44 | -0.07 |
| IC t-stat | 3.07 | -0.67 |
| P&L t-stat, gross, unsmoothed | 1.71 | 1.52 |
| Sharpe, gross, best-net half-life | 0.76 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.76 | **0.82** | 0.09 | -0.06 | 0.10 |
| unsmoothed (h0) | 0.56 | 0.63 | 0.05 | -0.07 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.05 | 0.17 | 0.01 | -0.04 | 0.02 | 0.23 | 0.14 | 0.15 | 0.02 | -0.19 | -0.20 | -0.27 | -0.21 | 0.16 | 0.17 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.56 | -0.49% | 1.21% | 9.6% |
| 2 | -0.14 | 0.51 | -0.24% | 0.88% | 6.9% |
| 5 | -0.04 | 0.53 | -0.07% | 0.72% | 5.7% |
| 10 | 0.10 | 0.61 | 0.16% | 0.59% | 4.7% |
| 20 | 0.23 | 0.68 | 0.38% | 0.48% | 3.8% |
| 40 | 0.33 | 0.74 | 0.51% | 0.39% | 3.1% |
| 60 | 0.37 | 0.76 | 0.57% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.44 | 0.43 | 0.45 | 0.46 | 0.45 | 0.45 | 0.46 | 0.48 | 0.46 | 0.46 | 0.47 | 0.51 | 0.49 | 0.52 | 0.54 | 0.53 | 0.51 | 0.52 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 0.65 | 0.23 | 1.26 | 0.33 | 0.65 | 0.23 |
| 2013 | 0.31 | -1.16 | -1.65 | -1.33 | -2.30 | -1.16 | -1.65 |
| 2014 | 1.14 | 0.96 | 0.48 | 0.06 | -0.88 | 0.96 | 0.48 |
| 2015 | 0.66 | 1.02 | 0.60 | 1.14 | 0.25 | 1.02 | 0.60 |
| 2016 | 0.10 | 0.39 | -0.04 | -0.01 | -0.86 | 0.39 | -0.04 |
| 2017 | 0.41 | 0.83 | 0.42 | 2.01 | 1.10 | 0.83 | 0.42 |
| 2018 | -0.19 | 0.87 | 0.43 | 0.12 | -0.83 | 0.87 | 0.43 |
| 2019 | 0.22 | 1.82 | 1.46 | 1.19 | 0.33 | 1.82 | 1.46 |
| 2020 | -0.01 | 1.69 | 1.40 | 1.82 | 1.19 | 1.69 | 1.40 |
| 2021 | 1.33 | -0.34 | -0.72 | -1.09 | -1.84 | -0.34 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.76

- Top 1% of name-days: 153% of the gross P&L (19% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.08% against 1.17%).
- Against the market: long side 0.75% a year (Sharpe 0.56), short side 0.43% (Sharpe 0.24; positive = its names lagged the market); long share 64%. Raw: long 8.62%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.72% | 0.59 | 0.33 |
| mid | -13% | -0.15% | -0.12 | 0.31 |
| high | 51% | 0.60% | 0.65 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.105% | 9.0% | 2328 |
| MNK@2013-07-01 | MNK | 0.088% | 7.5% | 1302 |
| BLNK@2018-02-14 | BLNK | 0.070% | 5.9% | 336 |
| TROX@2012-06-18 | TROX | 0.065% | 5.6% | 1658 |
| ORI@2004-01-02 | ORI | -0.058% | -5.0% | 2517 |
| MDCO@2004-01-02 |  | 0.057% | 4.9% | 2034 |
| OPK@2007-06-13 | OPK | 0.055% | 4.7% | 1321 |
| LC@2014-12-11 | LC | -0.055% | -4.7% | 819 |
| CAS@2004-01-02 | CAS | -0.053% | -4.5% | 794 |
| ITCI@2014-01-31 | ITCI | 0.053% | 4.5% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00427 | 199.7% | 0.8525% | 7.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00217 | 193.5% | 0.4202% | 3.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00542 | 76.3% | -0.4137% | -3.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00458 | -81.2% | -0.3720% | -3.2% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00294 | 87.7% | 0.2578% | 2.2% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00537 | 47.8% | -0.2567% | -2.2% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00449 | -54.9% | 0.2464% | 2.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00192 | 119.6% | 0.2293% | 2.0% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00335 | -64.1% | 0.2146% | 1.8% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00263 | 75.0% | 0.1975% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 124% of the gross P&L (25% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.96% against 0.97%).
- Against the market: long side 0.57% a year (Sharpe 0.31), short side 0.41% (Sharpe 0.19; positive = its names lagged the market); long share 58%. Raw: long 8.44%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 0.91% | 0.71 | 0.32 |
| mid | -6% | -0.06% | -0.04 | 0.31 |
| high | 12% | 0.11% | 0.11 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.092% | 9.6% | 1658 |
| ARVN@2018-09-27 | ARVN | 0.083% | 8.6% | 525 |
| MNK@2013-07-01 | MNK | 0.074% | 7.6% | 1302 |
| NVAX@2004-01-02 | NVAX | -0.072% | -7.5% | 985 |
| REXX@2007-07-25 | REXX | -0.065% | -6.7% | 839 |
| INSY@2013-05-02 | INSY | 0.063% | 6.5% | 1176 |
| TSLA@2010-06-29 | TSLA | 0.063% | 6.5% | 2517 |
| AXK@2004-01-02 | AXDX | 0.062% | 6.4% | 1302 |
| LC@2014-12-11 | LC | -0.060% | -6.2% | 819 |
| LTD@2004-01-02 |  | -0.059% | -6.1% | 2433 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00352 | 199.7% | 0.7026% | 7.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00522 | -81.2% | -0.4237% | -4.4% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00438 | 95.1% | 0.4166% | 4.3% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00560 | -64.0% | -0.3582% | -3.7% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00515 | -62.3% | -0.3208% | -3.3% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | -0.00474 | -55.8% | 0.2644% | 2.7% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00423 | 62.1% | -0.2625% | -2.7% |  |
| 2021-10-28 | LC@2014-12-11 | LC | -0.00773 | 33.0% | -0.2554% | -2.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00327 | 76.3% | -0.2496% | -2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00152 | 146.0% | -0.2213% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.26 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **14,324**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
