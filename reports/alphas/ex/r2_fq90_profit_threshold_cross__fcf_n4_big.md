# r2_fq90_profit_threshold_cross__fcf_n4_big

Free-cash-flow crossing, streak 4, events in the 1,000 largest names only.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 39% / 61% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.79 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0048 / 1.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 1.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.35 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.57 | 0.34 |
| residual Sharpe after momentum and reversal | 0.51 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.35 |
| rank IC x 100 | 0.36 | 0.26 |
| IC t-stat | 2.79 | 1.80 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.05 |
| Sharpe, gross, best-net half-life | 0.55 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.14 |
| best-net half-life | 5 | 20 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.57 | **0.51** | 0.11 | 0.00 | 0.03 |
| unsmoothed (h0) | 0.57 | 0.51 | 0.11 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | 0.09 | -0.05 | -0.00 | -0.04 | 0.15 | -0.02 | 0.04 | 0.04 | -0.03 | -0.09 | -0.05 | -0.15 | 0.12 | 0.07 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.57 | 0.41% | 0.98% | 7.8% |
| 2 | 0.27 | 0.57 | 0.78% | 0.61% | 4.8% |
| 5 | 0.28 | 0.55 | 0.81% | 0.50% | 3.9% |
| 10 | 0.27 | 0.52 | 0.77% | 0.42% | 3.4% |
| 20 | 0.26 | 0.49 | 0.69% | 0.38% | 3.0% |
| 40 | 0.20 | 0.43 | 0.49% | 0.33% | 2.6% |
| 60 | 0.15 | 0.39 | 0.36% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.38 | 0.37 | 0.39 | 0.39 | 0.43 | 0.43 | 0.40 | 0.42 | 0.39 | 0.35 | 0.36 | 0.35 | 0.32 | 0.31 | 0.31 | 0.30 | 0.34 | 0.31 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.82 | 1.50 | 1.70 | 1.24 | 1.91 | 1.62 |
| 2013 | 0.59 | -0.21 | -0.49 | -0.15 | -0.51 | -0.25 | -0.50 |
| 2014 | 0.34 | 0.24 | -0.14 | 0.14 | -0.37 | 0.08 | -0.25 |
| 2015 | 0.61 | 0.90 | 0.59 | 1.06 | 0.61 | 0.73 | 0.46 |
| 2016 | 0.09 | 1.49 | 1.13 | 1.60 | 1.08 | 1.60 | 1.32 |
| 2017 | 0.35 | -0.17 | -0.52 | 0.12 | -0.40 | -0.36 | -0.66 |
| 2018 | -0.36 | 2.01 | 1.67 | 1.83 | 1.37 | 1.91 | 1.60 |
| 2019 | 0.47 | 0.17 | -0.10 | 0.50 | 0.11 | -0.24 | -0.48 |
| 2020 | 0.70 | -0.06 | -0.29 | -0.14 | -0.49 | 0.11 | -0.09 |
| 2021 | 0.82 | 0.18 | -0.09 | -0.22 | -0.62 | 0.45 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.57

- Top 1% of name-days: 6% of the gross P&L (39% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.63% against 1.64%).
- Against the market: long side 0.28% a year (Sharpe 0.11), short side 1.36% (Sharpe 0.50; positive = its names lagged the market); long share 17%. Raw: long 7.65%, short -6.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.10% | 0.16 | 0.04 |
| mid | 23% | 0.37% | 0.21 | 0.34 |
| high | 71% | 1.16% | 0.46 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.212% | 12.9% | 1727 |
| Z@2011-07-20 | Z | 0.201% | 12.3% | 2104 |
| CCw@2015-06-19 | CC | 0.177% | 10.8% | 1323 |
| HUN@2005-02-11 | HUN | -0.158% | -9.7% | 2494 |
| SPWRA@2008-09-30 | SPWR | 0.148% | 9.0% | 1486 |
| ESV@2004-01-02 | ESV | 0.147% | 8.9% | 1444 |
| TWLO@2016-06-23 | TWLO | 0.138% | 8.4% | 1110 |
| WYNN@2004-01-02 | WYNN | 0.136% | 8.3% | 2494 |
| NKTR@2004-01-02 | NKTR | -0.131% | -8.0% | 1354 |
| AR@2013-10-10 | AR | 0.129% | 7.9% | 1331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.01736 | 55.9% | -0.9708% | -5.9% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | 0.01367 | 54.5% | 0.7442% | 4.5% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01322 | 55.4% | 0.7320% | 4.5% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01503 | -45.8% | -0.6893% | -4.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.01049 | 64.9% | 0.6803% | 4.2% |  |
| 2019-08-01 | PS@2018-05-17 | PS | 0.01696 | -39.5% | -0.6703% | -4.1% |  |
| 2018-11-07 | TWLO@2016-06-23 | TWLO | 0.01819 | 35.4% | 0.6445% | 3.9% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.01603 | -39.2% | 0.6281% | 3.8% |  |
| 2020-03-18 | CWK@2018-08-02 | CWK | 0.01943 | -32.1% | -0.6243% | -3.8% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.01121 | 55.5% | -0.6216% | -3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: 20% of the gross P&L (38% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.64% against 1.64%).
- Against the market: long side 0.29% a year (Sharpe 0.11), short side 1.34% (Sharpe 0.48; positive = its names lagged the market); long share 18%. Raw: long 7.36%, short -5.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.14% | 0.21 | 0.04 |
| mid | 15% | 0.25% | 0.14 | 0.34 |
| high | 76% | 1.25% | 0.49 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.210% | 12.8% | 1370 |
| SPWRA@2008-09-30 | SPWR | 0.176% | 10.7% | 934 |
| Z@2011-07-20 | Z | 0.176% | 10.7% | 2091 |
| CCw@2015-06-19 | CC | 0.159% | 9.7% | 1075 |
| ESV@2004-01-02 | ESV | 0.156% | 9.5% | 1192 |
| HUN@2005-02-11 | HUN | -0.153% | -9.4% | 2472 |
| TWLO@2016-06-23 | TWLO | 0.142% | 8.7% | 1019 |
| WYNN@2004-01-02 | WYNN | 0.137% | 8.4% | 2481 |
| AMLN@2004-01-02 |  | 0.129% | 7.9% | 141 |
| NFLX@2004-01-02 | NFLX | -0.129% | -7.9% | 2471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.01741 | 55.9% | -0.9739% | -6.0% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01756 | -45.8% | -0.8049% | -4.9% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01344 | 55.4% | 0.7438% | 4.5% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | 0.01351 | 54.5% | 0.7354% | 4.5% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.01073 | 64.9% | 0.6958% | 4.3% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.01223 | 55.5% | -0.6781% | -4.1% |  |
| 2019-08-01 | PS@2018-05-17 | PS | 0.01642 | -39.5% | -0.6492% | -4.0% |  |
| 2020-03-18 | CWK@2018-08-02 | CWK | 0.01968 | -32.1% | -0.6323% | -3.9% |  |
| 2018-11-07 | TWLO@2016-06-23 | TWLO | 0.01760 | 35.4% | 0.6237% | 3.8% |  |
| 2013-06-24 | ISIS@2004-01-02 | ISIS | 0.02007 | 29.2% | 0.5868% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.36 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **91,611**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
