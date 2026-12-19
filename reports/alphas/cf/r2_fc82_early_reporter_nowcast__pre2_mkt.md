# r2_fc82_early_reporter_nowcast__pre2_mkt

__pre2 (exit two sessions before E_R, FC82 e); neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.87 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.86 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 32% / 13% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0121 / 1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | 2.31% |
| daily turnover | 17.4% |
| cost-model cost a year | 10.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 5.27% / -0.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 57% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.91.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 1.18 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.61 | 1.02 |
| residual Sharpe after momentum and reversal | 0.87 | 1.20 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 1.18 |
| rank IC x 100 | 0.09 | 0.23 |
| IC t-stat | 0.45 | 0.92 |
| P&L t-stat, gross, unsmoothed | 0.92 | 1.30 |
| Sharpe, gross, best-net half-life | 0.86 | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.84 |
| best-net half-life | 2 | 2 |
| style R² | 0.13 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.86 | **0.87** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.61 | 0.61 | -0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.09 | 0.17 | 0.17 | -0.02 | 0.04 | -0.07 | -0.05 | -0.07 | -0.04 | -0.16 | -0.19 | -0.14 | -0.20 | 0.16 | 0.13 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.61 | -0.59% | 3.49% | 27.7% |
| 2 | 0.43 | 0.86 | 2.31% | 2.19% | 17.4% |
| 5 | 0.18 | 0.58 | 0.83% | 1.72% | 13.7% |
| 10 | -0.05 | 0.34 | -0.19% | 1.39% | 11.0% |
| 20 | -0.19 | 0.02 | -0.74% | 0.58% | 4.6% |
| 40 | -0.17 | 0.02 | -0.63% | 0.45% | 3.6% |
| 60 | -0.19 | -0.02 | -0.73% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.06 | 0.14 | 0.23 | 0.19 | 0.38 | 0.28 | 0.29 | 0.24 | 0.10 | 0.18 | 0.10 | 0.23 | 0.36 | 0.45 | 0.25 | 0.16 | 0.15 | 0.13 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.28 | 0.75 | 0.32 | -0.54 | -1.27 | 0.75 | 0.32 |
| 2023 | 0.45 | 0.97 | 0.54 | 1.83 | 1.11 | 0.97 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.86

- Top 1% of name-days: 50% of the gross P&L (32% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 4.63% against 4.66%).
- Against the market: long side 5.27% a year (Sharpe 1.11), short side -0.62% (Sharpe -0.15; positive = its names lagged the market); long share 113%. Raw: long 7.83%, short -3.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.56% | 0.22 | 0.19 |
| mid | 3% | 0.14% | 0.05 | 0.19 |
| high | 85% | 3.96% | 1.22 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BYND@2019-05-02 | BYND | -0.742% | -15.9% | 310 |
| ZS@2018-03-16 | ZS | 0.664% | 14.3% | 217 |
| NFLX@2004-01-02 | NFLX | -0.662% | -14.2% | 42 |
| GIII@2004-01-02 | GIII | -0.659% | -14.1% | 227 |
| PD@2019-04-11 | PD | 0.534% | 11.5% | 225 |
| SMAR@2018-04-27 | SMAR | 0.522% | 11.2% | 221 |
| PATH@2021-04-21 | PATH | 0.506% | 10.9% | 167 |
| LOVE@2018-06-27 | LOVE | 0.476% | 10.2% | 173 |
| ASO@2020-10-02 | ASO | -0.466% | -10.0% | 165 |
| ESTC@2018-10-05 | ESTC | 0.442% | 9.5% | 222 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-04-20 | NFLX@2004-01-02 | NFLX | 0.02699 | -35.1% | -0.9479% | -10.2% |  |
| 2023-03-16 | PATH@2021-04-21 | PATH | 0.05074 | 17.6% | 0.8941% | 9.7% |  |
| 2023-12-07 | CXM@2021-06-23 | CXM | 0.02593 | -33.5% | -0.8679% | -9.4% |  |
| 2022-03-17 | PD@2019-04-11 | PD | 0.03685 | 20.9% | 0.7686% | 8.3% |  |
| 2022-08-26 | AFRM@2021-01-13 | AFRM | -0.03313 | -21.3% | 0.7065% | 7.6% |  |
| 2022-09-09 | ZS@2018-03-16 | ZS | 0.02987 | 21.9% | 0.6536% | 7.1% |  |
| 2022-09-06 | BBBY@2004-01-02 | BBBY | -0.03412 | -18.4% | 0.6287% | 6.8% |  |
| 2023-09-07 | PHR@2019-07-18 | PHR | 0.02573 | -22.1% | -0.5689% | -6.1% |  |
| 2023-12-06 | PHR@2019-07-18 | PHR | 0.02673 | 21.2% | 0.5671% | 6.1% |  |
| 2023-09-08 | RH@2012-11-02 | RH | -0.03545 | -15.6% | 0.5540% | 6.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: 18% of the gross P&L (18% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 2.77% against 3.04%).
- Against the market: long side 4.65% a year (Sharpe 1.01), short side -1.62% (Sharpe -0.37; positive = its names lagged the market); long share 154%. Raw: long 4.53%, short -1.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.92% | 0.47 | 0.17 |
| mid | -5% | -0.16% | -0.06 | 0.17 |
| high | 75% | 2.28% | 0.71 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PATH@2021-04-21 | PATH | 1.021% | 33.6% | 131 |
| BBBY@2004-01-02 | BBBY | 0.891% | 29.3% | 28 |
| DSW@2005-06-29 | DBI | -0.748% | -24.6% | 168 |
| BYND@2019-05-02 | BYND | -0.633% | -20.9% | 128 |
| GME@2004-01-02 | GME | -0.624% | -20.5% | 215 |
| AI@2020-12-09 | AI | 0.537% | 17.7% | 118 |
| ASAN@2020-09-30 | ASAN | 0.521% | 17.2% | 118 |
| AMBA@2012-10-10 | AMBA | -0.482% | -15.9% | 140 |
| AVAV@2007-01-23 | AVAV | -0.478% | -15.7% | 189 |
| SMAR@2018-04-27 | SMAR | -0.467% | -15.4% | 172 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-16 | PATH@2021-04-21 | PATH | 0.08317 | 17.6% | 1.4658% | 24.3% |  |
| 2022-06-02 | CHWY@2019-06-14 | CHWY | -0.04035 | 24.2% | -0.9775% | -16.2% |  |
| 2022-09-06 | BBBY@2004-01-02 | BBBY | -0.04765 | -18.4% | 0.8779% | 14.5% |  |
| 2022-08-26 | AFRM@2021-01-13 | AFRM | -0.04046 | -21.3% | 0.8628% | 14.3% |  |
| 2022-08-29 | BBBY@2004-01-02 | BBBY | -0.02967 | 24.8% | -0.7349% | -12.2% |  |
| 2022-06-02 | COUP@2016-10-06 | COUP | 0.07977 | 9.1% | 0.7246% | 12.0% |  |
| 2022-03-15 | CODX@2017-07-12 | CODX | 0.05521 | 13.1% | 0.7244% | 12.0% |  |
| 2022-08-31 | BBBY@2004-01-02 | BBBY | -0.03363 | -21.3% | 0.7166% | 11.9% |  |
| 2023-03-13 | HQY@2014-07-31 | HQY | 0.04644 | -15.0% | -0.6958% | -11.5% |  |
| 2023-05-25 | MNDL@2013-06-12 | APPS | -0.01599 | -43.0% | 0.6871% | 11.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.08 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **7,050**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
