# r2_fc8_profit_trend__xctrl_r

The rank of the main slope minus its cross-sectional fit on the ranks of FC6's 12-quarter EPS track record (state), ROA (net_income_ttm / assets) and the latest year-on-year change (__ctrl_yoy).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.13 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 235% / 12% / 82% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.35 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / -0.74% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | -0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.04 | -0.19 |
| residual Sharpe after momentum and reversal | 0.17 | -0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | -0.12 |
| rank IC x 100 | -0.03 | -0.09 |
| IC t-stat | -0.35 | -1.13 |
| P&L t-stat, gross, unsmoothed | 0.14 | -0.61 |
| Sharpe, gross, best-net half-life | 0.17 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **0.17** | -0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.04 | 0.05 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.05 | 0.02 | -0.02 | 0.03 | 0.05 | -0.02 | -0.01 | 0.05 | -0.09 | 0.10 | 0.04 | 0.01 | 0.03 | 0.07 | 0.04 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.04 | -0.67% | 0.48% | 3.8% |
| 2 | -0.35 | 0.06 | -0.54% | 0.38% | 3.0% |
| 5 | -0.30 | 0.09 | -0.47% | 0.35% | 2.8% |
| 10 | -0.27 | 0.10 | -0.42% | 0.33% | 2.6% |
| 20 | -0.24 | 0.12 | -0.38% | 0.31% | 2.5% |
| 40 | -0.22 | 0.13 | -0.35% | 0.30% | 2.4% |
| 60 | -0.18 | 0.17 | -0.28% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.02 | -0.01 | -0.02 | -0.03 | -0.02 | -0.03 | -0.03 | -0.03 | -0.02 | -0.02 | -0.01 | -0.02 | -0.01 | -0.02 | -0.01 | -0.01 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -0.52 | -0.88 | -0.22 | -0.77 | -0.52 | -0.88 |
| 2013 | 0.03 | 0.29 | -0.14 | 0.60 | 0.04 | 0.29 | -0.14 |
| 2014 | 0.56 | 3.05 | 2.62 | 2.88 | 2.31 | 3.05 | 2.62 |
| 2015 | 0.20 | 0.36 | -0.03 | -0.45 | -1.00 | 0.36 | -0.03 |
| 2016 | -0.06 | 0.06 | -0.32 | -0.75 | -1.27 | 0.06 | -0.32 |
| 2017 | 0.09 | -1.01 | -1.39 | -0.59 | -1.08 | -1.01 | -1.39 |
| 2018 | -0.39 | -0.04 | -0.39 | -0.45 | -0.93 | -0.04 | -0.39 |
| 2019 | -0.18 | 0.98 | 0.61 | 0.09 | -0.44 | 0.98 | 0.61 |
| 2020 | -0.56 | -0.68 | -0.95 | -0.87 | -1.23 | -0.68 | -0.95 |
| 2021 | -0.08 | 0.34 | 0.05 | 0.91 | 0.49 | 0.34 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: 235% of the gross P&L (12% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.20% against 0.26%).
- Against the market: long side 1.01% a year (Sharpe 0.64), short side -0.74% (Sharpe -0.43; positive = its names lagged the market); long share 376%. Raw: long 8.88%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -34% | -0.09% | -0.10 | 0.31 |
| mid | 162% | 0.43% | 0.48 | 0.32 |
| high | -28% | -0.07% | -0.08 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.157% | 59.6% | 2285 |
| RUBI@2014-04-02 | MGNI | 0.071% | 27.0% | 795 |
| NIHD@2004-01-02 | NIHD | -0.068% | -25.8% | 383 |
| FLGT@2016-09-29 | FLGT | 0.061% | 23.3% | 442 |
| ERTS@2004-01-02 | EA | -0.054% | -20.7% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.050% | 19.0% | 2205 |
| X@2004-01-02 | X | -0.048% | -18.1% | 2517 |
| DDS@2004-01-02 | DDS | 0.047% | 18.0% | 2460 |
| GILD@2004-01-02 | GILD | -0.046% | -17.4% | 2480 |
| GPAC@2015-10-29 | PRPL | 0.044% | 16.7% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00253 | 134.8% | 0.3405% | 13.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00179 | 151.2% | -0.2709% | -10.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00230 | 103.9% | 0.2393% | 9.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00183 | 130.0% | 0.2375% | 9.0% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | 0.00731 | -32.5% | -0.2375% | -9.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00255 | 92.7% | 0.2364% | 9.0% |  |
| 2012-04-26 | NIHD@2004-01-02 | NIHD | 0.00982 | -23.2% | -0.2275% | -8.7% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00656 | -32.8% | 0.2147% | 8.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00122 | 172.2% | -0.2103% | -8.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00101 | 170.8% | 0.1732% | 6.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: 638% of the gross P&L (12% of the absolute contributions); top 10 names: 423%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.01% against 0.07%).
- Against the market: long side 1.02% a year (Sharpe 0.64), short side -0.95% (Sharpe -0.58; positive = its names lagged the market); long share 1609%. Raw: long 8.89%, short -8.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -233% | -0.15% | -0.18 | 0.31 |
| mid | 448% | 0.30% | 0.35 | 0.32 |
| high | -115% | -0.08% | -0.09 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.116% | 176.4% | 2285 |
| RUBI@2014-04-02 | MGNI | 0.061% | 92.6% | 795 |
| YELP@2012-03-02 | YELP | 0.054% | 82.2% | 1973 |
| LE@2014-04-07 | LE | 0.054% | 81.1% | 1653 |
| STMP@2004-01-02 |  | -0.053% | -79.8% | 2072 |
| KMRT@2004-01-02 | SHLD | -0.049% | -74.3% | 1490 |
| FLGT@2016-09-29 | FLGT | 0.049% | 74.1% | 442 |
| ETSY@2015-04-16 | ETSY | 0.048% | 73.3% | 1219 |
| ERTS@2004-01-02 | EA | -0.047% | -70.6% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.045% | 67.9% | 1972 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00201 | 151.2% | -0.3045% | -46.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00207 | 134.8% | 0.2789% | 42.3% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00638 | -32.8% | 0.2091% | 31.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00158 | 130.0% | 0.2058% | 31.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00210 | 92.7% | 0.1944% | 29.5% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | 0.00598 | -32.5% | -0.1944% | -29.5% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00370 | 51.7% | 0.1914% | 29.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00168 | 112.4% | 0.1886% | 28.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00165 | 103.9% | 0.1711% | 26.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00149 | 114.4% | -0.1701% | -25.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.17 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **49,828**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
