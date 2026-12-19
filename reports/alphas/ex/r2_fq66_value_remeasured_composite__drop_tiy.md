# r2_fq66_value_remeasured_composite__drop_tiy

As the main score without the taxable income yield.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 11% / -47% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.14 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / -0.13% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.15 | 0.17 |
| residual Sharpe after momentum and reversal | 0.48 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.23 |
| rank IC x 100 | 0.03 | 0.21 |
| IC t-stat | 0.14 | 0.90 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.53 |
| Sharpe, gross, best-net half-life | 0.15 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.81 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.15 | **0.48** | -0.58 | 0.06 | 0.44 |
| unsmoothed (h0) | 0.15 | 0.48 | -0.58 | 0.06 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.10 | -0.42 | -0.03 | 0.08 | -0.14 | -0.63 | -0.04 | -0.51 | 0.05 | 0.47 | 0.48 | 0.61 | 0.42 | -0.41 | 0.81 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.15 | -0.24% | 0.59% | 4.7% |
| 2 | -0.08 | 0.08 | -0.32% | 0.37% | 2.9% |
| 5 | -0.12 | 0.03 | -0.46% | 0.32% | 2.5% |
| 10 | -0.15 | -0.01 | -0.58% | 0.30% | 2.3% |
| 20 | -0.18 | -0.04 | -0.70% | 0.28% | 2.2% |
| 40 | -0.21 | -0.07 | -0.81% | 0.28% | 2.2% |
| 60 | -0.21 | -0.08 | -0.82% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.00 | -0.02 | -0.04 | -0.05 | -0.05 | -0.06 | -0.07 | -0.08 | -0.08 | -0.08 | -0.08 | -0.10 | -0.10 | -0.10 | -0.11 | -0.12 | -0.12 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 0.66 | 0.23 | 0.66 | 0.23 | 0.66 | 0.23 |
| 2013 | 0.60 | 0.86 | 0.44 | 0.86 | 0.44 | 0.86 | 0.44 |
| 2014 | 0.69 | 0.38 | 0.04 | 0.38 | 0.04 | 0.38 | 0.04 |
| 2015 | -0.50 | -0.47 | -0.69 | -0.47 | -0.69 | -0.47 | -0.69 |
| 2016 | 1.33 | 2.46 | 2.23 | 2.46 | 2.23 | 2.46 | 2.23 |
| 2017 | -0.41 | -1.28 | -1.54 | -1.28 | -1.54 | -1.28 | -1.54 |
| 2018 | -0.57 | -0.75 | -0.99 | -0.75 | -0.99 | -0.75 | -0.99 |
| 2019 | -0.76 | -0.13 | -0.33 | -0.13 | -0.33 | -0.13 | -0.33 |
| 2020 | -1.52 | -1.06 | -1.20 | -1.06 | -1.20 | -1.06 | -1.20 |
| 2021 | 1.13 | 1.82 | 1.66 | 1.82 | 1.66 | 1.82 | 1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.15

- Top 1% of name-days: 38% of the gross P&L (11% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.75% against 0.60%).
- Against the market: long side 0.74% a year (Sharpe 0.39), short side -0.13% (Sharpe -0.05; positive = its names lagged the market); long share 122%. Raw: long 8.62%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 206% | 1.25% | 0.88 | 0.31 |
| mid | -93% | -0.56% | -0.31 | 0.33 |
| high | -13% | -0.08% | -0.05 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | -0.056% | -9.3% | 2479 |
| TSLA@2010-06-29 | TSLA | -0.055% | -9.0% | 2478 |
| DDS@2004-01-02 | DDS | 0.047% | 7.8% | 2517 |
| MPWR@2004-11-19 | MPWR | -0.046% | -7.7% | 2468 |
| STRP@2013-08-01 |  | -0.046% | -7.6% | 565 |
| BOOT@2014-10-30 | BOOT | -0.045% | -7.4% | 1471 |
| HEES@2006-01-31 | HEES | 0.044% | 7.3% | 2412 |
| WST@2004-01-02 | WST | -0.044% | -7.3% | 2517 |
| POOL@2004-01-02 | POOL | -0.043% | -7.2% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.042% | -7.0% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00113 | 281.1% | -0.3187% | -5.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00108 | 230.9% | -0.2489% | -4.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00121 | 168.1% | -0.2031% | -3.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00116 | 151.2% | -0.1757% | -2.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00171 | 87.7% | 0.1496% | 2.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00123 | 114.4% | -0.1405% | -2.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00105 | 130.0% | -0.1372% | -2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00078 | 172.2% | -0.1347% | -2.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00137 | 83.0% | 0.1136% | 1.9% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00152 | 71.9% | 0.1092% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | -0.16 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **77,814**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
