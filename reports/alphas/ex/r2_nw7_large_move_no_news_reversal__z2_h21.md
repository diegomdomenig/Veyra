# r2_nw7_large_move_no_news_reversal__z2_h21

As main with |z[k]| >= 2, decayed over 21 sessions.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.04** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.86 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.13 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 15% / 1% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 3.92 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 3.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 1.21% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.65 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.48 | 0.31 |
| residual Sharpe after momentum and reversal | 0.86 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.74 |
| rank IC x 100 | 0.29 | 0.36 |
| IC t-stat | 3.92 | 3.97 |
| P&L t-stat, gross, unsmoothed | 1.41 | 1.00 |
| Sharpe, gross, best-net half-life | 1.04 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.22 |
| best-net half-life | 20 | 20 |
| style R² | 0.30 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.04 | **0.86** | -0.07 | 0.21 | 0.22 |
| unsmoothed (h0) | 0.48 | -0.10 | 0.06 | 0.50 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.21 | -0.01 | -0.07 | 0.07 | 0.21 | -0.14 | -0.41 | 0.05 | -0.20 | 0.08 | 0.17 | 0.19 | 0.14 | 0.08 | 0.30 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 0.48 | -2.08% | 3.17% | 25.2% |
| 2 | -0.15 | 0.73 | -0.39% | 2.03% | 16.1% |
| 5 | 0.14 | 0.91 | 0.31% | 1.50% | 11.9% |
| 10 | 0.34 | 1.03 | 0.69% | 1.13% | 9.0% |
| 20 | 0.45 | 1.04 | 0.82% | 0.83% | 6.6% |
| 40 | 0.35 | 0.85 | 0.61% | 0.63% | 5.0% |
| 60 | 0.24 | 0.70 | 0.42% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.32 | 0.31 | 0.29 | 0.31 | 0.28 | 0.28 | 0.30 | 0.25 | 0.26 | 0.28 | 0.24 | 0.23 | 0.19 | 0.17 | 0.18 | 0.13 | 0.14 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.86 | 0.04 | 1.55 | -0.39 | 0.86 | 0.04 |
| 2013 | 0.38 | 0.88 | -0.06 | 0.11 | -2.24 | 0.88 | -0.06 |
| 2014 | 0.01 | -0.90 | -1.52 | -1.63 | -3.12 | -0.90 | -1.52 |
| 2015 | 0.05 | 1.00 | 0.33 | 0.84 | -0.70 | 1.00 | 0.33 |
| 2016 | 0.55 | 1.65 | 0.97 | 0.85 | -0.64 | 1.65 | 0.97 |
| 2017 | 0.18 | 0.74 | 0.06 | -0.99 | -2.62 | 0.74 | 0.06 |
| 2018 | 0.20 | 1.14 | 0.35 | 1.75 | -0.15 | 1.14 | 0.35 |
| 2019 | 0.42 | 1.85 | 1.22 | -0.14 | -1.54 | 1.85 | 1.22 |
| 2020 | 0.35 | 0.97 | 0.63 | 0.96 | 0.31 | 0.97 | 0.63 |
| 2021 | 0.46 | 2.69 | 2.11 | 1.24 | 0.18 | 2.69 | 2.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.04

- Top 1% of name-days: 28% of the gross P&L (15% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 2.00% against 1.90%).
- Against the market: long side 0.70% a year (Sharpe 0.58), short side 1.21% (Sharpe 1.22; positive = its names lagged the market); long share 37%. Raw: long 8.56%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.64% | 0.67 | 0.37 |
| mid | 42% | 0.81% | 0.86 | 0.34 |
| high | 24% | 0.45% | 0.57 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZONA@2004-01-02 | RPRX | 0.039% | 2.0% | 672 |
| MSTR@2004-01-02 | MSTR | -0.037% | -1.9% | 2517 |
| ALLK@2018-07-19 | ALLK | 0.036% | 1.9% | 610 |
| ITCI@2014-01-31 | ITCI | 0.034% | 1.8% | 1595 |
| ENDP@2004-01-02 | ENDP | -0.033% | -1.7% | 1906 |
| GERN@2004-01-02 | GERN | 0.032% | 1.7% | 60 |
| AIMT@2015-08-06 |  | 0.031% | 1.6% | 945 |
| FOSL@2004-01-02 | FOSL | -0.030% | -1.6% | 2053 |
| MYOK@2015-10-29 |  | -0.029% | -1.5% | 749 |
| BTE@2006-03-27 | BTE | -0.028% | -1.5% | 963 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00185 | 171.6% | 0.3177% | 1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00174 | 172.2% | -0.2996% | -1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00102 | 281.1% | -0.2873% | -1.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00196 | 110.5% | 0.2171% | 1.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00269 | 76.3% | 0.2054% | 1.1% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00303 | -62.9% | 0.1908% | 1.0% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00490 | 36.2% | 0.1774% | 0.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00204 | -84.5% | 0.1723% | 0.9% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00142 | 121.7% | 0.1722% | 0.9% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00306 | 51.3% | -0.1569% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -40% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.69% against 1.34%).
- Against the market: long side 0.30% a year (Sharpe 0.16), short side 1.06% (Sharpe 0.61; positive = its names lagged the market); long share 22%. Raw: long 8.16%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.08% | 0.05 | 0.39 |
| mid | 56% | 0.75% | 0.52 | 0.34 |
| high | 39% | 0.52% | 0.47 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.092% | 6.8% | 718 |
| MGNX@2013-10-10 | MGNX | -0.079% | -5.9% | 704 |
| HRIw@2016-06-20 | HRI | 0.071% | 5.3% | 508 |
| CVT@2013-08-09 |  | -0.066% | -4.9% | 117 |
| INSM@2004-01-02 | INSM | 0.056% | 4.2% | 844 |
| BE@2018-07-25 | BE | -0.056% | -4.2% | 233 |
| MXWL@2004-01-02 | MXWL | -0.054% | -4.0% | 448 |
| CSTM@2013-05-23 | CSTM | 0.052% | 3.9% | 753 |
| ALLO@2018-10-11 | ALLO | -0.050% | -3.7% | 226 |
| OSG@2004-01-02 | OSG | -0.049% | -3.7% | 123 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00298 | 230.9% | -0.6883% | -5.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00339 | 193.5% | -0.6557% | -4.9% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00921 | 65.4% | -0.6026% | -4.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00559 | 85.3% | -0.4768% | -3.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00350 | 119.6% | 0.4185% | 3.1% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00555 | -62.2% | -0.3449% | -2.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00365 | -87.3% | -0.3189% | -2.4% | yes |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.00634 | -46.8% | -0.2967% | -2.2% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00875 | 33.8% | -0.2958% | -2.2% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00379 | -73.5% | -0.2789% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.34 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **53,594**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
