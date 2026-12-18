# r2_al62_tech_peer_momentum__ctrl_pind

AL62 control: TECHPEER of the peers' 2-digit SIC mean return summed over rows t-21 .. t-1 (the peers' industry momentum, the part of their total return the main leaves out).

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 15% / 35% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.77 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.94% / -0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.07 | 0.06 |
| residual Sharpe after momentum and reversal | 0.35 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.36 |
| rank IC x 100 | -0.10 | -0.13 |
| IC t-stat | -0.77 | -0.91 |
| P&L t-stat, gross, unsmoothed | 0.23 | 0.20 |
| Sharpe, gross, best-net half-life | 0.45 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.35** | 0.25 | -0.02 | 0.15 |
| unsmoothed (h0) | 0.07 | 0.20 | 0.06 | -0.14 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | 0.11 | 0.00 | 0.04 | -0.00 | 0.33 | 0.03 | 0.17 | 0.05 | -0.21 | -0.25 | -0.24 | -0.25 | 0.12 | 0.18 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.76 | 0.07 | -4.46% | 4.40% | 34.9% |
| 2 | -0.99 | -0.10 | -2.47% | 1.98% | 15.7% |
| 5 | -0.86 | -0.20 | -2.16% | 1.42% | 11.2% |
| 10 | -0.68 | -0.16 | -1.78% | 1.12% | 8.9% |
| 20 | -0.37 | 0.05 | -1.01% | 0.89% | 7.0% |
| 40 | -0.02 | 0.32 | -0.05% | 0.70% | 5.5% |
| 60 | 0.15 | 0.45 | 0.44% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.18 | -0.18 | -0.21 | -0.27 | -0.23 | -0.15 | -0.20 | -0.24 | -0.27 | -0.20 | -0.16 | -0.07 | -0.10 | -0.10 | -0.07 | -0.02 | -0.01 | -0.04 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 0.78 | 0.46 | 1.72 | -0.17 | 0.78 | 0.46 |
| 2013 | -0.40 | 0.03 | -0.34 | -0.67 | -3.24 | 0.03 | -0.34 |
| 2014 | 0.10 | -0.44 | -0.76 | 1.01 | -0.89 | -0.44 | -0.76 |
| 2015 | 0.10 | 1.08 | 0.80 | 0.15 | -1.73 | 1.08 | 0.80 |
| 2016 | -0.37 | 0.12 | -0.24 | -1.76 | -3.41 | 0.12 | -0.24 |
| 2017 | -0.27 | 0.23 | -0.08 | -0.78 | -2.68 | 0.23 | -0.08 |
| 2018 | 0.24 | 0.80 | 0.52 | 1.39 | -0.55 | 0.80 | 0.52 |
| 2019 | -0.39 | -0.43 | -0.74 | -0.70 | -2.62 | -0.43 | -0.74 |
| 2020 | -0.07 | 1.27 | 1.06 | 0.85 | -0.56 | 1.27 | 1.06 |
| 2021 | -0.50 | 0.41 | 0.08 | -0.55 | -2.54 | 0.41 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: 68% of the gross P&L (15% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.38% against 1.29%).
- Against the market: long side 1.94% a year (Sharpe 0.68), short side -0.63% (Sharpe -0.28; positive = its names lagged the market); long share 149%. Raw: long 9.79%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.48% | 0.36 | 0.26 |
| mid | -2% | -0.03% | -0.02 | 0.30 |
| high | 65% | 0.84% | 0.60 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SABR@2014-04-17 | SABR | 0.162% | 12.5% | 1170 |
| FOSL@2004-01-02 | FOSL | -0.141% | -10.9% | 649 |
| CGEN@2004-01-02 | CGEN | 0.130% | 10.0% | 421 |
| PCYC@2004-01-02 |  | 0.125% | 9.7% | 857 |
| ARRY@2004-01-02 |  | -0.120% | -9.3% | 1023 |
| JUNO@2014-12-19 |  | 0.111% | 8.6% | 545 |
| GPRO@2014-06-26 | GPRO | 0.093% | 7.2% | 1244 |
| ZGNX@2010-11-23 | ZGNX | 0.090% | 6.9% | 1464 |
| TROX@2012-06-18 | TROX | 0.088% | 6.8% | 1342 |
| PBYI@2012-10-19 | PBYI | -0.084% | -6.5% | 1911 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.01385 | 87.3% | 1.2093% | 9.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00342 | 295.4% | -1.0112% | -7.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00256 | 281.1% | -0.7203% | -5.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00760 | 87.7% | -0.6671% | -5.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00878 | 68.6% | 0.6024% | 4.7% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00809 | -74.4% | -0.6013% | -4.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00288 | 172.2% | 0.4967% | 3.8% |  |
| 2017-08-09 | FOSL@2004-01-02 | FOSL | 0.01971 | -25.1% | -0.4944% | -3.8% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00473 | 82.2% | -0.3888% | -3.0% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00464 | 83.4% | 0.3870% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: 261% of the gross P&L (13% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.05% against 0.19%).
- Against the market: long side 1.02% a year (Sharpe 0.40), short side -0.82% (Sharpe -0.36; positive = its names lagged the market); long share 525%. Raw: long 8.89%, short -8.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.06% | 0.05 | 0.25 |
| mid | 100% | 0.19% | 0.14 | 0.30 |
| high | -34% | -0.06% | -0.05 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLB@2004-01-02 | CLB | -0.119% | -63.3% | 2517 |
| AVAV@2007-01-23 | AVAV | 0.117% | 62.0% | 2517 |
| ARRY@2004-01-02 |  | -0.097% | -51.4% | 1023 |
| STMP@2004-01-02 |  | 0.092% | 48.9% | 2475 |
| UEIC@2004-01-02 | UEIC | -0.076% | -40.3% | 2433 |
| LNN@2004-01-02 | LNN | -0.074% | -39.5% | 2517 |
| GB@2004-01-02 | ITGR | -0.073% | -38.6% | 2517 |
| CVEw@2009-11-17 | CVE | 0.072% | 38.4% | 1239 |
| CGEN@2004-01-02 | CGEN | 0.072% | 38.1% | 421 |
| SABR@2014-04-17 | SABR | 0.071% | 37.8% | 1050 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00341 | 295.4% | 1.0089% | 53.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00641 | 87.3% | 0.5598% | 29.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00535 | 83.4% | 0.4458% | 23.7% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00862 | -48.0% | -0.4136% | -22.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00240 | 172.2% | -0.4126% | -21.9% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00714 | 51.9% | -0.3701% | -19.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00147 | 230.9% | 0.3396% | 18.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00383 | 84.2% | -0.3229% | -17.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00266 | 120.1% | 0.3198% | 17.0% |  |
| 2019-07-26 | SLDB@2018-01-26 | SLDB | 0.00876 | 34.4% | 0.3015% | 16.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.00 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **54,364**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
