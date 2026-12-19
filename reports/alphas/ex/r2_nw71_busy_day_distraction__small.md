# r2_nw71_busy_day_distraction__small

Post-hoc: as main, small half only (market-cap rank > 1,000).

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.19 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.20 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 26% / 7% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 4.9% |
| cost-model cost a year | 3.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.24 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.24 |
| residual Sharpe after momentum and reversal | 0.19 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.19 |
| rank IC x 100 | 0.06 | 0.09 |
| IC t-stat | 1.22 | 1.72 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.71 |
| Sharpe, gross, best-net half-life | 0.24 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.24 | **0.19** | 0.16 | -0.03 | 0.04 |
| unsmoothed (h0) | 0.13 | 0.22 | 0.05 | -0.34 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | 0.02 | 0.03 | -0.04 | -0.00 | 0.20 | 0.03 | 0.03 | 0.09 | -0.04 | -0.04 | -0.05 | -0.03 | 0.06 | 0.05 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.13 | -5.42% | 6.52% | 51.7% |
| 2 | -0.38 | 0.09 | -3.04% | 3.54% | 28.1% |
| 5 | -0.35 | 0.05 | -2.22% | 2.26% | 17.9% |
| 10 | -0.34 | 0.00 | -1.73% | 1.50% | 11.9% |
| 20 | -0.19 | 0.10 | -0.82% | 0.99% | 7.9% |
| 40 | -0.03 | 0.23 | -0.13% | 0.72% | 5.7% |
| 60 | -0.01 | 0.24 | -0.02% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.02 | 0.04 | 0.02 | 0.02 | 0.01 | -0.01 | 0.03 | 0.03 | 0.02 | -0.01 | -0.02 | -0.03 | 0.00 | 0.01 | 0.01 | -0.05 | -0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.09 | -0.23 | 0.38 | -0.31 | 0.09 | -0.23 |
| 2013 | 0.00 | 1.33 | 1.08 | 0.38 | -0.57 | 1.33 | 1.08 |
| 2014 | 0.12 | -0.19 | -0.44 | -0.27 | -1.36 | -0.19 | -0.44 |
| 2015 | -0.07 | -1.27 | -1.57 | -1.52 | -2.21 | -1.27 | -1.57 |
| 2016 | 0.08 | 1.49 | 1.22 | 0.80 | 0.16 | 1.49 | 1.22 |
| 2017 | -0.23 | 1.50 | 1.26 | 0.57 | -0.11 | 1.50 | 1.26 |
| 2018 | 0.04 | 0.20 | -0.06 | -2.32 | -3.03 | 0.20 | -0.06 |
| 2019 | 0.29 | 1.05 | 0.83 | 1.67 | 1.06 | 1.05 | 0.83 |
| 2020 | 0.17 | -0.69 | -0.91 | 0.31 | -0.23 | -0.69 | -0.91 |
| 2021 | -0.03 | -0.97 | -1.19 | 0.65 | 0.13 | -0.97 | -1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.24

- Top 1% of name-days: 11% of the gross P&L (26% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.64% against 0.85%).
- Against the market: long side 0.81% a year (Sharpe 0.20), short side 0.05% (Sharpe 0.01; positive = its names lagged the market); long share 94%. Raw: long 8.67%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 194% | 1.64% | 0.71 | 0.54 |
| mid | -80% | -0.68% | -0.27 | 0.41 |
| high | -13% | -0.11% | -0.09 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.334% | -39.3% | 1847 |
| ARWR@2004-09-03 | ARWR | -0.256% | -30.2% | 1397 |
| PRTA@2012-12-21 | PRTA | 0.197% | 23.2% | 1893 |
| FCEL@2004-01-02 | FCEL | -0.186% | -21.9% | 271 |
| CPRX@2006-11-08 | CPRX | 0.171% | 20.2% | 35 |
| VNDA@2006-04-12 | VNDA | 0.159% | 18.7% | 2065 |
| MNK@2013-07-01 | MNK | 0.154% | 18.2% | 432 |
| ADPT@2014-06-25 | ADPT | 0.150% | 17.7% | 415 |
| SGMO@2004-01-02 | SGMO | 0.143% | 16.8% | 1805 |
| AGIO@2013-07-24 | AGIO | -0.141% | -16.7% | 1859 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00631 | 295.4% | -1.8647% | -22.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.02069 | 64.4% | 1.3321% | 15.7% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.10914 | 11.2% | 1.2200% | 14.4% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.07073 | -16.8% | 1.1859% | 14.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01014 | 95.9% | 0.9730% | 11.5% |  |
| 2017-08-09 | DVAX@2004-02-19 | DVAX | 0.10011 | -7.8% | -0.7783% | -9.2% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01043 | 72.9% | 0.7597% | 9.0% |  |
| 2017-08-10 | DVAX@2004-02-19 | DVAX | 0.09386 | -7.8% | -0.7367% | -8.7% |  |
| 2020-03-19 | RDNT@2007-02-14 | RDNT | 0.02166 | 33.4% | 0.7231% | 8.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00688 | 103.9% | 0.7148% | 8.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -136% of the gross P&L (15% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.56% against 1.35%).
- Against the market: long side -1.13% a year (Sharpe -0.14), short side 2.52% (Sharpe 0.30; positive = its names lagged the market); long share -82%. Raw: long 6.51%, short -5.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 144% | 1.94% | 0.28 | 0.54 |
| mid | 58% | 0.78% | 0.11 | 0.41 |
| high | -102% | -1.38% | -0.39 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.780% | 58.0% | 83 |
| CCXI@2012-02-08 | CCXI | 0.568% | 42.2% | 43 |
| ITEK@2015-02-18 | RCKT | 0.504% | 37.4% | 109 |
| RVNC@2014-02-06 | RVNC | -0.479% | -35.6% | 231 |
| ARIA@2004-01-02 | ARIA | 0.476% | 35.4% | 349 |
| VVUS@2004-01-02 | VVUS | -0.448% | -33.3% | 187 |
| ZFGN@2014-06-19 | ZFGN | -0.433% | -32.2% | 40 |
| AVII@2004-01-02 | SRPT | -0.428% | -31.8% | 362 |
| RDUS@2014-06-06 | RDUS | 0.407% | 30.2% | 267 |
| PTIE@2004-01-02 | SAVA | -0.404% | -30.0% | 57 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.08025 | 77.5% | -6.2220% | -46.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.04515 | 121.7% | 5.4928% | 40.9% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.08381 | -61.9% | 5.1918% | 38.6% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.05192 | 83.4% | 4.3294% | 32.2% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.06895 | 57.0% | 3.9298% | 29.2% |  |
| 2013-10-11 | ARIA@2004-01-02 | ARIA | -0.17693 | -21.3% | 3.7610% | 28.0% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.06541 | -50.7% | -3.3171% | -24.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.02968 | 103.9% | 3.0836% | 22.9% |  |
| 2012-09-24 | QSC@2004-01-02 | QCOR | 0.07207 | -36.7% | -2.6432% | -19.7% |  |
| 2012-11-07 | PLXS@2004-01-02 | PLXS | -0.09910 | -26.6% | 2.6404% | 19.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.10 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **82,035**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
