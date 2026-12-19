# r2_an1_rc_quiet_signed__up

Up leg: quiet upgrades only, DECAY 21, every other universe name at 0 (ungated rank: upgraded names against the rest).

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.39 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.45 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 244% / 17% / -16% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.75 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0045 / 1.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 0.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.37 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.32 | 0.32 |
| residual Sharpe after momentum and reversal | 0.39 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.44 |
| rank IC x 100 | -0.10 | 0.11 |
| IC t-stat | -0.75 | 0.97 |
| P&L t-stat, gross, unsmoothed | 1.07 | 1.07 |
| Sharpe, gross, best-net half-life | 0.37 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.39 | **0.39** | -0.02 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.32 | 0.35 | -0.03 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.06 | -0.25 | 0.19 | -0.15 | 0.07 | -0.09 | -0.11 | -0.26 | 0.12 | 0.07 | 0.18 | 0.24 | 0.25 | -0.14 | 0.24 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.32 | -1.26% | 1.53% | 12.1% |
| 2 | -0.61 | 0.25 | -0.94% | 1.08% | 8.6% |
| 5 | -0.51 | 0.28 | -0.74% | 0.90% | 7.1% |
| 10 | -0.40 | 0.33 | -0.54% | 0.74% | 5.8% |
| 20 | -0.26 | 0.39 | -0.33% | 0.57% | 4.5% |
| 40 | -0.16 | 0.39 | -0.20% | 0.44% | 3.5% |
| 60 | -0.12 | 0.37 | -0.16% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.05 | -0.06 | -0.04 | -0.06 | -0.06 | -0.04 | -0.03 | -0.03 | -0.07 | -0.07 | -0.09 | -0.06 | -0.07 | -0.07 | -0.08 | -0.12 | -0.13 | -0.08 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 0.89 | 0.17 | 0.73 | -0.46 | 0.09 | -0.47 |
| 2013 | -0.03 | 1.37 | 0.54 | 1.39 | 0.06 | 1.24 | 0.60 |
| 2014 | -0.64 | -0.08 | -0.73 | 0.12 | -1.10 | -0.29 | -0.83 |
| 2015 | 0.28 | 0.98 | 0.33 | 0.09 | -1.11 | 0.42 | -0.10 |
| 2016 | 0.37 | 0.18 | -0.42 | 0.34 | -0.73 | 0.39 | -0.08 |
| 2017 | -0.39 | 0.36 | -0.33 | 0.69 | -0.40 | 0.20 | -0.33 |
| 2018 | -0.01 | 1.26 | 0.49 | 0.19 | -1.07 | 1.23 | 0.62 |
| 2019 | -0.27 | 1.06 | 0.36 | 0.95 | -0.05 | 1.26 | 0.71 |
| 2020 | -0.19 | -1.78 | -2.36 | -0.40 | -1.35 | -1.53 | -1.95 |
| 2021 | -0.55 | 0.63 | 0.13 | -0.43 | -1.33 | 1.48 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.39

- Top 1% of name-days: 244% of the gross P&L (17% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.55% against 0.49%).
- Against the market: long side 0.09% a year (Sharpe 0.06), short side 0.38% (Sharpe 0.48; positive = its names lagged the market); long share 20%. Raw: long 7.97%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -75% | -0.37% | -0.38 | 0.21 |
| mid | 37% | 0.18% | 0.21 | 0.33 |
| high | 137% | 0.67% | 0.59 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVN@2004-01-02 | DVN | -0.050% | -10.2% | 2517 |
| CLR@2007-05-15 | CLR | 0.050% | 10.1% | 2517 |
| TCK@2006-06-29 | TECK | 0.045% | 9.1% | 2434 |
| CMA@2004-01-02 | CMA | 0.043% | 8.9% | 2517 |
| HP@2004-01-02 | HP | -0.043% | -8.8% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.043% | -8.8% | 2517 |
| BRY@2018-07-26 | BRY | -0.041% | -8.4% | 41 |
| OAS@2010-06-17 | OAS | -0.039% | -8.0% | 1907 |
| DHI@2004-01-02 | DHI | 0.038% | 7.7% | 2517 |
| APA@2004-01-02 | APA | -0.038% | -7.7% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00197 | 108.3% | 0.2132% | 4.3% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00364 | 55.3% | 0.2012% | 4.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00234 | -82.8% | -0.1937% | -4.0% | yes |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00163 | 106.0% | 0.1726% | 3.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00223 | 74.1% | 0.1656% | 3.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00139 | 112.4% | 0.1564% | 3.2% |  |
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.00649 | -23.7% | -0.1535% | -3.1% |  |
| 2014-11-06 | GNW@2004-05-25 | GNW | 0.00397 | -38.5% | -0.1525% | -3.1% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.00213 | -71.0% | -0.1510% | -3.1% |  |
| 2014-01-16 | AVII@2004-01-02 | SRPT | 0.00372 | 40.1% | 0.1492% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 402% of the gross P&L (25% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.58% against 0.52%).
- Against the market: long side 0.24% a year (Sharpe 0.12), short side 0.27% (Sharpe 0.23; positive = its names lagged the market); long share 47%. Raw: long 8.12%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.15% | -0.15 | 0.20 |
| mid | 39% | 0.20% | 0.19 | 0.32 |
| high | 90% | 0.47% | 0.38 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOLD@2016-07-20 |  | 0.071% | 13.5% | 484 |
| TCK@2006-06-29 | TECK | 0.067% | 12.8% | 2434 |
| APA@2004-01-02 | APA | -0.065% | -12.5% | 2496 |
| ROSE@2006-02-13 |  | -0.064% | -12.2% | 901 |
| EOG@2004-01-02 | EOG | 0.062% | 11.9% | 2517 |
| LEAP@2005-06-29 |  | 0.056% | 10.7% | 564 |
| HP@2004-01-02 | HP | -0.055% | -10.5% | 2517 |
| NUE@2004-01-02 | NUE | 0.054% | 10.3% | 2517 |
| JBX@2004-01-02 | JACK | -0.053% | -10.1% | 2517 |
| INFN@2007-06-07 | INFN | -0.051% | -9.8% | 1909 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00491 | 106.0% | 0.5202% | 9.9% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00547 | -82.8% | -0.4528% | -8.7% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00369 | 112.4% | 0.4151% | 7.9% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00475 | 74.1% | 0.3525% | 6.7% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00626 | 55.3% | 0.3459% | 6.6% |  |
| 2021-09-10 | APLS@2017-11-09 | APLS | 0.00810 | -37.2% | -0.3011% | -5.8% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00462 | 62.4% | 0.2879% | 5.5% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | 0.00592 | 46.6% | 0.2761% | 5.3% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00463 | -59.5% | -0.2755% | -5.3% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00590 | -46.1% | -0.2723% | -5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.16 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **87,929**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
