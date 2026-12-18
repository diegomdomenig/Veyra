# r2_ow23_forced_vs_chosen_selling__mf_h21

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 21 sessions.

Family OW, catalogue idea OW23; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.70 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.91 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -101% / 23% / -36% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 0.73 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 10.6% |
| cost-model cost a year | 3.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.62% / -0.26% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.41.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.55 |
| best-gross half-life | 5 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | -0.32 |
| residual Sharpe after momentum and reversal | 0.70 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.78 |
| rank IC x 100 | 0.32 | -0.05 |
| IC t-stat | 0.73 | -0.14 |
| P&L t-stat, gross, unsmoothed | 0.46 | -0.47 |
| Sharpe, gross, best-net half-life | 0.70 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.29 |
| best-net half-life | 5 | 60 |
| style R² | 0.08 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.70 | **0.70** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.32 | 0.33 | -0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.05 | -0.04 | -0.01 | -0.07 | -0.09 | -0.02 | -0.00 | 0.04 | -0.02 | -0.02 | 0.09 | 0.19 | 0.04 | 0.02 | 0.08 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | 0.32 | -2.06% | 2.54% | 20.2% |
| 2 | -0.50 | 0.41 | -1.06% | 1.71% | 13.6% |
| 5 | -0.08 | 0.70 | -0.17% | 1.33% | 10.6% |
| 10 | -0.20 | 0.40 | -0.36% | 0.85% | 6.7% |
| 20 | -0.30 | 0.21 | -0.52% | 0.63% | 5.0% |
| 40 | -0.28 | 0.14 | -0.49% | 0.49% | 3.9% |
| 60 | -0.16 | 0.23 | -0.28% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.45 | 0.28 | 0.18 | 0.42 | 0.42 | 0.22 | -0.03 | -0.23 | 0.09 | 0.50 | 0.74 | 0.67 | 0.38 | 0.77 | 0.32 | 0.23 | 0.36 | 0.17 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.65 | 0.06 | -0.64 | -0.26 | -1.46 | 0.06 | -0.64 |
| 2023 | -0.11 | 1.57 | 0.65 | 1.26 | -0.21 | 1.57 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.70

- Top 1% of name-days: -101% of the gross P&L (23% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.72% against 1.40%).
- Against the market: long side 1.62% a year (Sharpe 1.03), short side -0.26% (Sharpe -0.13; positive = its names lagged the market); long share 119%. Raw: long 2.18%, short -0.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 1.33% | 1.03 | 0.28 |
| mid | -16% | -0.23% | -0.15 | 0.32 |
| high | 21% | 0.29% | 0.17 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | 0.253% | 18.1% | 308 |
| RXDX@2021-03-12 |  | -0.232% | -16.6% | 174 |
| MNDL@2013-06-12 | APPS | -0.227% | -16.2% | 435 |
| TMDX@2019-05-02 | TMDX | -0.205% | -14.6% | 475 |
| SQ@2015-11-19 | SQ | -0.202% | -14.5% | 475 |
| DOCN@2021-03-24 | DOCN | -0.190% | -13.6% | 412 |
| TPIC@2016-07-22 | TPIC | 0.156% | 11.1% | 420 |
| CUBI@2013-05-16 | CUBI | -0.144% | -10.3% | 475 |
| SPWRA@2008-09-30 | SPWR | 0.142% | 10.2% | 435 |
| CDNA@2014-07-17 | CDNA | 0.141% | 10.1% | 475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00346 | 165.7% | -0.5738% | -20.7% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00404 | 97.0% | -0.3924% | -14.1% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00398 | 79.2% | -0.3152% | -11.3% |  |
| 2023-10-13 | HRMY@2020-08-19 | HRMY | -0.00905 | -30.2% | 0.2739% | 9.9% |  |
| 2022-09-29 | RAD@2004-01-02 | RAD | -0.00771 | -28.0% | 0.2161% | 7.8% |  |
| 2023-08-02 | SPR@2006-11-21 | SPR | -0.00789 | -27.3% | 0.2154% | 7.8% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | -0.00391 | 51.2% | -0.1999% | -7.2% |  |
| 2023-10-24 | MEDP@2016-08-11 | MEDP | -0.01010 | 19.7% | -0.1988% | -7.2% |  |
| 2023-01-20 | SIVB@2004-01-02 | SIVB | -0.01174 | 16.6% | -0.1944% | -7.0% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00263 | 71.8% | -0.1888% | -6.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 250% of the gross P&L (26% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.87% against 0.69%).
- Against the market: long side -0.30% a year (Sharpe -0.16), short side 0.96% (Sharpe 0.39; positive = its names lagged the market); long share -46%. Raw: long -1.49%, short 2.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 221% | 1.53% | 1.15 | 0.23 |
| mid | -108% | -0.75% | -0.49 | 0.27 |
| high | -13% | -0.09% | -0.05 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 | RXDX | -0.253% | -36.5% | 144 |
| HRMY@2020-08-19 | HRMY | 0.237% | 34.2% | 336 |
| RAD@2004-01-02 | RAD | 0.232% | 33.4% | 213 |
| TUP@2004-01-02 | TUP | 0.218% | 31.5% | 218 |
| EPAM@2012-02-08 | EPAM | -0.213% | -30.7% | 414 |
| NOVA@2019-07-25 | NOVA | 0.196% | 28.3% | 414 |
| KRTX@2019-06-28 | KRTX | -0.195% | -28.2% | 395 |
| TMDX@2019-05-02 | TMDX | -0.186% | -26.8% | 414 |
| SZI@2004-05-12 | XPO | -0.183% | -26.4% | 414 |
| SQ@2015-11-19 | SQ | -0.182% | -26.3% | 414 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00360 | 165.7% | -0.5963% | -43.2% |  |
| 2023-10-13 | HRMY@2020-08-19 | HRMY | -0.01735 | -30.2% | 0.5247% | 38.1% |  |
| 2023-09-15 | PTCT@2013-06-20 | PTCT | -0.01185 | -29.8% | 0.3527% | 25.6% |  |
| 2022-09-29 | RAD@2004-01-02 | RAD | -0.01082 | -28.0% | 0.3031% | 22.0% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00388 | 71.8% | -0.2788% | -20.2% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | -0.00499 | 51.2% | -0.2554% | -18.5% |  |
| 2023-10-16 | HRMY@2020-08-19 | HRMY | -0.01736 | 13.2% | -0.2294% | -16.6% |  |
| 2022-07-15 | PINS@2019-04-18 | PINS | -0.01350 | 16.2% | -0.2184% | -15.8% |  |
| 2023-01-20 | SIVB@2004-01-02 | SIVB | -0.01140 | 16.6% | -0.1887% | -13.7% |  |
| 2022-10-04 | COMM@2013-10-25 | COMM | -0.01095 | 17.2% | -0.1878% | -13.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.29 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **1,898**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
