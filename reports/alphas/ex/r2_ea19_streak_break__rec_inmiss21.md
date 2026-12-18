# r2_ea19_streak_break__rec_inmiss21

EA19 record reading among misses only (see __rec_inmiss); held 21 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.12** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.11 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.02 / -0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 213% / 29% / 167% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.06 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 12% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.55 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -2.38 |
| annual return, net of 5 bps | -1.51% |
| daily turnover | 14.8% |
| cost-model cost a year | 12.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.92% / -1.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.17 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.17 | -0.07 |
| residual Sharpe after momentum and reversal | 0.11 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | 0.01 |
| rank IC x 100 | -0.00 | -0.00 |
| IC t-stat | -0.06 | -0.02 |
| P&L t-stat, gross, unsmoothed | -0.55 | -0.23 |
| Sharpe, gross, best-net half-life | 0.12 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.20 |
| best-net half-life | 2 | 2 |
| style R² | 0.03 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.12 | **0.11** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.17 | -0.17 | -0.04 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.07 | 0.11 | -0.08 | 0.01 | 0.08 | 0.02 | -0.02 | 0.01 | -0.05 | 0.01 | 0.02 | -0.07 | 0.01 | 0.02 | 0.03 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | -0.17 | -4.48% | 3.16% | 25.1% |
| 2 | -0.33 | 0.12 | -1.51% | 1.87% | 14.8% |
| 5 | -0.50 | -0.05 | -1.48% | 1.12% | 8.9% |
| 10 | -0.47 | -0.09 | -1.16% | 0.71% | 5.7% |
| 20 | -0.39 | -0.07 | -0.84% | 0.49% | 3.9% |
| 40 | -0.42 | -0.12 | -0.84% | 0.38% | 3.0% |
| 60 | -0.47 | -0.18 | -0.90% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.01 | -0.05 | -0.06 | -0.04 | -0.05 | -0.04 | -0.07 | -0.02 | -0.09 | -0.08 | -0.05 | -0.08 | -0.11 | -0.09 | -0.11 | -0.09 | -0.08 | -0.14 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.47 | -0.49 | -0.85 | -1.21 | -1.79 | -0.49 | -0.85 |
| 2014 | -0.10 | -0.58 | -1.45 | -1.29 | -2.31 | -0.58 | -1.45 |
| 2015 | 0.22 | 0.76 | 0.21 | 0.26 | -0.73 | 0.76 | 0.21 |
| 2016 | 0.07 | -1.60 | -2.26 | -1.74 | -2.45 | -1.60 | -2.26 |
| 2017 | 0.06 | 1.02 | 0.73 | 0.94 | 0.69 | 1.02 | 0.73 |
| 2018 | 0.01 | 0.54 | -0.01 | -0.25 | -1.07 | 0.54 | -0.01 |
| 2019 | 0.05 | 0.39 | -0.22 | 0.26 | -0.58 | 0.39 | -0.22 |
| 2020 | -0.05 | 0.81 | 0.38 | -0.78 | -1.25 | 0.81 | 0.38 |
| 2021 | -0.07 | -1.18 | -1.65 | -0.48 | -1.14 | -1.18 | -1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.12

- Top 1% of name-days: 213% of the gross P&L (29% of the absolute contributions); top 10 names: 167%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.08% against 0.55%).
- Against the market: long side 1.92% a year (Sharpe 0.42), short side -1.32% (Sharpe -0.39; positive = its names lagged the market); long share 320%. Raw: long 6.10%, short -5.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.36% | 0.09 | 0.29 |
| mid | 69% | 0.38% | 0.13 | 0.26 |
| high | -34% | -0.19% | -0.10 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | 0.876% | 158.1% | 140 |
| LE@2014-04-07 | LE | -0.346% | -62.5% | 387 |
| FTI@2004-01-02 | FTI | -0.289% | -52.1% | 1206 |
| MW@2004-01-02 | TLRD | 0.263% | 47.4% | 238 |
| WOR@2004-01-02 | WOR | 0.228% | 41.2% | 858 |
| CSIQ@2006-11-09 | CSIQ | -0.206% | -37.2% | 401 |
| XONE@2013-02-07 | XONE | 0.206% | 37.1% | 722 |
| SGH@2017-05-24 | SGH | 0.188% | 33.9% | 116 |
| THO@2004-01-02 | THO | 0.185% | 33.4% | 623 |
| DLTH@2015-11-20 | DLTH | -0.179% | -32.3% | 190 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.05081 | 151.2% | 7.6821% | 138.8% |  |
| 2015-10-05 | NAV@2004-01-02 | NAV | 0.17612 | 18.7% | 3.2995% | 59.6% |  |
| 2013-10-09 | MW@2004-01-02 | MW | 0.07734 | 27.8% | 2.1485% | 38.8% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.06782 | 24.8% | 1.6827% | 30.4% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.02232 | 72.9% | -1.6261% | -29.4% |  |
| 2021-04-19 | DTIL@2019-03-28 | DTIL | -0.17543 | -7.3% | 1.2802% | 23.1% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | -0.03592 | 32.9% | -1.1815% | -21.3% |  |
| 2021-04-21 | DTIL@2019-03-28 | DTIL | -0.16346 | 6.7% | -1.0948% | -19.8% |  |
| 2021-01-28 | OFG@2004-01-02 | OFG | -0.14181 | 7.5% | -1.0670% | -19.3% |  |
| 2021-04-15 | GEVO@2011-02-09 | GEVO | 0.08859 | -12.0% | -1.0645% | -19.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: 126% of the gross P&L (23% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -2.03% against -1.15%).
- Against the market: long side 1.20% a year (Sharpe 0.18), short side -2.26% (Sharpe -0.54; positive = its names lagged the market); long share -112%. Raw: long 5.05%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -55% | 0.64% | 0.11 | 0.26 |
| mid | 132% | -1.52% | -0.45 | 0.24 |
| high | 23% | -0.27% | -0.11 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | 1.542% | -134.2% | 31 |
| NAV@2004-01-02 | NAV | -0.821% | 71.5% | 261 |
| ITCI@2014-01-31 | ITCI | -0.375% | 32.7% | 84 |
| GLNG@2004-01-02 | GLNG | 0.332% | -28.9% | 286 |
| FTI@2004-01-02 | FTI | -0.303% | 26.4% | 395 |
| BWS@2004-01-02 | CAL | -0.242% | 21.1% | 47 |
| PRNB@2018-09-14 | PRNB | -0.236% | 20.5% | 21 |
| WOR@2004-01-02 | WOR | 0.235% | -20.4% | 107 |
| NVTL@2004-01-02 | INSG | 0.226% | -19.7% | 42 |
| LE@2014-04-07 | LE | -0.220% | 19.2% | 178 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.09954 | 151.2% | 15.0516% | -131.2% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.05359 | 72.9% | -3.9052% | 34.0% |  |
| 2020-04-14 | WDFC@2004-01-02 | WDFC | -0.17455 | 11.5% | -2.0063% | 17.5% |  |
| 2021-04-08 | PTC@2004-01-02 | PAR | 0.06846 | 25.5% | 1.7456% | -15.2% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | -0.05022 | 32.9% | -1.6517% | 14.4% |  |
| 2020-04-17 | KEY@2004-01-02 | KEY | 0.14646 | 11.0% | 1.6089% | -14.0% |  |
| 2016-01-12 | SHLM@2004-01-02 | SHLM | -0.10666 | 15.1% | -1.6081% | 14.0% |  |
| 2016-06-29 | RH@2012-11-02 | RH | -0.18414 | 8.6% | -1.5904% | 13.9% |  |
| 2020-09-16 | PLCE@2004-01-02 | PLCE | -0.11094 | 13.3% | -1.4779% | 12.9% |  |
| 2020-04-06 | PRNB@2018-09-14 | PRNB | -0.07769 | 18.9% | -1.4690% | 12.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.10 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **50,374**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
