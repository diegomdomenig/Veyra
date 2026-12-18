# r2_ea1_surp_firmz__shrink

EA1 with the firm's surprise std shrunk toward the trailing-year median scale (4 pseudo-observations; own std from at least 2 previous surprises); linear decay over 42 sessions.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.09 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -546% / 14% / -154% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 3.96 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0037 / 3.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.03 | 0.18 |
| residual Sharpe after momentum and reversal | 0.09 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.36 |
| rank IC x 100 | 0.26 | 0.30 |
| IC t-stat | 3.96 | 4.03 |
| P&L t-stat, gross, unsmoothed | 0.09 | 0.49 |
| Sharpe, gross, best-net half-life | 0.17 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **0.09** | 0.13 | -0.03 | 0.13 |
| unsmoothed (h0) | 0.03 | -0.01 | 0.09 | -0.03 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.14 | -0.18 | 0.03 | 0.01 | -0.08 | 0.29 | 0.06 | 0.02 | 0.17 | -0.13 | -0.10 | 0.07 | -0.01 | 0.07 | 0.18 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | 0.03 | -2.05% | 1.86% | 14.8% |
| 2 | -1.20 | -0.25 | -1.85% | 1.23% | 9.7% |
| 5 | -1.04 | -0.29 | -1.50% | 0.85% | 6.7% |
| 10 | -0.81 | -0.22 | -1.16% | 0.61% | 4.8% |
| 20 | -0.57 | -0.10 | -0.85% | 0.47% | 3.7% |
| 40 | -0.33 | 0.08 | -0.52% | 0.40% | 3.1% |
| 60 | -0.21 | 0.17 | -0.34% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.21 | 0.22 | 0.20 | 0.18 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.22 | 0.21 | 0.19 | 0.17 | 0.17 | 0.16 | 0.15 | 0.15 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -1.36 | -1.61 | -0.91 | -1.42 | -1.36 | -1.61 |
| 2013 | 0.33 | 1.08 | 0.49 | 2.70 | 0.93 | 1.08 | 0.49 |
| 2014 | 0.21 | 0.93 | 0.42 | 0.30 | -1.56 | 0.93 | 0.42 |
| 2015 | 0.71 | 1.57 | 1.17 | 2.28 | 0.95 | 1.57 | 1.17 |
| 2016 | 0.21 | -1.71 | -2.10 | -0.57 | -2.10 | -1.71 | -2.10 |
| 2017 | 0.38 | 0.84 | 0.41 | 0.87 | -0.78 | 0.84 | 0.41 |
| 2018 | 0.27 | 0.36 | -0.08 | -0.67 | -2.23 | 0.36 | -0.08 |
| 2019 | -0.30 | -1.90 | -2.36 | -2.51 | -3.97 | -1.90 | -2.36 |
| 2020 | -0.03 | -0.48 | -0.84 | -2.00 | -3.07 | -0.48 | -0.84 |
| 2021 | 0.85 | 2.61 | 2.33 | 2.26 | 1.08 | 2.61 | 2.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: -546% of the gross P&L (14% of the absolute contributions); top 10 names: -154%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.23% against 0.27%).
- Against the market: long side 0.30% a year (Sharpe 0.31), short side -0.05% (Sharpe -0.04; positive = its names lagged the market); long share 119%. Raw: long 7.97%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 109% | 0.29% | 0.28 | 0.34 |
| mid | 96% | 0.26% | 0.25 | 0.32 |
| high | -105% | -0.28% | -0.30 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.113% | -42.5% | 2409 |
| PEGA@2004-01-02 | PEGA | -0.091% | -33.9% | 2409 |
| NAV@2004-01-02 |  | -0.077% | -28.8% | 2302 |
| STMP@2004-01-02 |  | 0.061% | 22.7% | 2332 |
| SGMS@2004-01-02 | SGMS | -0.061% | -22.7% | 2366 |
| APOL@2004-01-02 |  | -0.055% | -20.6% | 1176 |
| MODI@2004-01-02 | MOD | 0.053% | 19.7% | 1966 |
| BF.B@2004-01-02 | BF.B | -0.044% | -16.4% | 2409 |
| OCZ@2010-04-23 | OCZ | -0.043% | -16.0% | 57 |
| NVAX@2004-01-02 | NVAX | -0.043% | -16.0% | 973 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.06568 | 17.6% | -1.1578% | -43.5% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04579 | -15.2% | 0.6951% | 26.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00285 | 199.7% | 0.5688% | 21.4% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.13424 | -4.0% | -0.5409% | -20.3% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04911 | 11.0% | -0.5399% | -20.3% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08862 | -5.0% | 0.4468% | 16.8% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.09056 | 4.6% | -0.4143% | -15.6% |  |
| 2012-06-19 | PEGA@2004-01-02 | PEGA | 0.06409 | 6.3% | 0.4027% | 15.1% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05210 | 7.6% | -0.3969% | -14.9% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05311 | 7.3% | -0.3892% | -14.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: -1813% of the gross P&L (15% of the absolute contributions); top 10 names: -379%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.04% against 0.06%).
- Against the market: long side 0.91% a year (Sharpe 0.60), short side -0.87% (Sharpe -0.52; positive = its names lagged the market); long share 2101%. Raw: long 8.59%, short -8.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -534% | -0.30% | -0.29 | 0.33 |
| mid | 99% | 0.06% | 0.05 | 0.32 |
| high | 535% | 0.30% | 0.28 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.145% | -256.3% | 1550 |
| AVII@2004-01-02 | SRPT | 0.084% | 148.3% | 1513 |
| PEGA@2004-01-02 | PEGA | -0.073% | -129.0% | 1490 |
| ADM@2004-01-02 | ADM | -0.070% | -123.7% | 1529 |
| AZZ@2004-01-02 | AZZ | -0.062% | -110.1% | 1434 |
| APOL@2004-01-02 |  | -0.056% | -98.6% | 748 |
| SCHN@2004-01-02 | SCHN | 0.054% | 95.8% | 1596 |
| MODI@2004-01-02 | MOD | 0.052% | 92.5% | 1169 |
| SIG@2004-11-16 | SIG | 0.052% | 91.5% | 1526 |
| HRB@2004-01-02 | HRB | -0.050% | -89.1% | 1561 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.09722 | 17.6% | -1.7137% | -303.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00512 | 199.7% | 1.0216% | 180.8% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03730 | -15.2% | 0.5662% | 100.2% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.13424 | -4.0% | -0.5409% | -95.7% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03890 | 11.0% | -0.4276% | -75.7% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05344 | 7.6% | -0.4071% | -72.0% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08072 | -5.0% | 0.4070% | 72.0% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05553 | 7.3% | -0.4069% | -72.0% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.08550 | 4.6% | -0.3912% | -69.2% |  |
| 2012-06-08 | MODI@2004-01-02 | MOD | 0.09722 | 3.8% | 0.3733% | 66.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.29 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **13,526**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
