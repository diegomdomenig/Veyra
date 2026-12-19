# r2_nw78_same_article_laggard__big_lag

As main, events where the laggard's market cap at the close of k is above the leader's.

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.00 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.10 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 224% / 45% / -213% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.10 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.3892 / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.91 |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -1.91% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.44% / -0.60% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | -0.09 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.01 | -0.15 |
| residual Sharpe after momentum and reversal | -0.00 | -0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | -0.04 |
| rank IC x 100 | -0.03 | -0.01 |
| IC t-stat | -0.10 | -0.04 |
| P&L t-stat, gross, unsmoothed | -0.02 | -0.48 |
| Sharpe, gross, best-net half-life | -0.46 | -0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 | -0.68 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.05 | **-0.00** | -0.06 | 0.11 | 0.01 |
| unsmoothed (h0) | -0.01 | -0.08 | -0.04 | 0.18 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.03 | 0.05 | -0.17 | 0.21 | -0.00 | -0.04 | -0.07 | -0.01 | -0.06 | -0.05 | 0.04 | -0.02 | 0.04 | 0.01 | 0.07 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | -0.01 | -8.64% | 8.39% | 66.6% |
| 2 | -0.91 | 0.05 | -4.36% | 4.34% | 34.4% |
| 5 | -0.89 | -0.17 | -3.42% | 2.53% | 20.1% |
| 10 | -0.98 | -0.40 | -3.16% | 1.62% | 12.9% |
| 20 | -0.95 | -0.49 | -2.66% | 1.04% | 8.2% |
| 40 | -0.87 | -0.48 | -2.15% | 0.70% | 5.5% |
| 60 | -0.82 | -0.46 | -1.91% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.02 | -0.35 | -0.45 | -0.19 | -0.19 | -0.02 | 0.18 | 0.52 | 0.27 | 0.01 | -0.02 | 0.06 | -0.13 | -0.19 | -0.27 | -0.34 | -0.20 | 0.27 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.48 | -0.80 | 0.00 | -1.84 | 1.15 | 0.74 |
| 2013 | -0.23 | 0.95 | -0.51 | -0.01 | -2.09 | 0.57 | 0.09 |
| 2014 | -0.47 | -1.42 | -2.66 | -1.67 | -3.41 | -1.00 | -1.43 |
| 2015 | -0.29 | -0.38 | -1.42 | -0.38 | -2.07 | -2.36 | -2.79 |
| 2016 | -0.48 | -0.55 | -1.71 | -0.99 | -2.94 | -0.08 | -0.57 |
| 2017 | 0.53 | 0.99 | -0.38 | 0.03 | -1.95 | -0.44 | -0.85 |
| 2018 | -0.91 | 0.65 | -0.30 | 1.93 | 0.39 | -0.00 | -0.35 |
| 2019 | 0.04 | -0.71 | -1.92 | -1.00 | -3.12 | -1.82 | -2.17 |
| 2020 | 0.61 | -0.62 | -1.13 | 0.37 | -0.35 | -1.50 | -1.74 |
| 2021 | 0.86 | 1.62 | 0.74 | 0.73 | -0.67 | 1.20 | 0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.05

- Top 1% of name-days: 224% of the gross P&L (45% of the absolute contributions); top 10 names: -213%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.45% against 0.22%).
- Against the market: long side 0.15% a year (Sharpe 0.04), short side 0.34% (Sharpe 0.08; positive = its names lagged the market); long share 31%. Raw: long 7.98%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 329% | 0.72% | 0.38 | 0.19 |
| mid | 123% | 0.27% | 0.15 | 0.19 |
| high | -352% | -0.77% | -0.17 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BA@2004-01-02 | BA | -0.839% | -381.1% | 2480 |
| ZM@2019-04-18 | ZM | -0.421% | -191.3% | 437 |
| SYY@2004-01-02 | SYY | 0.369% | 167.9% | 2480 |
| DALw@2007-04-26 | DAL | 0.343% | 155.6% | 2480 |
| APO@2011-03-30 | APO | 0.319% | 145.1% | 558 |
| TWTR@2013-11-07 | TWTR | -0.292% | -132.7% | 1775 |
| GE@2004-01-02 | GE | 0.280% | 127.4% | 2480 |
| TSLA@2010-06-29 | TSLA | -0.237% | -107.6% | 2480 |
| VTIQ@2018-06-11 | NKLA | 0.216% | 98.4% | 270 |
| VAC@2011-11-22 | VAC | -0.208% | -94.7% | 2253 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.10834 | 40.8% | -4.4186% | -201.0% |  |
| 2020-03-25 | APO@2011-03-30 | APO | 0.09836 | 26.2% | 2.5808% | 117.4% |  |
| 2020-03-18 | DALw@2007-04-26 | DAL | -0.09887 | -26.0% | 2.5699% | 116.9% |  |
| 2020-03-11 | BA@2004-01-02 | BA | 0.13064 | -18.2% | -2.3712% | -107.9% |  |
| 2020-03-25 | SYY@2004-01-02 | SYY | 0.12408 | 17.1% | 2.1232% | 96.6% |  |
| 2020-03-12 | BA@2004-01-02 | BA | 0.10391 | -18.1% | -1.8816% | -85.6% |  |
| 2021-01-26 | VTIQ@2018-06-11 | NKLA | 0.07294 | 23.6% | 1.7232% | 78.4% |  |
| 2020-04-06 | BWA@2004-01-02 | BWA | -0.09270 | 16.2% | -1.4979% | -68.1% |  |
| 2020-04-21 | LHCG@2005-06-09 | LHCG | 0.20279 | -7.2% | -1.4675% | -66.8% |  |
| 2020-03-26 | SYY@2004-01-02 | SYY | 0.08362 | 17.2% | 1.4343% | 65.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: -54% of the gross P&L (45% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.25% against -0.03%).
- Against the market: long side 2.02% a year (Sharpe 0.40), short side -1.92% (Sharpe -0.41; positive = its names lagged the market); long share 2158%. Raw: long 8.93%, short -8.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1873% | 0.65% | 0.28 | 0.19 |
| mid | -323% | 0.11% | 0.05 | 0.17 |
| high | 2296% | -0.79% | -0.13 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APO@2011-03-30 | APO | 1.024% | -2960.0% | 487 |
| BA@2004-01-02 | BA | -0.824% | 2381.0% | 2112 |
| ZM@2019-04-18 | ZM | -0.565% | 1633.5% | 386 |
| CLF@2004-01-02 | CLF | -0.552% | 1595.9% | 1867 |
| SYY@2004-01-02 | SYY | 0.511% | -1476.4% | 2112 |
| DALw@2007-04-26 | DAL | 0.466% | -1346.9% | 2112 |
| TSLA@2010-06-29 | TSLA | -0.419% | 1210.4% | 2112 |
| LLY@2004-01-02 | LLY | -0.411% | 1188.4% | 2112 |
| AMZN@2004-01-02 | AMZN | 0.398% | -1151.0% | 2112 |
| GE@2004-01-02 | GE | 0.379% | -1093.9% | 2112 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-25 | APO@2011-03-30 | APO | 0.17793 | 26.2% | 4.6684% | -1350.6% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.11079 | 40.8% | -4.5184% | 1307.2% |  |
| 2021-02-25 | CLF@2004-01-02 | CLF | 0.25534 | -14.7% | -3.7622% | 1088.4% |  |
| 2020-04-08 | NAV@2004-01-02 | NAV | 0.29991 | 11.4% | 3.4300% | -992.3% |  |
| 2020-03-09 | BA@2004-01-02 | BA | 0.23149 | -13.4% | -3.1026% | 897.6% |  |
| 2020-05-18 | CDNA@2014-07-17 | CDNA | -0.39845 | 7.8% | -3.0886% | 893.5% |  |
| 2020-03-25 | SYY@2004-01-02 | SYY | 0.17374 | 17.1% | 2.9730% | -860.1% |  |
| 2020-03-24 | APO@2011-03-30 | APO | 0.17759 | 15.5% | 2.7460% | -794.4% |  |
| 2020-03-18 | DALw@2007-04-26 | DAL | -0.09627 | -26.0% | 2.5024% | -724.0% |  |
| 2020-03-11 | BA@2004-01-02 | BA | 0.13011 | -18.2% | -2.3615% | 683.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.01 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **86,669**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
