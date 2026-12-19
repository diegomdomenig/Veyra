# r2_fq66_value_remeasured_composite__drop_ney

As the main score without margin-normalised operating income / EV.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.14 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 11% / -92% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.31 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.30% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.13 |
| residual Sharpe after momentum and reversal | 0.43 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.18 |
| rank IC x 100 | -0.01 | 0.17 |
| IC t-stat | -0.04 | 0.74 |
| P&L t-stat, gross, unsmoothed | 0.31 | 0.39 |
| Sharpe, gross, best-net half-life | 0.10 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.80 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **0.43** | -0.59 | 0.05 | 0.45 |
| unsmoothed (h0) | 0.10 | 0.43 | -0.59 | 0.05 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.10 | -0.41 | -0.03 | 0.08 | -0.15 | -0.63 | -0.03 | -0.52 | 0.03 | 0.47 | 0.49 | 0.60 | 0.42 | -0.41 | 0.80 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.10 | -0.43% | 0.60% | 4.7% |
| 2 | -0.13 | 0.03 | -0.51% | 0.37% | 2.9% |
| 5 | -0.16 | -0.02 | -0.65% | 0.32% | 2.5% |
| 10 | -0.20 | -0.06 | -0.78% | 0.30% | 2.4% |
| 20 | -0.23 | -0.09 | -0.89% | 0.28% | 2.2% |
| 40 | -0.25 | -0.12 | -0.98% | 0.28% | 2.2% |
| 60 | -0.25 | -0.12 | -0.99% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.04 | -0.06 | -0.08 | -0.09 | -0.09 | -0.10 | -0.11 | -0.12 | -0.12 | -0.12 | -0.13 | -0.14 | -0.14 | -0.14 | -0.15 | -0.16 | -0.17 | -0.18 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 0.58 | 0.15 | 0.58 | 0.15 | 0.58 | 0.15 |
| 2013 | 0.61 | 0.93 | 0.50 | 0.93 | 0.50 | 0.93 | 0.50 |
| 2014 | 0.65 | 0.31 | -0.04 | 0.31 | -0.04 | 0.31 | -0.04 |
| 2015 | -0.55 | -0.47 | -0.69 | -0.47 | -0.69 | -0.47 | -0.69 |
| 2016 | 1.37 | 2.46 | 2.23 | 2.46 | 2.23 | 2.46 | 2.23 |
| 2017 | -0.38 | -1.20 | -1.46 | -1.20 | -1.46 | -1.20 | -1.46 |
| 2018 | -0.53 | -0.64 | -0.90 | -0.64 | -0.90 | -0.64 | -0.90 |
| 2019 | -0.95 | -0.47 | -0.67 | -0.47 | -0.67 | -0.47 | -0.67 |
| 2020 | -1.65 | -1.11 | -1.25 | -1.11 | -1.25 | -1.11 | -1.25 |
| 2021 | 0.97 | 1.72 | 1.56 | 1.72 | 1.56 | 1.72 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: 50% of the gross P&L (11% of the absolute contributions); top 10 names: -92%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.56% against 0.41%).
- Against the market: long side 0.71% a year (Sharpe 0.38), short side -0.30% (Sharpe -0.12; positive = its names lagged the market); long share 171%. Raw: long 8.59%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 283% | 1.16% | 0.83 | 0.31 |
| mid | -137% | -0.56% | -0.32 | 0.33 |
| high | -45% | -0.19% | -0.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | -0.055% | -13.4% | 2479 |
| TSLA@2010-06-29 | TSLA | -0.054% | -13.0% | 2478 |
| MPWR@2004-11-19 | MPWR | -0.049% | -11.9% | 2468 |
| BOOT@2014-10-30 | BOOT | -0.046% | -11.1% | 1471 |
| STRP@2013-08-01 |  | -0.045% | -10.9% | 565 |
| IMMU@2004-01-02 |  | -0.045% | -10.8% | 921 |
| WST@2004-01-02 | WST | -0.044% | -10.6% | 2517 |
| DDS@2004-01-02 | DDS | 0.043% | 10.5% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.042% | -10.2% | 2477 |
| PODD@2007-05-15 | PODD | -0.042% | -10.1% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00110 | 281.1% | -0.3105% | -7.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00103 | 230.9% | -0.2378% | -5.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00115 | 151.2% | -0.1732% | -4.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00103 | 168.1% | -0.1729% | -4.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00172 | 87.7% | 0.1506% | 3.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00128 | 114.4% | -0.1468% | -3.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00141 | 83.0% | 0.1173% | 2.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00114 | 98.0% | -0.1116% | -2.7% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00148 | 75.0% | 0.1109% | 2.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00154 | 71.9% | 0.1109% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | -0.13 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **77,142**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
