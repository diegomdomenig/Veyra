# r2_fq89_believable_earnings_composite__conf_xmains

Doubt test: the confirmation items (variant c) at equal FQ2, FQ86 and FQ88 mains, rank residual.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.19** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.02 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.21 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -118% / 11% / -5% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.26 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -2.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.57 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / -0.44% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.19 | -0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.19 | -0.05 |
| residual Sharpe after momentum and reversal | 0.02 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.21 | -0.05 |
| rank IC x 100 | -0.20 | -0.13 |
| IC t-stat | -2.26 | -1.26 |
| P&L t-stat, gross, unsmoothed | -0.57 | -0.16 |
| Sharpe, gross, best-net half-life | -0.21 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.31 |
| best-net half-life | 10 | 10 |
| style R² | 0.52 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.19 | **0.02** | -0.17 | -0.03 | 0.18 |
| unsmoothed (h0) | -0.19 | 0.02 | -0.17 | -0.03 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.06 | -0.33 | -0.08 | 0.05 | -0.15 | -0.40 | 0.06 | -0.49 | 0.06 | 0.36 | 0.33 | 0.36 | 0.47 | -0.35 | 0.52 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | -0.19 | -0.97% | 0.38% | 3.0% |
| 2 | -0.52 | -0.22 | -0.95% | 0.31% | 2.5% |
| 5 | -0.51 | -0.21 | -0.92% | 0.29% | 2.3% |
| 10 | -0.50 | -0.21 | -0.91% | 0.28% | 2.2% |
| 20 | -0.52 | -0.23 | -0.94% | 0.27% | 2.1% |
| 40 | -0.55 | -0.27 | -0.98% | 0.26% | 2.0% |
| 60 | -0.56 | -0.27 | -0.99% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.19 | -0.19 | -0.19 | -0.19 | -0.19 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.27 | -0.28 | 0.27 | -0.28 | 0.25 | -0.21 |
| 2013 | 0.21 | 1.15 | 0.62 | 1.15 | 0.62 | 0.95 | 0.51 |
| 2014 | 0.22 | 0.50 | -0.01 | 0.50 | -0.01 | 0.55 | 0.12 |
| 2015 | -0.31 | -1.63 | -2.10 | -1.63 | -2.10 | -1.65 | -2.06 |
| 2016 | 0.03 | 1.02 | 0.64 | 1.02 | 0.64 | 0.89 | 0.56 |
| 2017 | -0.39 | -1.19 | -1.55 | -1.19 | -1.55 | -1.19 | -1.50 |
| 2018 | -0.17 | -0.16 | -0.55 | -0.16 | -0.55 | -0.11 | -0.44 |
| 2019 | -0.55 | -1.20 | -1.58 | -1.20 | -1.58 | -1.30 | -1.62 |
| 2020 | -1.15 | -2.15 | -2.41 | -2.15 | -2.41 | -2.05 | -2.27 |
| 2021 | 0.29 | 1.75 | 1.52 | 1.75 | 1.52 | 1.74 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.19

- Top 1% of name-days: -118% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.38% against -0.34%).
- Against the market: long side 0.06% a year (Sharpe 0.05), short side -0.40% (Sharpe -0.32; positive = its names lagged the market); long share -19%. Raw: long 7.93%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -93% | 0.32% | 0.37 | 0.31 |
| mid | 63% | -0.21% | -0.24 | 0.33 |
| high | 130% | -0.44% | -0.46 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.073% | -21.6% | 2285 |
| CD@2004-01-02 | CAR | 0.054% | -16.0% | 2505 |
| EXAS@2004-01-02 | EXAS | -0.053% | 15.6% | 2371 |
| STRP@2013-08-01 |  | 0.052% | -15.4% | 565 |
| TSLA@2010-06-29 | TSLA | -0.052% | 15.3% | 2368 |
| NVDA@2004-01-02 | NVDA | -0.050% | 14.6% | 2517 |
| MPWR@2004-11-19 | MPWR | -0.050% | 14.6% | 2391 |
| BOOT@2014-10-30 | BOOT | -0.046% | 13.5% | 1471 |
| PHM@2004-01-02 | PHM | 0.043% | -12.7% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.043% | -12.6% | 2336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00134 | 172.2% | -0.2309% | 6.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00119 | 170.8% | -0.2038% | 6.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00128 | 151.2% | 0.1942% | -5.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00133 | 134.8% | 0.1791% | -5.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00170 | 97.6% | -0.1656% | 4.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00153 | 103.9% | 0.1592% | -4.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00132 | 112.4% | 0.1484% | -4.4% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00137 | 108.3% | 0.1482% | -4.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00133 | 92.7% | 0.1233% | -3.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00125 | 96.0% | -0.1204% | 3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.09 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **89,483**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
