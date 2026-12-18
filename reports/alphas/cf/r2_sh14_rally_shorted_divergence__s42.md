# r2_sh14_rally_shorted_divergence__s42

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (s, l) = (42, 168), return window 42 sessions (plateau between 21 and 63).

Family SH, catalogue idea SH14; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.97 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.05 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 11% / -13% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.08 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 46% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / 1.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.77 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.43 | 0.38 |
| residual Sharpe after momentum and reversal | 0.97 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.79 |
| rank IC x 100 | 0.01 | -0.03 |
| IC t-stat | 0.08 | -0.24 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.60 |
| Sharpe, gross, best-net half-life | 0.97 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.97 | **0.97** | 0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.43 | 0.43 | -0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.04 | 0.17 | 0.03 | 0.04 | 0.12 | 0.01 | 0.01 | -0.17 | 0.03 | -0.10 | -0.16 | -0.23 | -0.14 | 0.03 | 0.19 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.95 | 0.43 | -2.28% | 2.54% | 20.1% |
| 2 | -0.85 | 0.46 | -1.01% | 1.31% | 10.4% |
| 5 | -0.42 | 0.58 | -0.50% | 0.95% | 7.5% |
| 10 | -0.23 | 0.61 | -0.28% | 0.75% | 6.0% |
| 20 | -0.16 | 0.56 | -0.19% | 0.60% | 4.8% |
| 40 | 0.11 | 0.73 | 0.14% | 0.50% | 4.0% |
| 60 | 0.40 | 0.97 | 0.50% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.02 | 0.01 | 0.08 | 0.10 | 0.08 | 0.10 | 0.08 | 0.06 | 0.06 | 0.03 | 0.01 | 0.03 | 0.03 | 0.09 | 0.09 | 0.04 | 0.02 | -0.01 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.01 | 1.99 | 1.43 | 0.90 | -1.42 | 1.99 | 1.43 |
| 2023 | 0.01 | -0.17 | -0.76 | -0.05 | -2.49 | -0.17 | -0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.97

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.25% against 1.21%).
- Against the market: long side -0.13% a year (Sharpe -0.10), short side 1.36% (Sharpe 0.98; positive = its names lagged the market); long share -11%. Raw: long 0.76%, short 0.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.36% | 0.39 | 0.32 |
| mid | 30% | 0.36% | 0.40 | 0.34 |
| high | 41% | 0.49% | 0.77 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.104% | -8.6% | 501 |
| SI@2019-11-07 | SI | 0.102% | 8.5% | 314 |
| CYTK@2004-04-29 | CYTK | 0.093% | 7.7% | 501 |
| SKYW@2004-01-02 | SKYW | -0.092% | -7.6% | 501 |
| FRC@2010-12-09 |  | 0.080% | 6.7% | 333 |
| ANF@2004-01-02 | ANF | -0.080% | -6.6% | 501 |
| PCT@2021-03-18 | PCT | -0.078% | -6.5% | 78 |
| DUOL@2021-07-28 | DUOL | -0.076% | -6.3% | 328 |
| GIII@2004-01-02 | GIII | -0.075% | -6.2% | 501 |
| INSW@2016-12-01 | INSW | 0.074% | 6.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00074 | 268.1% | -0.1980% | -8.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00094 | 198.9% | -0.1869% | -7.8% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00181 | 71.8% | 0.1302% | 5.4% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00114 | 82.5% | 0.0938% | 3.9% |  |
| 2023-01-23 | CPRX@2006-11-08 | CPRX | -0.00247 | -29.0% | 0.0717% | 3.0% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00130 | 50.6% | -0.0657% | -2.7% |  |
| 2023-03-21 | HAQ.U@2005-07-29 | ALT | 0.00120 | -54.7% | -0.0654% | -2.7% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00070 | 93.9% | 0.0653% | 2.7% |  |
| 2022-11-10 | ACVA@2021-03-24 | ACVA | -0.00247 | 24.8% | -0.0612% | -2.6% |  |
| 2022-08-22 | SGFY@2021-02-11 | SGFY | -0.00190 | 32.1% | -0.0609% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -66% of the gross P&L (11% of the absolute contributions); top 10 names: -85%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.62% against 0.51%).
- Against the market: long side -0.32% a year (Sharpe -0.15), short side 0.82% (Sharpe 0.38; positive = its names lagged the market); long share -64%. Raw: long 0.58%, short -0.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -90% | -0.46% | -0.58 | 0.32 |
| mid | 51% | 0.26% | 0.32 | 0.33 |
| high | 140% | 0.71% | 1.03 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANF@2004-01-02 | ANF | -0.090% | -17.8% | 501 |
| USM@2004-01-02 | USM | 0.074% | 14.6% | 501 |
| CUBI@2013-05-16 | CUBI | -0.073% | -14.4% | 501 |
| TPTX@2019-04-17 |  | -0.073% | -14.4% | 168 |
| PI@2016-07-21 | PI | -0.070% | -13.9% | 501 |
| SKYW@2004-01-02 | SKYW | -0.070% | -13.8% | 501 |
| UPST@2020-12-16 | UPST | 0.070% | 13.7% | 494 |
| GOSS@2019-02-08 | GOSS | -0.067% | -13.3% | 252 |
| ICPT@2012-10-11 |  | -0.065% | -12.8% | 481 |
| DB@2004-01-02 | DB | -0.065% | -12.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00102 | 118.4% | -0.1212% | -12.0% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00112 | 99.7% | -0.1115% | -11.1% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00119 | 92.9% | 0.1104% | 11.0% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00070 | 124.8% | 0.0878% | 8.7% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00087 | 97.0% | -0.0845% | -8.4% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00104 | 79.2% | -0.0827% | -8.2% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00072 | 109.2% | -0.0789% | -7.8% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00084 | 87.5% | 0.0739% | 7.3% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00102 | 71.8% | 0.0730% | 7.3% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00103 | 69.4% | 0.0717% | 7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.52 | 0.38 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **4,012**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
