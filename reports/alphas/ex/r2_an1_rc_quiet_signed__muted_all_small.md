# r2_an1_rc_quiet_signed__muted_all_small

As muted_all, ranks 1,001-2,000 only.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.78 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.93 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 28% / 31% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.66 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 3.99% |
| daily turnover | 7.2% |
| cost-model cost a year | 6.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.00% / 2.08% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.85 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.22 | 0.26 |
| residual Sharpe after momentum and reversal | 0.78 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.92 |
| rank IC x 100 | 0.03 | 0.15 |
| IC t-stat | 0.50 | 2.55 |
| P&L t-stat, gross, unsmoothed | 0.69 | 0.82 |
| Sharpe, gross, best-net half-life | 0.85 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 | 0.69 |
| best-net half-life | 20 | 40 |
| style R² | 0.05 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.85 | **0.78** | 0.05 | 0.10 | 0.01 |
| unsmoothed (h0) | 0.22 | 0.19 | 0.03 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.13 | 0.11 | -0.06 | 0.04 | 0.06 | 0.05 | -0.09 | 0.04 | -0.07 | -0.04 | -0.06 | -0.05 | -0.01 | 0.08 | 0.05 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.22 | -2.35% | 4.19% | 33.3% |
| 2 | 0.16 | 0.47 | 1.55% | 2.74% | 21.8% |
| 5 | 0.43 | 0.68 | 3.58% | 1.94% | 15.4% |
| 10 | 0.58 | 0.79 | 4.21% | 1.33% | 10.6% |
| 20 | 0.66 | 0.85 | 3.99% | 0.90% | 7.2% |
| 40 | 0.57 | 0.77 | 2.69% | 0.67% | 5.3% |
| 60 | 0.54 | 0.74 | 2.41% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.02 | 0.08 | 0.11 | 0.14 | 0.10 | 0.08 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.08 | 0.06 | 0.04 | 0.10 | 0.04 | 0.04 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 1.50 | 1.34 | -0.81 | -1.37 | 1.50 | 1.34 |
| 2013 | 0.19 | 2.04 | 1.73 | 1.40 | 0.72 | 2.04 | 1.73 |
| 2014 | 0.06 | 1.10 | 0.93 | 0.17 | -0.34 | 1.10 | 0.93 |
| 2015 | 0.33 | 1.58 | 1.37 | 0.88 | 0.52 | 1.58 | 1.37 |
| 2016 | 0.04 | 0.24 | 0.04 | 0.93 | 0.29 | 0.24 | 0.04 |
| 2017 | -0.05 | -1.23 | -1.39 | -0.06 | -0.49 | -1.23 | -1.39 |
| 2018 | -0.36 | 2.25 | 2.06 | -1.60 | -2.17 | 2.25 | 2.06 |
| 2019 | 0.02 | 1.10 | 0.89 | -0.85 | -1.23 | 1.10 | 0.89 |
| 2020 | 0.16 | -0.95 | -1.14 | 1.12 | 0.63 | -0.95 | -1.14 |
| 2021 | -0.19 | 2.01 | 1.82 | 0.78 | 0.33 | 2.01 | 1.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.85

- Top 1% of name-days: 53% of the gross P&L (28% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 5.48% against 5.14%).
- Against the market: long side 3.00% a year (Sharpe 0.48), short side 2.08% (Sharpe 0.35; positive = its names lagged the market); long share 59%. Raw: long 10.46%, short -5.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.87% | 0.51 | 0.34 |
| mid | 26% | 1.33% | 0.29 | 0.52 |
| high | 38% | 1.94% | 0.63 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IART@2004-01-02 | IART | 0.522% | 10.1% | 961 |
| OAS@2010-06-17 | OAS | 0.405% | 7.9% | 950 |
| WLL@2004-01-02 | WLL | 0.373% | 7.3% | 856 |
| ZYNE@2015-08-05 | ZYNE | -0.344% | -6.7% | 328 |
| AR@2013-10-10 | AR | 0.335% | 6.5% | 251 |
| KERX@2004-01-02 | KERX | 0.322% | 6.3% | 49 |
| PETD@2004-01-02 | PDCE | -0.321% | -6.2% | 2299 |
| ACHN@2006-10-26 | ACHN | 0.318% | 6.2% | 679 |
| GDP@2004-01-02 | GDP | -0.313% | -6.1% | 99 |
| ARWR@2004-09-03 | ARWR | 0.312% | 6.1% | 1134 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-06 | IART@2004-01-02 | IART | -0.27485 | -19.7% | 5.4159% | 10.5% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.05114 | 52.5% | -2.6850% | -5.2% |  |
| 2015-12-23 | OAS@2010-06-17 | OAS | -0.08158 | 19.9% | -1.6195% | -3.2% |  |
| 2019-09-09 | TPNL@2018-08-10 | PAYS | 0.07431 | -21.3% | -1.5862% | -3.1% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.02348 | 65.0% | -1.5253% | -3.0% |  |
| 2017-09-07 | GPRO@2014-06-26 | GPRO | 0.11382 | 12.4% | 1.4068% | 2.7% |  |
| 2014-10-13 | GDP@2004-01-02 | GDP | 0.04717 | -29.4% | -1.3852% | -2.7% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.02400 | -57.4% | 1.3771% | 2.7% |  |
| 2021-12-15 | OAC@2019-09-13 | HIMS | 0.08623 | 15.5% | 1.3327% | 2.6% |  |
| 2018-06-18 | ARWR@2004-09-03 | ARWR | 0.05446 | 24.0% | 1.3086% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: -131% of the gross P&L (12% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 2.78% against 1.95%).
- Against the market: long side 3.86% a year (Sharpe 0.54), short side -1.91% (Sharpe -0.24; positive = its names lagged the market); long share 198%. Raw: long 8.97%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | 2.29% | 0.41 | 0.14 |
| mid | -45% | -0.87% | -0.13 | 0.23 |
| high | 27% | 0.54% | 0.12 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.893% | -45.8% | 42 |
| SM@2004-01-02 | SM | -0.771% | -39.6% | 109 |
| CRZO@2004-01-02 | CRZO | 0.631% | 32.4% | 133 |
| ADNT@2016-10-31 | ADNT | 0.602% | 30.9% | 43 |
| DLPH@2017-12-05 | DLPH | -0.553% | -28.4% | 31 |
| ACHN@2006-10-26 | ACHN | 0.549% | 28.2% | 36 |
| SABR@2014-04-17 | SABR | -0.528% | -27.1% | 28 |
| MYGN@2004-01-02 | MYGN | -0.528% | -27.1% | 31 |
| FXCM@2010-12-02 | FXCM | 0.488% | 25.0% | 6 |
| ESPR@2013-06-26 | ESPR | 0.488% | 25.0% | 51 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.06221 | 130.4% | -8.1135% | -41.7% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.10737 | 54.5% | -5.8476% | -30.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.04962 | -87.3% | 4.3332% | 22.3% | yes |
| 2020-01-31 | ADNT@2016-10-31 | ADNT | 0.11908 | 33.1% | 3.9384% | 20.2% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.06235 | 59.8% | -3.7282% | -19.1% |  |
| 2020-04-29 | EAT@2004-01-02 | EAT | -0.09398 | 29.8% | -2.7989% | -14.4% |  |
| 2017-01-24 | ATI@2004-01-02 | ATI | -0.08928 | 31.1% | -2.7799% | -14.3% |  |
| 2015-12-23 | WLL@2004-01-02 | WLL | -0.14752 | 18.3% | -2.7045% | -13.9% |  |
| 2012-01-25 | NUVA@2004-05-13 | NUVA | 0.14141 | 19.0% | 2.6934% | 13.8% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.04489 | 57.4% | -2.5780% | -13.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.06 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **88,307**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
