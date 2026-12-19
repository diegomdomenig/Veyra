# r2_fc35_inventory_surprise_10q__pre10

__pre20 with the window from 10 sessions before the expected release; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.52 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.10 / -0.66 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.04 / -0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 363% / 18% / -698% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.86 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.82 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.77% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | 0.06 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | -0.52 | -0.42 |
| residual Sharpe after momentum and reversal | -0.10 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | 0.03 |
| rank IC x 100 | 0.04 | 0.04 |
| IC t-stat | 0.86 | 0.80 |
| P&L t-stat, gross, unsmoothed | -1.82 | -1.42 |
| Sharpe, gross, best-net half-life | -0.03 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.31 |
| best-net half-life | 20 | 20 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.03 | **-0.10** | 0.07 | 0.01 | 0.02 |
| unsmoothed (h0) | -0.52 | -0.66 | 0.03 | 0.31 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.01 | -0.00 | -0.04 | 0.02 | 0.14 | 0.02 | -0.06 | 0.11 | -0.06 | -0.06 | -0.01 | 0.01 | 0.12 | 0.06 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | -0.52 | -8.10% | 4.31% | 34.2% |
| 2 | -0.80 | -0.35 | -4.82% | 2.49% | 19.8% |
| 5 | -0.70 | -0.24 | -2.74% | 1.57% | 12.5% |
| 10 | -0.52 | -0.03 | -1.27% | 0.97% | 7.7% |
| 20 | -0.44 | -0.03 | -0.90% | 0.60% | 4.8% |
| 40 | -0.52 | -0.18 | -1.02% | 0.42% | 3.3% |
| 60 | -0.51 | -0.20 | -1.01% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.01 | -0.00 | 0.05 | -0.01 | 0.03 | 0.04 | 0.07 | 0.11 | 0.10 | 0.11 | 0.12 | 0.07 | 0.06 | 0.01 | 0.05 | -0.01 | 0.01 | 0.00 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -0.92 | -1.25 | -1.81 | -2.30 | -0.42 | -0.73 |
| 2013 | 0.13 | -0.22 | -0.95 | -0.13 | -1.22 | 0.10 | -0.43 |
| 2014 | -0.16 | -1.07 | -1.74 | -2.95 | -3.98 | -0.73 | -1.22 |
| 2015 | 0.27 | 0.35 | -0.22 | 0.65 | -0.18 | 0.31 | -0.19 |
| 2016 | -0.04 | 1.42 | 0.88 | -1.06 | -1.90 | 1.60 | 1.12 |
| 2017 | 0.03 | 0.98 | 0.45 | -1.05 | -1.76 | 0.51 | -0.00 |
| 2018 | 0.32 | 1.17 | 0.62 | 1.75 | 0.90 | 0.89 | 0.47 |
| 2019 | 0.00 | -0.43 | -0.91 | -0.62 | -1.42 | -0.16 | -0.54 |
| 2020 | -0.01 | -0.76 | -1.09 | -0.46 | -0.82 | -1.19 | -1.51 |
| 2021 | -0.11 | -0.33 | -0.78 | -1.11 | -1.81 | -0.31 | -0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.03

- Top 1% of name-days: 363% of the gross P&L (18% of the absolute contributions); top 10 names: -698%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.10% against -0.07%).
- Against the market: long side 0.81% a year (Sharpe 0.33), short side -0.88% (Sharpe -0.37; positive = its names lagged the market); long share -1098%. Raw: long 7.42%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 243% | -0.17% | -0.11 | 0.29 |
| mid | -431% | 0.29% | 0.19 | 0.28 |
| high | 288% | -0.20% | -0.14 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.152% | -222.0% | 1371 |
| LE@2014-04-07 | LE | -0.148% | 217.2% | 1097 |
| URBN@2004-01-02 | URBN | 0.141% | -206.9% | 2067 |
| HIBB@2004-01-02 | HIBB | 0.138% | -202.0% | 2040 |
| STJ@2004-01-02 |  | -0.127% | 185.5% | 1101 |
| PCRX@2011-02-03 | PCRX | 0.117% | -170.7% | 1905 |
| GB@2004-01-02 | ITGR | 0.103% | -150.5% | 1919 |
| TSLA@2010-06-29 | TSLA | 0.101% | -147.5% | 1917 |
| AEOS@2004-01-02 | AEO | 0.098% | -143.1% | 2043 |
| ANF@2004-01-02 | ANF | -0.097% | 142.1% | 2056 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00897 | 124.5% | 1.1170% | -163.6% |  |
| 2012-04-27 | AMZN@2004-01-02 | AMZN | -0.04659 | 15.7% | -0.7336% | 107.5% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.01190 | 58.7% | 0.6980% | -102.3% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.01012 | 60.2% | -0.6095% | 89.3% |  |
| 2020-03-18 | GCO@2004-01-02 | GCO | -0.01281 | -40.1% | 0.5132% | -75.2% |  |
| 2012-07-18 | GWW@2004-01-02 | GWW | -0.04473 | 11.4% | -0.5112% | 74.9% |  |
| 2020-03-19 | GCO@2004-01-02 | GCO | -0.01257 | 39.5% | -0.4961% | 72.7% |  |
| 2016-01-12 | HTWR@2009-02-25 | HTWR | 0.01394 | -35.1% | -0.4896% | 71.7% |  |
| 2013-04-10 | ADTN@2004-01-02 | ADTN | -0.03477 | 14.0% | -0.4852% | 71.1% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00547 | 85.2% | 0.4661% | -68.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.52

- Top 1% of name-days: 80% of the gross P&L (22% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe -0.62 (return a year -3.79% against -3.61%).
- Against the market: long side -0.11% a year (Sharpe -0.02), short side -3.52% (Sharpe -0.64; positive = its names lagged the market); long share 3%. Raw: long 5.05%, short -8.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | -0.37% | -0.08 | 0.23 |
| mid | 98% | -3.53% | -0.72 | 0.22 |
| high | -8% | 0.29% | 0.09 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | -0.511% | 14.2% | 208 |
| AEOS@2004-01-02 | AEO | 0.439% | -12.1% | 460 |
| EXPR@2010-05-13 | EXPR | -0.434% | 12.0% | 234 |
| URBN@2004-01-02 | URBN | 0.386% | -10.7% | 455 |
| GIII@2004-01-02 | GIII | -0.371% | 10.3% | 325 |
| LTD@2004-01-02 |  | -0.366% | 10.1% | 469 |
| LCI@2004-01-02 | LCI | 0.363% | -10.0% | 277 |
| SIG@2004-11-16 | SIG | -0.349% | 9.7% | 402 |
| CIEN@2004-01-02 | CIEN | -0.338% | 9.4% | 263 |
| RAD@2004-01-02 | RAD | -0.314% | 8.7% | 123 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.06373 | 124.5% | 7.9335% | -22.0% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.07870 | 60.2% | -4.7395% | 13.1% |  |
| 2020-03-18 | GES@2004-01-02 | GES | 0.07923 | -38.1% | -3.0166% | 8.4% |  |
| 2021-09-01 | AMBA@2012-10-10 | AMBA | -0.08661 | 27.4% | -2.3741% | 6.6% |  |
| 2021-12-08 | SFIX@2017-11-17 | SFIX | -0.08927 | -23.9% | 2.1343% | -5.9% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.05952 | -34.4% | 2.0446% | -5.7% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | 0.06117 | -32.8% | -2.0082% | 5.6% |  |
| 2020-03-16 | LE@2014-04-07 | LE | -0.07199 | -27.7% | 1.9915% | -5.5% |  |
| 2017-06-01 | CIEN@2004-01-02 | CIEN | -0.12369 | 15.8% | -1.9543% | 5.4% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.03384 | -54.4% | 1.8413% | -5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.01 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **85,850**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
