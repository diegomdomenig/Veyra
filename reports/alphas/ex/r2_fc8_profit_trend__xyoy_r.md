# r2_fc8_profit_trend__xyoy_r

The rank of the main slope minus its cross-sectional fit on the rank of the latest year-on-year change.

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.25 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / -0.68% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | -0.04 |
| residual Sharpe after momentum and reversal | 0.27 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | -0.00 |
| rank IC x 100 | 0.09 | 0.09 |
| IC t-stat | 1.10 | 0.98 |
| P&L t-stat, gross, unsmoothed | 0.60 | -0.12 |
| Sharpe, gross, best-net half-life | 0.27 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.27** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.19 | 0.17 | 0.02 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.04 | -0.01 | -0.01 | 0.03 | 0.04 | 0.01 | 0.00 | 0.10 | -0.07 | 0.09 | -0.00 | 0.03 | 0.00 | 0.07 | 0.04 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.19 | -0.42% | 0.47% | 3.7% |
| 2 | -0.20 | 0.20 | -0.32% | 0.38% | 3.0% |
| 5 | -0.16 | 0.22 | -0.25% | 0.35% | 2.8% |
| 10 | -0.14 | 0.23 | -0.22% | 0.33% | 2.6% |
| 20 | -0.12 | 0.23 | -0.20% | 0.31% | 2.5% |
| 40 | -0.11 | 0.23 | -0.18% | 0.30% | 2.4% |
| 60 | -0.06 | 0.27 | -0.10% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 | 0.10 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | -0.56 | -0.92 | -0.26 | -0.78 | -0.56 | -0.92 |
| 2013 | 0.10 | 0.27 | -0.16 | 0.60 | 0.05 | 0.27 | -0.16 |
| 2014 | 0.61 | 2.98 | 2.55 | 2.91 | 2.33 | 2.98 | 2.55 |
| 2015 | 0.43 | 0.85 | 0.47 | 0.15 | -0.38 | 0.85 | 0.47 |
| 2016 | -0.01 | -0.16 | -0.53 | -0.73 | -1.20 | -0.16 | -0.53 |
| 2017 | 0.29 | -0.68 | -1.04 | -0.37 | -0.82 | -0.68 | -1.04 |
| 2018 | -0.27 | 0.22 | -0.12 | -0.19 | -0.65 | 0.22 | -0.12 |
| 2019 | -0.12 | 1.05 | 0.67 | 0.08 | -0.44 | 1.05 | 0.67 |
| 2020 | -0.56 | -0.75 | -1.02 | -0.96 | -1.31 | -0.75 | -1.02 |
| 2021 | 0.23 | 0.83 | 0.55 | 1.49 | 1.11 | 0.83 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: 90% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.39% against 0.44%).
- Against the market: long side 1.13% a year (Sharpe 0.69), short side -0.68% (Sharpe -0.39; positive = its names lagged the market); long share 251%. Raw: long 8.99%, short -8.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.02% | 0.02 | 0.31 |
| mid | 107% | 0.47% | 0.52 | 0.32 |
| high | -11% | -0.05% | -0.06 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.153% | 34.5% | 2285 |
| RUBI@2014-04-02 | MGNI | 0.067% | 15.2% | 795 |
| NIHD@2004-01-02 | NIHD | -0.066% | -14.9% | 383 |
| FLGT@2016-09-29 | FLGT | 0.064% | 14.5% | 442 |
| ERTS@2004-01-02 | EA | -0.051% | -11.4% | 2517 |
| MU@2004-01-02 | MU | -0.049% | -10.9% | 2308 |
| X@2004-01-02 | X | -0.048% | -10.8% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.047% | 10.6% | 2205 |
| CRM@2004-06-23 | CRM | -0.047% | -10.5% | 2517 |
| GILD@2004-01-02 | GILD | -0.046% | -10.5% | 2480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00249 | 134.8% | 0.3363% | 7.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00173 | 151.2% | -0.2614% | -5.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00200 | 130.0% | 0.2602% | 5.9% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | 0.00750 | -32.5% | -0.2438% | -5.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00230 | 103.9% | 0.2385% | 5.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00138 | 172.2% | -0.2371% | -5.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00252 | 92.7% | 0.2333% | 5.3% |  |
| 2012-04-26 | NIHD@2004-01-02 | NIHD | 0.01001 | -23.2% | -0.2319% | -5.2% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00650 | -32.8% | 0.2129% | 4.8% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00633 | -27.6% | -0.1744% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.25% against 0.30%).
- Against the market: long side 1.12% a year (Sharpe 0.69), short side -0.83% (Sharpe -0.50; positive = its names lagged the market); long share 383%. Raw: long 8.99%, short -8.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.05% | -0.05 | 0.31 |
| mid | 121% | 0.36% | 0.41 | 0.32 |
| high | -5% | -0.02% | -0.02 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.112% | 37.4% | 2285 |
| RUBI@2014-04-02 | MGNI | 0.058% | 19.6% | 795 |
| KMRT@2004-01-02 | SHLD | -0.058% | -19.6% | 1490 |
| YELP@2012-03-02 | YELP | 0.054% | 18.3% | 1973 |
| FLGT@2016-09-29 | FLGT | 0.052% | 17.5% | 442 |
| ETSY@2015-04-16 | ETSY | 0.051% | 17.2% | 1219 |
| LE@2014-04-07 | LE | 0.050% | 16.7% | 1653 |
| CONN@2004-01-02 | CONN | -0.046% | -15.6% | 1653 |
| STMP@2004-01-02 |  | -0.046% | -15.3% | 2072 |
| CRM@2004-06-23 | CRM | -0.045% | -15.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00185 | 151.2% | -0.2797% | -9.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00205 | 134.8% | 0.2758% | 9.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00168 | 130.0% | 0.2190% | 7.4% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00651 | -32.8% | 0.2133% | 7.2% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | 0.00646 | -32.5% | -0.2099% | -7.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00185 | 112.4% | 0.2078% | 7.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00207 | 92.7% | 0.1923% | 6.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00102 | 172.2% | -0.1763% | -5.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00151 | 114.4% | -0.1730% | -5.8% |  |
| 2012-04-26 | NIHD@2004-01-02 | NIHD | 0.00732 | -23.2% | -0.1696% | -5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.29 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **40,350**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
