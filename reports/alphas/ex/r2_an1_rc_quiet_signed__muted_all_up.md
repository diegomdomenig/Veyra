# r2_an1_rc_quiet_signed__muted_all_up

Up leg of muted_all: unconfirmed upgrades only, every other universe name at 0 (ungated rank).

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.63 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.68 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 168% / 18% / 42% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0099 / 2.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.48% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.50 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.45 | 0.36 |
| residual Sharpe after momentum and reversal | 0.63 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.56 |
| rank IC x 100 | -0.01 | 0.22 |
| IC t-stat | -0.08 | 1.58 |
| P&L t-stat, gross, unsmoothed | 1.54 | 1.27 |
| Sharpe, gross, best-net half-life | 0.59 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.63 | **0.63** | -0.06 | 0.04 | 0.06 |
| unsmoothed (h0) | 0.45 | 0.35 | -0.04 | 0.11 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | -0.18 | 0.09 | -0.03 | 0.10 | -0.22 | -0.13 | -0.29 | 0.05 | 0.15 | 0.26 | 0.22 | 0.23 | -0.15 | 0.20 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | 0.45 | -2.28% | 3.10% | 24.6% |
| 2 | -0.84 | 0.18 | -1.82% | 1.97% | 15.6% |
| 5 | -0.70 | 0.19 | -1.32% | 1.43% | 11.3% |
| 10 | -0.42 | 0.35 | -0.69% | 1.01% | 8.0% |
| 20 | -0.07 | 0.58 | -0.10% | 0.69% | 5.5% |
| 40 | 0.09 | 0.63 | 0.13% | 0.50% | 4.0% |
| 60 | 0.11 | 0.59 | 0.16% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.05 | 0.01 | 0.01 | -0.05 | -0.07 | -0.14 | -0.17 | -0.19 | -0.18 | -0.21 | -0.26 | -0.23 | -0.23 | -0.16 | -0.09 | -0.02 | -0.02 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.89 | 1.44 | 0.85 | -0.50 | -2.09 | 1.39 | 0.83 |
| 2013 | 0.14 | 0.75 | 0.08 | 1.08 | -0.62 | 0.67 | 0.07 |
| 2014 | 0.18 | 0.84 | 0.34 | 1.10 | -0.42 | 0.80 | 0.34 |
| 2015 | 0.17 | 0.57 | 0.09 | 0.25 | -1.13 | 0.30 | -0.14 |
| 2016 | -0.04 | 0.20 | -0.30 | -0.85 | -2.32 | 0.58 | 0.14 |
| 2017 | -0.51 | 0.19 | -0.41 | 0.31 | -1.45 | -0.08 | -0.62 |
| 2018 | -0.59 | 1.61 | 0.97 | 0.90 | -0.79 | 1.57 | 1.00 |
| 2019 | -0.28 | 1.89 | 1.29 | 0.49 | -1.01 | 2.00 | 1.45 |
| 2020 | -0.16 | -1.76 | -2.19 | 0.67 | -0.31 | -1.66 | -2.05 |
| 2021 | 0.07 | 2.07 | 1.54 | 1.01 | -0.17 | 1.87 | 1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.63

- Top 1% of name-days: 168% of the gross P&L (18% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.94% against 0.88%).
- Against the market: long side 0.32% a year (Sharpe 0.19), short side 0.54% (Sharpe 0.53; positive = its names lagged the market); long share 37%. Raw: long 8.20%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.17% | 0.22 | 0.17 |
| mid | 7% | 0.06% | 0.06 | 0.31 |
| high | 74% | 0.65% | 0.43 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.087% | 9.9% | 1757 |
| ACHN@2006-10-26 |  | 0.062% | 7.1% | 1029 |
| AMD@2004-01-02 | AMD | 0.062% | 7.0% | 1532 |
| RIG@2004-01-02 | RIG | 0.060% | 6.8% | 1948 |
| TLRY@2018-07-19 | TLRY | 0.055% | 6.3% | 588 |
| ESV@2004-01-02 |  | -0.052% | -5.9% | 1658 |
| TCK@2006-06-29 | TECK | 0.050% | 5.7% | 2434 |
| STM@2004-01-02 | STM | 0.048% | 5.4% | 2517 |
| GPRO@2014-06-26 | GPRO | -0.047% | -5.4% | 1244 |
| DRI@2004-01-02 | DRI | 0.047% | 5.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-29 | ATHL@2013-08-02 | ATHL | 0.00955 | 24.8% | 0.2368% | 2.7% |  |
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.00977 | -23.7% | -0.2311% | -2.6% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00406 | -53.9% | -0.2186% | -2.5% |  |
| 2012-06-06 | TPX@2004-01-02 | TPX | 0.00436 | -48.7% | -0.2124% | -2.4% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00429 | -46.1% | -0.1982% | -2.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00264 | 74.1% | 0.1957% | 2.2% |  |
| 2021-12-21 | PTEN@2004-01-02 | PTEN | 0.01540 | 12.7% | 0.1949% | 2.2% |  |
| 2015-02-03 | ESPR@2013-06-26 | ESPR | 0.01223 | 15.6% | 0.1908% | 2.2% |  |
| 2020-11-09 | PKw@2016-12-13 | PK | 0.00446 | 40.3% | 0.1795% | 2.0% |  |
| 2019-08-20 | TPNL@2018-08-10 | PAYS | 0.01600 | 10.8% | 0.1734% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 575% of the gross P&L (38% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.16% against 1.06%).
- Against the market: long side 0.25% a year (Sharpe 0.09), short side 0.79% (Sharpe 0.49; positive = its names lagged the market); long share 24%. Raw: long 8.78%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.56% | 0.50 | 0.17 |
| mid | -18% | -0.19% | -0.12 | 0.27 |
| high | 65% | 0.69% | 0.33 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OAS@2010-06-17 | OAS | -0.119% | -11.3% | 1841 |
| CPE@2004-01-02 | CPE | -0.099% | -9.4% | 1374 |
| APA@2004-01-02 | APA | -0.098% | -9.3% | 2416 |
| X@2004-01-02 | X | -0.096% | -9.1% | 2437 |
| PTEN@2004-01-02 | PTEN | 0.093% | 8.8% | 2026 |
| RIMM@2004-01-02 | BB | 0.091% | 8.5% | 2227 |
| ALLO@2018-10-11 | ALLO | -0.090% | -8.5% | 531 |
| RCII@2004-01-02 | RCII | 0.088% | 8.3% | 2437 |
| EAT@2004-01-02 | EAT | 0.086% | 8.1% | 2437 |
| ACHN@2006-10-26 |  | 0.082% | 7.8% | 995 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.01425 | -46.1% | -0.6575% | -6.2% |  |
| 2021-08-27 | BILL@2019-12-12 | BILL | 0.02027 | 29.6% | 0.6010% | 5.7% |  |
| 2014-09-29 | ATHL@2013-08-02 | ATHL | 0.02025 | 24.8% | 0.5023% | 4.7% |  |
| 2015-10-06 | PMCS@2004-01-02 | PMCS | 0.01513 | 33.2% | 0.5018% | 4.7% |  |
| 2015-05-15 | NYLD@2013-07-17 | NYLD | 0.00989 | -48.8% | -0.4827% | -4.6% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | 0.01348 | -32.8% | -0.4415% | -4.2% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00896 | 48.1% | 0.4311% | 4.1% |  |
| 2016-04-29 | GLNG@2004-01-02 | GLNG | 0.01734 | -23.2% | -0.4030% | -3.8% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00744 | -53.9% | -0.4009% | -3.8% |  |
| 2021-08-05 | VNE@2018-07-02 | VNE | 0.01400 | 28.5% | 0.3988% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.23 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **88,363**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
