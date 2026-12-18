# r2_fc8_profit_trend__seq

The part of the plain 8-quarter slope (__ols8) that the seasonal slope lacks: sum_j b_j (y[j] + y[j+4]) / 42, b = (1.5, 0.5, -0.5, -1.5) from the latest quarter (recent quarters against earlier ones within the year, over two years).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.69 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.83 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 14% / 10% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 2.77 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 2.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / -0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.61 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.47 | 0.38 |
| residual Sharpe after momentum and reversal | 0.69 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.66 |
| rank IC x 100 | 0.21 | 0.26 |
| IC t-stat | 2.77 | 3.04 |
| P&L t-stat, gross, unsmoothed | 1.55 | 1.23 |
| Sharpe, gross, best-net half-life | 0.78 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.27 |
| best-net half-life | 40 | 40 |
| style R² | 0.10 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.78 | **0.69** | 0.09 | 0.01 | 0.06 |
| unsmoothed (h0) | 0.47 | 0.35 | 0.10 | 0.01 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | -0.01 | 0.01 | 0.01 | -0.05 | 0.23 | -0.06 | 0.05 | 0.07 | -0.02 | -0.05 | -0.00 | -0.02 | 0.18 | 0.10 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.47 | -0.10% | 0.58% | 4.6% |
| 2 | -0.00 | 0.46 | -0.00% | 0.48% | 3.8% |
| 5 | 0.09 | 0.53 | 0.15% | 0.44% | 3.5% |
| 10 | 0.21 | 0.63 | 0.33% | 0.42% | 3.3% |
| 20 | 0.37 | 0.76 | 0.60% | 0.39% | 3.1% |
| 40 | 0.42 | 0.78 | 0.71% | 0.36% | 2.9% |
| 60 | 0.40 | 0.75 | 0.70% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.17 | 0.18 | 0.16 | 0.18 | 0.19 | 0.19 | 0.18 | 0.19 | 0.19 | 0.19 | 0.22 | 0.21 | 0.23 | 0.22 | 0.24 | 0.24 | 0.23 | 0.23 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 1.74 | 1.34 | 1.53 | 0.92 | 1.74 | 1.34 |
| 2013 | 0.53 | 2.28 | 1.79 | 2.01 | 1.28 | 2.28 | 1.79 |
| 2014 | 0.08 | 2.57 | 2.15 | 0.44 | -0.20 | 2.57 | 2.15 |
| 2015 | 0.26 | 1.23 | 0.78 | -0.18 | -0.78 | 1.23 | 0.78 |
| 2016 | 0.07 | 0.21 | -0.15 | -0.29 | -0.86 | 0.21 | -0.15 |
| 2017 | 0.38 | 0.73 | 0.37 | 0.64 | 0.04 | 0.73 | 0.37 |
| 2018 | -0.03 | 0.33 | -0.02 | 0.25 | -0.30 | 0.33 | -0.02 |
| 2019 | 0.06 | 0.94 | 0.54 | 1.31 | 0.76 | 0.94 | 0.54 |
| 2020 | -0.58 | -1.84 | -2.14 | -1.58 | -1.94 | -1.84 | -2.14 |
| 2021 | 0.65 | 1.43 | 1.14 | 1.89 | 1.44 | 1.43 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.78

- Top 1% of name-days: 40% of the gross P&L (14% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.36% against 1.32%).
- Against the market: long side 1.54% a year (Sharpe 0.90), short side -0.22% (Sharpe -0.13; positive = its names lagged the market); long share 117%. Raw: long 9.42%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.12% | 0.13 | 0.31 |
| mid | 55% | 0.73% | 0.73 | 0.33 |
| high | 35% | 0.47% | 0.52 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.088% | -6.6% | 2285 |
| NVCR@2015-10-02 | NVCR | 0.080% | 6.1% | 1051 |
| BR.Tw@2007-03-22 | BR | 0.068% | 5.1% | 2363 |
| FIC@2004-01-02 | FICO | 0.059% | 4.5% | 2295 |
| TJX@2004-01-02 | TJX | 0.058% | 4.4% | 2517 |
| GPS@2004-01-02 | GPS | -0.052% | -3.9% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.051% | 3.9% | 336 |
| NAV@2004-01-02 |  | 0.050% | 3.7% | 2167 |
| CRM@2004-06-23 | CRM | -0.049% | -3.7% | 2517 |
| RGEN@2004-01-02 | RGEN | -0.048% | -3.7% | 1792 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00999 | -27.6% | -0.2753% | -2.1% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00398 | 61.9% | 0.2467% | 1.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00247 | 91.1% | 0.2254% | 1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00148 | 134.8% | -0.1993% | -1.5% |  |
| 2012-04-02 | AVP@2004-01-02 | AVP | 0.01155 | 17.3% | 0.1992% | 1.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00229 | 85.3% | 0.1956% | 1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00126 | 151.2% | -0.1906% | -1.4% |  |
| 2012-02-22 | CHS@2004-01-02 | CHS | 0.01110 | 16.6% | 0.1846% | 1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00134 | 130.0% | -0.1740% | -1.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00138 | 124.5% | -0.1720% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: 74% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.77% against 0.73%).
- Against the market: long side 1.28% a year (Sharpe 0.76), short side -0.56% (Sharpe -0.35; positive = its names lagged the market); long share 177%. Raw: long 9.15%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.20% | -0.22 | 0.31 |
| mid | 58% | 0.42% | 0.43 | 0.33 |
| high | 69% | 0.51% | 0.59 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVCR@2015-10-02 | NVCR | 0.066% | 9.0% | 1051 |
| GME@2004-01-02 | GME | -0.063% | -8.7% | 2285 |
| MDR@2004-01-02 | MDR | 0.055% | 7.6% | 1435 |
| JOYG@2004-01-02 |  | 0.049% | 6.7% | 1340 |
| CHS@2004-01-02 | CHS | 0.048% | 6.6% | 1822 |
| STMP@2004-01-02 |  | -0.047% | -6.5% | 2072 |
| BR.Tw@2007-03-22 | BR | 0.046% | 6.3% | 2363 |
| BZH@2004-01-02 | BZH | -0.046% | -6.3% | 2119 |
| FIC@2004-01-02 | FICO | 0.044% | 6.0% | 2295 |
| BID@2004-01-02 |  | -0.044% | -6.0% | 1972 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00161 | 151.2% | -0.2442% | -3.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00187 | 124.5% | -0.2324% | -3.2% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00709 | -27.6% | -0.1953% | -2.7% |  |
| 2012-06-07 | MW@2004-01-02 | MW | -0.01004 | -18.9% | 0.1897% | 2.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00165 | 114.4% | -0.1890% | -2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00135 | 134.8% | -0.1822% | -2.5% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00282 | 61.9% | 0.1745% | 2.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00187 | 91.1% | 0.1702% | 2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00098 | 170.8% | 0.1670% | 2.3% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00491 | -32.8% | 0.1608% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.25 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **39,846**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
