# r2_xs19_ea_drift_short_response__agree_rev

Complement of __disagree_rev: revenue_sue releases with conf > 0.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.34 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 17% / 25% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 3.70 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 2.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.23% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.96% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.03 | -0.12 |
| residual Sharpe after momentum and reversal | 0.34 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.42 |
| rank IC x 100 | 0.23 | 0.23 |
| IC t-stat | 3.70 | 3.34 |
| P&L t-stat, gross, unsmoothed | 0.10 | -0.37 |
| Sharpe, gross, best-net half-life | 0.56 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.34** | 0.54 | 0.06 | 0.54 |
| unsmoothed (h0) | 0.03 | -0.30 | 0.50 | 0.11 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.15 | 0.21 | 0.03 | -0.04 | 0.10 | 0.65 | -0.09 | 0.48 | 0.10 | -0.43 | -0.41 | -0.29 | -0.31 | 0.54 | 0.71 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 0.03 | -3.17% | 3.05% | 24.2% |
| 2 | -0.34 | 0.21 | -1.33% | 1.89% | 15.0% |
| 5 | -0.10 | 0.31 | -0.36% | 1.25% | 9.9% |
| 10 | 0.08 | 0.38 | 0.26% | 0.81% | 6.5% |
| 20 | 0.20 | 0.44 | 0.70% | 0.57% | 4.5% |
| 40 | 0.32 | 0.52 | 1.09% | 0.43% | 3.4% |
| 60 | 0.37 | 0.56 | 1.23% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.25 | 0.24 | 0.22 | 0.23 | 0.27 | 0.24 | 0.22 | 0.21 | 0.23 | 0.24 | 0.23 | 0.26 | 0.25 | 0.24 | 0.21 | 0.23 | 0.23 | 0.22 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.34 | 0.04 | -0.89 | -1.91 | 0.34 | 0.04 |
| 2013 | 0.25 | -0.49 | -0.88 | -1.24 | -2.35 | -0.49 | -0.88 |
| 2014 | 0.19 | 0.80 | 0.46 | 0.80 | -0.37 | 0.80 | 0.46 |
| 2015 | 0.33 | 1.60 | 1.37 | -0.67 | -1.53 | 1.60 | 1.37 |
| 2016 | 0.16 | -1.44 | -1.63 | -1.43 | -2.27 | -1.44 | -1.63 |
| 2017 | 0.33 | 1.76 | 1.54 | 1.60 | 0.68 | 1.76 | 1.54 |
| 2018 | 0.47 | 2.22 | 1.99 | 2.20 | 1.12 | 2.22 | 1.99 |
| 2019 | 0.27 | 0.09 | -0.12 | -0.42 | -1.27 | 0.09 | -0.12 |
| 2020 | 0.09 | 0.80 | 0.69 | 0.22 | -0.25 | 0.80 | 0.69 |
| 2021 | 0.37 | 0.34 | 0.18 | 0.10 | -0.51 | 0.34 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -50% of the gross P&L (17% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.03% against 1.85%).
- Against the market: long side 1.96% a year (Sharpe 0.78), short side -0.11% (Sharpe -0.07; positive = its names lagged the market); long share 106%. Raw: long 9.82%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.13% | 0.11 | 0.29 |
| mid | 71% | 1.31% | 0.82 | 0.34 |
| high | 23% | 0.42% | 0.25 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | 0.104% | 5.6% | 2301 |
| PANW@2012-07-20 | PANW | 0.086% | 4.7% | 2035 |
| TRUP@2014-07-18 | TRUP | 0.082% | 4.4% | 921 |
| NOW@2012-06-29 | NOW | 0.073% | 3.9% | 2117 |
| TWST@2018-10-31 | TWST | 0.064% | 3.4% | 413 |
| AMC@2013-12-18 | AMC | -0.062% | -3.4% | 1122 |
| EPAM@2012-02-08 | EPAM | 0.061% | 3.3% | 2047 |
| SGMS@2004-01-02 | SGMS | -0.061% | -3.3% | 2517 |
| SWKS@2004-01-02 | SWKS | 0.060% | 3.2% | 2517 |
| ETSY@2015-04-16 | ETSY | 0.059% | 3.2% | 1296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00778 | 68.6% | -0.5338% | -2.9% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00515 | 65.0% | 0.3349% | 1.8% |  |
| 2012-07-27 | GDOT@2010-07-22 | GDOT | 0.00480 | -61.1% | -0.2938% | -1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00293 | 95.2% | -0.2793% | -1.5% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00348 | 74.3% | -0.2586% | -1.4% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.00753 | -32.6% | 0.2458% | 1.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00277 | 87.7% | -0.2429% | -1.3% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.00832 | 28.0% | -0.2330% | -1.3% |  |
| 2018-11-12 | APTI@2016-09-23 | APTI | 0.00439 | 51.5% | 0.2264% | 1.2% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.00803 | 28.1% | -0.2255% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: -913% of the gross P&L (21% of the absolute contributions); top 10 names: -267%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.16% against 0.14%).
- Against the market: long side 0.65% a year (Sharpe 0.19), short side -0.54% (Sharpe -0.20; positive = its names lagged the market); long share 617%. Raw: long 8.53%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 382% | 0.52% | 0.27 | 0.28 |
| mid | 182% | 0.25% | 0.11 | 0.32 |
| high | -464% | -0.63% | -0.24 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | -0.292% | -215.5% | 365 |
| RECN@2004-01-02 | RGP | -0.215% | -158.5% | 630 |
| TIBX@2004-01-02 | TIBX | -0.170% | -125.9% | 240 |
| ZS@2018-03-16 | ZS | -0.163% | -120.4% | 180 |
| ORCL@2004-01-02 | ORCL | -0.133% | -98.6% | 630 |
| MRVL@2004-01-02 | MRVL | 0.131% | 96.4% | 632 |
| DOMO@2018-06-29 | DOMO | 0.124% | 91.7% | 106 |
| ULTA@2007-10-25 | ULTA | 0.122% | 90.5% | 596 |
| IRTC@2016-10-20 | IRTC | 0.122% | 89.9% | 180 |
| FDS@2004-01-02 | FDS | 0.114% | 83.9% | 450 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.08145 | 14.1% | -1.1451% | -84.7% |  |
| 2012-07-18 | TIBX@2004-01-02 | TIBX | 0.13432 | 8.4% | 1.1231% | 83.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00586 | 168.1% | 0.9851% | 72.9% |  |
| 2012-07-24 | URI@2004-01-02 | URI | 0.11000 | -8.9% | -0.9741% | -72.0% |  |
| 2019-10-17 | SFIX@2017-11-17 | SFIX | 0.12712 | 7.3% | 0.9263% | 68.5% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.01893 | 43.4% | -0.8227% | -60.8% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.03840 | 21.2% | -0.8148% | -60.3% |  |
| 2020-10-02 | NEOG@2004-01-02 | NEOG | 0.06807 | -11.5% | -0.7817% | -57.8% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.01709 | 45.4% | 0.7755% | 57.4% |  |
| 2020-09-28 | GEB@2004-01-02 | INO | -0.02607 | -28.3% | 0.7386% | 54.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.29 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **35,856**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
