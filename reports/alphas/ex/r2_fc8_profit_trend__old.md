# r2_fc8_profit_trend__old

The mean of the three year-on-year changes of gross_profit_q / assets[1] before the latest one (the trend without the latest change).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.43 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 13% / 51% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 2.75 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / -0.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.13 |
| residual Sharpe after momentum and reversal | 0.43 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.16 |
| rank IC x 100 | 0.24 | 0.25 |
| IC t-stat | 2.75 | 2.67 |
| P&L t-stat, gross, unsmoothed | 1.23 | 0.40 |
| Sharpe, gross, best-net half-life | 0.48 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.43** | 0.04 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.35 | 0.08 | -0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.00 | 0.01 | -0.00 | 0.03 | 0.01 | 0.14 | -0.00 | 0.14 | -0.03 | 0.02 | -0.05 | -0.01 | -0.04 | 0.15 | 0.06 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.40 | 0.02% | 0.40% | 3.2% |
| 2 | 0.06 | 0.42 | 0.10% | 0.34% | 2.7% |
| 5 | 0.10 | 0.44 | 0.16% | 0.32% | 2.6% |
| 10 | 0.11 | 0.44 | 0.18% | 0.31% | 2.5% |
| 20 | 0.11 | 0.44 | 0.18% | 0.30% | 2.4% |
| 40 | 0.12 | 0.45 | 0.21% | 0.29% | 2.3% |
| 60 | 0.16 | 0.48 | 0.27% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.24 | 0.25 | 0.25 | 0.24 | 0.23 | 0.24 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.22 | 0.22 | 0.24 | 0.23 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 0.25 | -0.08 | 0.77 | 0.38 | 0.25 | -0.08 |
| 2013 | 0.17 | 0.41 | 0.02 | 0.59 | 0.13 | 0.41 | 0.02 |
| 2014 | 0.83 | 3.28 | 2.88 | 3.01 | 2.53 | 3.28 | 2.88 |
| 2015 | 0.56 | 0.86 | 0.50 | 0.25 | -0.21 | 0.86 | 0.50 |
| 2016 | 0.14 | -0.07 | -0.38 | -0.34 | -0.70 | -0.07 | -0.38 |
| 2017 | 0.53 | -0.02 | -0.33 | 0.26 | -0.10 | -0.02 | -0.33 |
| 2018 | -0.05 | 0.50 | 0.19 | -0.01 | -0.38 | 0.50 | 0.19 |
| 2019 | -0.26 | 0.41 | 0.04 | -0.72 | -1.19 | 0.41 | 0.04 |
| 2020 | -0.52 | -0.95 | -1.23 | -1.33 | -1.69 | -0.95 | -1.23 |
| 2021 | 0.35 | 1.25 | 0.98 | 2.00 | 1.65 | 1.25 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: 42% of the gross P&L (13% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.77% against 0.82%).
- Against the market: long side 1.27% a year (Sharpe 0.71), short side -0.45% (Sharpe -0.25; positive = its names lagged the market); long share 155%. Raw: long 9.14%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.08% | 0.09 | 0.31 |
| mid | 69% | 0.56% | 0.58 | 0.32 |
| high | 21% | 0.17% | 0.19 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.106% | 13.0% | 2285 |
| FLGT@2016-09-29 | FLGT | 0.071% | 8.7% | 442 |
| RUBI@2014-04-02 | MGNI | 0.071% | 8.7% | 795 |
| SPWRA@2008-09-30 | SPWR | 0.061% | 7.5% | 2205 |
| GPAC@2015-10-29 | PRPL | 0.056% | 6.9% | 442 |
| EXAS@2004-01-02 | EXAS | 0.049% | 6.0% | 1974 |
| SNAP@2017-03-02 | SNAP | 0.048% | 5.9% | 731 |
| ERTS@2004-01-02 | EA | -0.047% | -5.7% | 2517 |
| UARM@2005-11-18 | UA | 0.046% | 5.6% | 1490 |
| CRM@2004-06-23 | CRM | -0.046% | -5.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00193 | 151.2% | -0.2917% | -3.6% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00809 | -32.8% | 0.2648% | 3.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00191 | 130.0% | 0.2482% | 3.0% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | 0.00741 | -32.5% | -0.2407% | -3.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00171 | 134.8% | 0.2306% | 2.8% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00418 | 51.7% | 0.2161% | 2.7% |  |
| 2012-04-26 | NIHD@2004-01-02 | NIHD | 0.00841 | -23.2% | -0.1949% | -2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00112 | 170.8% | 0.1907% | 2.3% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00677 | -27.6% | -0.1866% | -2.3% |  |
| 2012-02-23 | GTI@2004-01-02 | GTI | -0.01267 | -14.1% | 0.1783% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 30% of the gross P&L (12% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.64% against 0.67%).
- Against the market: long side 1.28% a year (Sharpe 0.71), short side -0.62% (Sharpe -0.36; positive = its names lagged the market); long share 193%. Raw: long 9.15%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.09% | -0.10 | 0.31 |
| mid | 75% | 0.50% | 0.54 | 0.32 |
| high | 39% | 0.26% | 0.29 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.078% | 11.7% | 2285 |
| YELP@2012-03-02 | YELP | 0.061% | 9.2% | 1973 |
| GPAC@2015-10-29 | PRPL | 0.061% | 9.1% | 442 |
| FLGT@2016-09-29 | FLGT | 0.060% | 9.1% | 442 |
| LE@2014-04-07 | LE | 0.058% | 8.7% | 1653 |
| RUBI@2014-04-02 | MGNI | 0.058% | 8.7% | 795 |
| ETSY@2015-04-16 | ETSY | 0.056% | 8.5% | 1219 |
| EXAS@2004-01-02 | EXAS | 0.055% | 8.3% | 1972 |
| UNT@2004-01-02 | UNT | -0.055% | -8.2% | 1640 |
| SPWRA@2008-09-30 | SPWR | 0.050% | 7.5% | 2205 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00513 | 51.7% | 0.2651% | 4.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00170 | 151.2% | -0.2576% | -3.9% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00690 | -32.8% | 0.2261% | 3.4% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | 0.00673 | -32.5% | -0.2189% | -3.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00164 | 130.0% | 0.2134% | 3.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00145 | 134.8% | 0.1957% | 2.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00111 | 170.8% | 0.1902% | 2.9% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00595 | -27.6% | -0.1640% | -2.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00174 | 91.1% | 0.1589% | 2.4% |  |
| 2012-04-26 | NIHD@2004-01-02 | NIHD | 0.00670 | -23.2% | -0.1552% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.46 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **39,776**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
