# r2_nw7_large_move_no_news_reversal__up_listonly_hold42

__up_hold42 on LIST-only up moves (a movers-list or 6+ ticker article and no other coverage: variant b).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.12** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.08 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.21 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -16% / 31% / 6% |
| rank IC (1 session ahead), mean | -0.0054 |
| IC information ratio, annualised | -0.94 |
| IC t-stat (Newey-West, 10 lags) | -2.90 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0103 / -2.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.71 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.80 |
| Sharpe, net, traded one session later | 0.76 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 2.06% |
| daily turnover | 4.8% |
| cost-model cost a year | 2.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.57% / 3.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 1.14 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.82 | 0.80 |
| residual Sharpe after momentum and reversal | 1.08 | 1.15 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 1.23 |
| rank IC x 100 | -0.54 | -0.10 |
| IC t-stat | -2.90 | -0.75 |
| P&L t-stat, gross, unsmoothed | 2.71 | 2.56 |
| Sharpe, gross, best-net half-life | 1.12 | 1.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 | 0.90 |
| best-net half-life | 10 | 10 |
| style R² | 0.04 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.12 | **1.08** | -0.01 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.82 | 0.71 | -0.00 | 0.13 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.08 | 0.04 | 0.01 | -0.04 | -0.02 | -0.07 | 0.08 | -0.09 | -0.05 | 0.03 | 0.05 | -0.01 | -0.01 | 0.04 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 0.82 | 1.02% | 1.22% | 9.7% |
| 2 | 0.46 | 0.81 | 1.35% | 0.82% | 6.5% |
| 5 | 0.63 | 0.97 | 1.77% | 0.71% | 5.6% |
| 10 | 0.80 | 1.12 | 2.06% | 0.60% | 4.8% |
| 20 | 0.62 | 0.95 | 1.47% | 0.51% | 4.0% |
| 40 | 0.33 | 0.65 | 0.69% | 0.41% | 3.3% |
| 60 | 0.12 | 0.43 | 0.25% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.54 | -0.55 | -0.53 | -0.51 | -0.43 | -0.45 | -0.56 | -0.50 | -0.49 | -0.45 | -0.52 | -0.55 | -0.53 | -0.56 | -0.62 | -0.60 | -0.52 | -0.59 | -0.52 | -0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.63 | 1.47 | 1.13 | 1.06 | 0.57 | 1.47 | 1.13 |
| 2013 | -1.24 | 0.64 | 0.36 | 0.56 | 0.04 | 0.64 | 0.36 |
| 2014 | -1.15 | 0.19 | -0.13 | -1.31 | -1.71 | 0.19 | -0.13 |
| 2015 | -0.72 | 2.06 | 1.69 | 0.88 | 0.34 | 2.06 | 1.69 |
| 2016 | -0.80 | -0.13 | -0.45 | 0.35 | -0.27 | -0.13 | -0.45 |
| 2017 | 0.03 | 1.02 | 0.68 | 0.49 | 0.01 | 1.02 | 0.68 |
| 2018 | 0.14 | 2.02 | 1.66 | 2.46 | 1.95 | 2.02 | 1.66 |
| 2019 | -0.14 | 2.63 | 2.29 | 2.45 | 1.86 | 2.63 | 2.29 |
| 2020 | 0.19 | 0.91 | 0.57 | 1.11 | 0.69 | 0.91 | 0.57 |
| 2021 | -1.35 | 0.85 | 0.55 | 0.86 | 0.47 | 0.85 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.12

- Top 1% of name-days: -16% of the gross P&L (31% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 2.94% against 2.90%).
- Against the market: long side -0.57% a year (Sharpe -0.37), short side 3.45% (Sharpe 1.14; positive = its names lagged the market); long share -20%. Raw: long 6.88%, short -3.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.15% | 0.75 | 0.30 |
| mid | 44% | 1.27% | 0.74 | 0.32 |
| high | 17% | 0.48% | 0.33 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | -0.175% | -6.0% | 2452 |
| AVII@2004-01-02 | SRPT | 0.152% | 5.2% | 2278 |
| ARIA@2004-01-02 |  | 0.129% | 4.4% | 1192 |
| SINA@2004-01-02 |  | 0.106% | 3.7% | 2262 |
| ITMN@2004-01-02 |  | -0.104% | -3.6% | 649 |
| MAKO@2008-02-14 |  | -0.098% | -3.4% | 488 |
| GERN@2004-01-02 | GERN | 0.088% | 3.0% | 81 |
| DVAX@2004-02-19 | DVAX | 0.087% | 3.0% | 1029 |
| REXX@2007-07-25 | REXX | 0.086% | 3.0% | 772 |
| ISIS@2004-01-02 | IONS | -0.084% | -2.9% | 2452 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00565 | 170.8% | -0.9645% | -3.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00850 | 92.4% | -0.7859% | -2.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00842 | 88.3% | -0.7434% | -2.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00956 | 74.1% | -0.7091% | -2.4% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.01462 | -48.4% | 0.7083% | 2.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00580 | 109.7% | -0.6364% | -2.2% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00922 | -66.0% | 0.6081% | 2.1% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.01385 | 41.2% | -0.5704% | -2.0% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.01030 | -54.9% | 0.5651% | 1.9% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00876 | -62.9% | 0.5510% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: -73% of the gross P&L (36% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.66% against 2.48%).
- Against the market: long side -0.42% a year (Sharpe -0.28), short side 2.87% (Sharpe 0.84; positive = its names lagged the market); long share -17%. Raw: long 7.11%, short -4.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.59% | 0.33 | 0.29 |
| mid | 49% | 1.21% | 0.60 | 0.30 |
| high | 27% | 0.68% | 0.40 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.202% | 8.1% | 2148 |
| X@2004-01-02 | X | -0.187% | -7.6% | 2302 |
| ITMN@2004-01-02 |  | -0.181% | -7.3% | 571 |
| ARIA@2004-01-02 |  | 0.174% | 7.0% | 1061 |
| AMC@2013-12-18 | AMC | -0.120% | -4.9% | 1396 |
| AVN@2004-01-02 |  | -0.112% | -4.5% | 164 |
| ESPR@2013-06-26 | ESPR | -0.109% | -4.4% | 1667 |
| BE@2018-07-25 | BE | -0.105% | -4.2% | 547 |
| NLNK@2011-11-11 | NLNK | -0.101% | -4.1% | 921 |
| GME@2004-01-02 | GME | -0.100% | -4.1% | 2070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01276 | 170.8% | -2.1795% | -8.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.01321 | 85.3% | -1.1267% | -4.6% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.01228 | -66.0% | 0.8103% | 3.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00811 | 95.2% | -0.7725% | -3.1% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.01395 | -54.9% | 0.7653% | 3.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00661 | 109.7% | -0.7251% | -2.9% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00941 | 74.1% | -0.6975% | -2.8% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.01392 | -48.4% | 0.6742% | 2.7% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00881 | 71.6% | -0.6305% | -2.5% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.01089 | 54.5% | -0.5932% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.57 | -0.51 | -0.50 |

## Trials

Trials in this window, every evaluation counted: **55,610**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
