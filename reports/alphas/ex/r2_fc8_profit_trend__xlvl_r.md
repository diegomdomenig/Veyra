# r2_fc8_profit_trend__xlvl_r

The rank of the main slope minus its cross-sectional fit on the rank of the gross-profitability level.

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.43 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 13% / 67% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 3.37 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / -0.54% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.16 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.42 | 0.14 |
| residual Sharpe after momentum and reversal | 0.43 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.16 |
| rank IC x 100 | 0.32 | 0.34 |
| IC t-stat | 3.37 | 3.32 |
| P&L t-stat, gross, unsmoothed | 1.26 | 0.42 |
| Sharpe, gross, best-net half-life | 0.50 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | -0.10 |
| best-net half-life | 60 | 10 |
| style R² | 0.10 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.43** | 0.08 | 0.00 | 0.05 |
| unsmoothed (h0) | 0.42 | 0.32 | 0.14 | -0.01 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.01 | 0.01 | 0.01 | 0.01 | -0.01 | 0.24 | -0.00 | 0.11 | 0.01 | 0.00 | -0.05 | -0.02 | -0.02 | 0.20 | 0.10 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.42 | 0.07% | 0.40% | 3.1% |
| 2 | 0.08 | 0.42 | 0.14% | 0.34% | 2.7% |
| 5 | 0.11 | 0.45 | 0.19% | 0.32% | 2.5% |
| 10 | 0.13 | 0.46 | 0.23% | 0.31% | 2.4% |
| 20 | 0.16 | 0.48 | 0.27% | 0.30% | 2.3% |
| 40 | 0.16 | 0.48 | 0.27% | 0.29% | 2.3% |
| 60 | 0.19 | 0.50 | 0.32% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.32 | 0.31 | 0.31 | 0.31 | 0.30 | 0.30 | 0.29 | 0.29 | 0.28 | 0.29 | 0.28 | 0.28 | 0.27 | 0.27 | 0.27 | 0.27 | 0.28 | 0.27 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.98 | 1.02 | 0.70 | 1.62 | 1.23 | 1.02 | 0.70 |
| 2013 | 0.26 | 0.44 | 0.05 | 0.49 | 0.03 | 0.44 | 0.05 |
| 2014 | 0.87 | 3.27 | 2.89 | 3.02 | 2.56 | 3.27 | 2.89 |
| 2015 | 0.65 | 1.05 | 0.69 | 0.50 | 0.06 | 1.05 | 0.69 |
| 2016 | 0.18 | -0.50 | -0.82 | -0.75 | -1.11 | -0.50 | -0.82 |
| 2017 | 0.67 | 0.19 | -0.09 | 0.70 | 0.37 | 0.19 | -0.09 |
| 2018 | -0.10 | -0.03 | -0.34 | -0.42 | -0.79 | -0.03 | -0.34 |
| 2019 | -0.28 | 0.25 | -0.11 | -0.60 | -1.04 | 0.25 | -0.11 |
| 2020 | -0.61 | -1.20 | -1.50 | -1.85 | -2.19 | -1.20 | -1.50 |
| 2021 | 0.56 | 1.45 | 1.18 | 2.06 | 1.74 | 1.45 | 1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: 27% of the gross P&L (13% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.83% against 0.85%).
- Against the market: long side 1.39% a year (Sharpe 0.78), short side -0.54% (Sharpe -0.31; positive = its names lagged the market); long share 163%. Raw: long 9.26%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.13% | 0.14 | 0.31 |
| mid | 61% | 0.52% | 0.54 | 0.32 |
| high | 23% | 0.20% | 0.23 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | 0.072% | 8.4% | 795 |
| FLGT@2016-09-29 | FLGT | 0.072% | 8.4% | 442 |
| EXAS@2004-01-02 | EXAS | 0.060% | 7.0% | 1974 |
| GPAC@2015-10-29 | PRPL | 0.057% | 6.7% | 442 |
| DDS@2004-01-02 | DDS | 0.054% | 6.3% | 2460 |
| SPWRA@2008-09-30 | SPWR | 0.053% | 6.3% | 2205 |
| NVCR@2015-10-02 | NVCR | 0.053% | 6.2% | 1051 |
| LE@2014-04-07 | LE | 0.053% | 6.2% | 1653 |
| HZNP@2011-07-28 | HZNP | 0.049% | 5.7% | 1993 |
| YELP@2012-03-02 | YELP | 0.047% | 5.5% | 1973 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00519 | 51.7% | 0.2681% | 3.1% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00796 | -32.8% | 0.2605% | 3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00154 | 151.2% | -0.2332% | -2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00134 | 170.8% | 0.2283% | 2.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00169 | 130.0% | 0.2192% | 2.6% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00672 | -27.6% | -0.1851% | -2.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00188 | 91.1% | 0.1716% | 2.0% |  |
| 2012-02-23 | GTI@2004-01-02 | GTI | -0.01218 | -14.1% | 0.1714% | 2.0% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00267 | 61.9% | -0.1652% | -1.9% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00869 | 18.8% | -0.1632% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 16% of the gross P&L (12% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.71% against 0.72%).
- Against the market: long side 1.26% a year (Sharpe 0.69), short side -0.55% (Sharpe -0.33; positive = its names lagged the market); long share 178%. Raw: long 9.13%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.08% | 0.09 | 0.31 |
| mid | 49% | 0.35% | 0.37 | 0.32 |
| high | 39% | 0.28% | 0.31 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.068% | 9.4% | 1653 |
| FLGT@2016-09-29 | FLGT | 0.063% | 8.8% | 442 |
| NVCR@2015-10-02 | NVCR | 0.059% | 8.2% | 1051 |
| RUBI@2014-04-02 | MGNI | 0.058% | 8.1% | 795 |
| EXAS@2004-01-02 | EXAS | 0.057% | 7.9% | 1972 |
| YELP@2012-03-02 | YELP | 0.051% | 7.1% | 1973 |
| ETSY@2015-04-16 | ETSY | 0.049% | 6.8% | 1219 |
| GPAC@2015-10-29 | PRPL | 0.049% | 6.8% | 442 |
| REGI@2012-01-19 | REGI | 0.048% | 6.6% | 2098 |
| HZNP@2011-07-28 | HZNP | 0.047% | 6.6% | 1993 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00545 | 51.7% | 0.2818% | 3.9% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00723 | -32.8% | 0.2368% | 3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00125 | 170.8% | 0.2130% | 3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00131 | 151.2% | -0.1973% | -2.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00148 | 130.0% | 0.1927% | 2.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00202 | -92.8% | 0.1870% | 2.6% | yes |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00615 | -27.6% | -0.1695% | -2.4% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00892 | 18.8% | -0.1676% | -2.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00173 | 92.5% | 0.1603% | 2.2% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00208 | -75.5% | -0.1572% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.49 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **40,406**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
