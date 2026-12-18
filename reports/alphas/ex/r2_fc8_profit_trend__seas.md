# r2_fc8_profit_trend__seas

Last year's seasonal shape: sum_j b_j y[j+4] / 42, b = (1.5, 0.5, -0.5, -1.5) (the seasons of the latest quarters strong, the next quarter's season weak, a year ago).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.58 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.62 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 13% / 14% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / -0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.50 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.08 |
| residual Sharpe after momentum and reversal | 0.58 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.52 |
| rank IC x 100 | 0.00 | 0.02 |
| IC t-stat | 0.04 | 0.29 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.28 |
| Sharpe, gross, best-net half-life | 0.61 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.61 | **0.58** | -0.03 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.18 | 0.15 | -0.02 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.07 | 0.02 | -0.01 | 0.05 | 0.03 | -0.03 | -0.10 | 0.13 | -0.09 | 0.03 | -0.02 | -0.03 | -0.04 | 0.06 | 0.05 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.18 | -0.53% | 0.55% | 4.4% |
| 2 | -0.28 | 0.18 | -0.43% | 0.46% | 3.6% |
| 5 | -0.17 | 0.27 | -0.26% | 0.43% | 3.4% |
| 10 | -0.03 | 0.38 | -0.05% | 0.40% | 3.2% |
| 20 | 0.14 | 0.53 | 0.21% | 0.38% | 3.0% |
| 40 | 0.24 | 0.61 | 0.40% | 0.36% | 2.8% |
| 60 | 0.25 | 0.61 | 0.43% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.03 | -0.02 | -0.02 | -0.00 | 0.01 | 0.01 | -0.00 | 0.01 | 0.01 | 0.02 | 0.04 | 0.04 | 0.04 | 0.04 | 0.06 | 0.06 | 0.04 | 0.04 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.02 | -0.35 | -0.10 | -0.66 | 0.01 | -0.36 |
| 2013 | 0.37 | 1.32 | 0.83 | 1.47 | 0.78 | 1.22 | 0.75 |
| 2014 | -0.05 | 2.22 | 1.74 | 0.18 | -0.52 | 2.28 | 1.83 |
| 2015 | 0.15 | 1.19 | 0.76 | -0.17 | -0.78 | 1.37 | 0.96 |
| 2016 | -0.11 | 0.57 | 0.19 | -0.08 | -0.66 | 0.51 | 0.15 |
| 2017 | -0.03 | -0.54 | -0.96 | -0.79 | -1.45 | -0.60 | -0.99 |
| 2018 | 0.08 | 1.24 | 0.89 | 0.83 | 0.30 | 1.34 | 1.02 |
| 2019 | -0.01 | 1.24 | 0.82 | 0.74 | 0.17 | 1.02 | 0.62 |
| 2020 | -0.48 | 0.20 | -0.09 | -0.47 | -0.86 | 0.18 | -0.10 |
| 2021 | 0.09 | -0.18 | -0.48 | 0.56 | 0.14 | -0.20 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.61

- Top 1% of name-days: 72% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.99% against 1.00%).
- Against the market: long side 1.21% a year (Sharpe 0.75), short side -0.20% (Sharpe -0.11; positive = its names lagged the market); long share 120%. Raw: long 9.07%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.04% | -0.04 | 0.31 |
| mid | 79% | 0.79% | 0.81 | 0.32 |
| high | 25% | 0.25% | 0.29 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | 0.085% | 8.5% | 2167 |
| NIHD@2004-01-02 | NIHD | -0.071% | -7.1% | 383 |
| BR.Tw@2007-03-22 | BR | 0.066% | 6.6% | 2363 |
| TJX@2004-01-02 | TJX | 0.059% | 5.9% | 2517 |
| SNAP@2017-03-02 | SNAP | 0.052% | 5.2% | 731 |
| MU@2004-01-02 | MU | -0.052% | -5.2% | 2308 |
| RUBI@2014-04-02 | MGNI | 0.052% | 5.1% | 795 |
| W@2014-10-02 | W | 0.050% | 5.0% | 1294 |
| FLDM@2011-02-10 | FLDM | -0.049% | -4.9% | 881 |
| CRM@2004-06-23 | CRM | -0.048% | -4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00163 | 151.2% | -0.2460% | -2.5% |  |
| 2012-04-26 | NIHD@2004-01-02 | NIHD | 0.01048 | -23.2% | -0.2427% | -2.4% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00838 | -27.6% | -0.2308% | -2.3% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00366 | 61.9% | 0.2266% | 2.3% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | 0.00654 | -32.5% | -0.2125% | -2.1% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00235 | 85.2% | 0.2000% | 2.0% |  |
| 2012-04-02 | AVP@2004-01-02 | AVP | 0.01089 | 17.3% | 0.1879% | 1.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00226 | 83.0% | -0.1874% | -1.9% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00546 | -32.8% | 0.1788% | 1.8% |  |
| 2012-07-24 | DV@2004-01-02 | DV | 0.00724 | -24.5% | -0.1775% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: 271% of the gross P&L (12% of the absolute contributions); top 10 names: 74%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.30% against 0.27%).
- Against the market: long side 0.90% a year (Sharpe 0.57), short side -0.63% (Sharpe -0.38; positive = its names lagged the market); long share 333%. Raw: long 8.77%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -165% | -0.44% | -0.50 | 0.31 |
| mid | 148% | 0.40% | 0.44 | 0.32 |
| high | 117% | 0.31% | 0.38 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | 0.069% | 25.8% | 2167 |
| MDR@2004-01-02 | MDR | 0.050% | 18.5% | 1435 |
| DV@2004-01-02 | ATGE | -0.050% | -18.5% | 2517 |
| BR.Tw@2007-03-22 | BR | 0.047% | 17.4% | 2363 |
| NIHD@2004-01-02 | NIHD | -0.046% | -17.2% | 383 |
| AUXL@2004-07-23 |  | -0.046% | -17.0% | 628 |
| JOYG@2004-01-02 |  | 0.045% | 16.9% | 1340 |
| CHS@2004-01-02 | CHS | 0.044% | 16.6% | 1822 |
| TASR@2004-01-02 | AXON | 0.044% | 16.3% | 2115 |
| TJX@2004-01-02 | TJX | 0.042% | 15.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00207 | 151.2% | -0.3125% | -11.7% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00752 | -32.8% | 0.2464% | 9.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00178 | 124.5% | -0.2222% | -8.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00167 | 114.4% | -0.1908% | -7.1% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00280 | 61.9% | 0.1735% | 6.5% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00625 | -27.6% | -0.1723% | -6.4% |  |
| 2012-06-07 | MW@2004-01-02 | MW | -0.00902 | -18.9% | 0.1703% | 6.4% |  |
| 2012-04-26 | NIHD@2004-01-02 | NIHD | 0.00729 | -23.2% | -0.1688% | -6.3% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | 0.00516 | -32.5% | -0.1677% | -6.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00177 | 91.1% | 0.1612% | 6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.12 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **49,254**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
