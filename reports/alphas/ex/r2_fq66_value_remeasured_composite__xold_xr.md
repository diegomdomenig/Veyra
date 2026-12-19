# r2_fq66_value_remeasured_composite__xold_xr

The components ranked across the universe (__xr) at equal old composite ranked the same way.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 128% / 12% / -22% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.16 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.27 |
| residual Sharpe after momentum and reversal | 0.98 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.30 |
| rank IC x 100 | 0.02 | 0.24 |
| IC t-stat | 0.16 | 1.69 |
| P&L t-stat, gross, unsmoothed | 1.13 | 0.78 |
| Sharpe, gross, best-net half-life | 0.32 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.01 |
| best-net half-life | 2 | 2 |
| style R² | 0.60 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.98** | -0.30 | -0.07 | 0.43 |
| unsmoothed (h0) | 0.40 | 0.98 | -0.30 | -0.07 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.02 | -0.29 | -0.02 | 0.09 | -0.20 | -0.63 | 0.17 | -0.45 | -0.04 | 0.39 | 0.24 | 0.28 | 0.14 | -0.42 | 0.60 | 0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.40 | 0.04% | 0.54% | 4.3% |
| 2 | 0.04 | 0.32 | 0.08% | 0.35% | 2.8% |
| 5 | 0.01 | 0.27 | 0.02% | 0.31% | 2.5% |
| 10 | -0.02 | 0.24 | -0.03% | 0.29% | 2.3% |
| 20 | -0.04 | 0.21 | -0.09% | 0.27% | 2.2% |
| 40 | -0.07 | 0.18 | -0.14% | 0.26% | 2.1% |
| 60 | -0.08 | 0.18 | -0.15% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.00 | -0.01 | -0.02 | -0.02 | -0.02 | -0.02 | -0.03 | -0.04 | -0.04 | -0.04 | -0.04 | -0.05 | -0.05 | -0.05 | -0.05 | -0.06 | -0.05 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | -0.01 | -0.62 | -0.01 | -0.62 | -0.17 | -0.63 |
| 2013 | 0.23 | 0.83 | 0.20 | 0.83 | 0.20 | 0.67 | 0.19 |
| 2014 | 0.26 | 0.87 | 0.29 | 0.87 | 0.29 | 0.75 | 0.32 |
| 2015 | -0.10 | 0.37 | -0.05 | 0.37 | -0.05 | 0.24 | -0.08 |
| 2016 | 0.49 | 2.09 | 1.69 | 2.09 | 1.69 | 1.90 | 1.60 |
| 2017 | -0.19 | -0.33 | -0.75 | -0.33 | -0.75 | -0.38 | -0.70 |
| 2018 | 0.36 | 1.52 | 1.10 | 1.52 | 1.10 | 1.37 | 1.05 |
| 2019 | -0.51 | -0.43 | -0.89 | -0.43 | -0.89 | -0.43 | -0.78 |
| 2020 | -0.86 | -0.74 | -0.97 | -0.74 | -0.97 | -0.78 | -0.96 |
| 2021 | 0.36 | 1.12 | 0.80 | 1.12 | 0.80 | 1.18 | 0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 128% of the gross P&L (12% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.76% against 0.84%).
- Against the market: long side 0.67% a year (Sharpe 0.53), short side 0.17% (Sharpe 0.13; positive = its names lagged the market); long share 79%. Raw: long 8.55%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 0.93% | 0.92 | 0.32 |
| mid | -40% | -0.33% | -0.30 | 0.33 |
| high | 29% | 0.24% | 0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.053% | -6.4% | 2478 |
| MED@2004-01-02 | MED | 0.053% | 6.3% | 2465 |
| BOOT@2014-10-30 | BOOT | -0.047% | -5.7% | 1471 |
| DXCM@2005-04-14 | DXCM | -0.047% | -5.7% | 2479 |
| AMZN@2004-01-02 | AMZN | -0.047% | -5.6% | 2517 |
| BCEI@2011-12-15 |  | -0.045% | -5.4% | 1378 |
| ENPH@2012-03-30 | ENPH | -0.043% | -5.1% | 989 |
| CD@2004-01-02 | CAR | 0.043% | 5.1% | 2517 |
| WTW@2004-01-02 | WW | -0.042% | -5.0% | 2411 |
| ENDP@2004-01-02 | ENDP | 0.041% | 4.9% | 1948 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00111 | 193.5% | 0.2138% | 2.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00068 | 281.1% | -0.1900% | -2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00097 | 171.6% | 0.1663% | 2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00189 | 87.7% | 0.1656% | 2.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00123 | 124.5% | -0.1534% | -1.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00168 | 83.0% | 0.1393% | 1.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00123 | 112.4% | -0.1385% | -1.7% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00181 | 75.0% | 0.1357% | 1.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00145 | 87.0% | 0.1258% | 1.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00143 | 84.2% | 0.1208% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.04 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **78,829**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
