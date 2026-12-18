# r2_ma15_overnight_macro_gap__rel_mkt

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: ``__mkt`` only on sessions with an 08:30 headline release; flat otherwise.

Family MA, catalogue idea MA15; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.07 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.27 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 14% / 8% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -0.90 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0027 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / -0.15% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 23% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.87.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.31 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | 0.10 | 0.28 |
| residual Sharpe after momentum and reversal | 0.07 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.30 |
| rank IC x 100 | -0.24 | -0.16 |
| IC t-stat | -0.90 | -0.46 |
| P&L t-stat, gross, unsmoothed | 0.32 | 0.85 |
| Sharpe, gross, best-net half-life | 0.29 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.03 |
| best-net half-life | 60 | 40 |
| style R² | 0.37 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.29 | **0.07** | 0.24 | 0.00 | 0.23 |
| unsmoothed (h0) | 0.10 | 0.07 | 0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.18 | 0.19 | -0.02 | 0.00 | 0.10 | 0.39 | 0.00 | 0.38 | -0.00 | -0.31 | -0.37 | -0.34 | -0.30 | 0.30 | 0.37 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.65 | 0.10 | -5.28% | 5.36% | 42.5% |
| 2 | -1.80 | -0.17 | -4.39% | 3.79% | 30.1% |
| 5 | -0.94 | -0.17 | -2.50% | 1.80% | 14.3% |
| 10 | -0.46 | 0.09 | -1.26% | 1.26% | 10.0% |
| 20 | -0.20 | 0.23 | -0.55% | 0.94% | 7.5% |
| 40 | -0.04 | 0.29 | -0.12% | 0.73% | 5.8% |
| 60 | -0.01 | 0.29 | -0.02% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.18 | 0.03 | -0.37 | 0.24 | 0.18 | 0.32 | -0.43 | 0.44 | -0.21 | -0.30 | -0.49 | -0.06 | 0.31 | -0.13 | 0.15 | -0.36 | -0.01 | 0.08 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 0.55 | 0.02 | 0.06 | -4.65 | 0.41 | -0.09 |
| 2013 | -0.42 | 1.18 | 0.62 | -0.08 | -6.36 | 0.97 | 0.45 |
| 2014 | -0.69 | -0.30 | -0.79 | -0.45 | -5.24 | -0.00 | -0.44 |
| 2015 | 1.30 | 0.64 | 0.32 | 1.45 | -1.89 | 0.66 | 0.36 |
| 2016 | 0.88 | -1.23 | -1.60 | 1.45 | -1.79 | -1.33 | -1.66 |
| 2017 | -1.10 | -0.63 | -1.11 | -0.98 | -5.13 | -0.59 | -1.00 |
| 2018 | -0.68 | 1.14 | 0.71 | -0.78 | -4.84 | 1.20 | 0.81 |
| 2019 | -0.48 | 0.55 | 0.27 | -0.44 | -3.44 | 0.50 | 0.25 |
| 2020 | -0.57 | 1.47 | 1.28 | 0.44 | -2.34 | 1.51 | 1.33 |
| 2021 | -0.75 | -1.03 | -1.29 | -0.51 | -4.63 | -1.01 | -1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.29

- Top 1% of name-days: 74% of the gross P&L (14% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.79% against 0.86%).
- Against the market: long side 1.00% a year (Sharpe 0.68), short side -0.14% (Sharpe -0.07; positive = its names lagged the market); long share 116%. Raw: long 8.87%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.15% | 0.14 | 0.32 |
| mid | 40% | 0.34% | 0.27 | 0.33 |
| high | 43% | 0.37% | 0.25 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.106% | -12.3% | 2284 |
| JRCC@2005-01-25 | JRCC | 0.078% | 9.1% | 103 |
| AGEN@2004-01-02 | AGEN | -0.064% | -7.4% | 17 |
| ARWR@2004-09-03 | ARWR | 0.062% | 7.2% | 1107 |
| GORO@2010-08-30 | GORO | 0.060% | 7.0% | 287 |
| HDWR@2004-01-02 |  | 0.046% | 5.4% | 1151 |
| TSLA@2010-06-29 | TSLA | -0.045% | -5.2% | 2324 |
| OSTK@2004-01-02 | OSTK | -0.043% | -5.0% | 2179 |
| LPI@2011-12-15 | LPI | 0.042% | 4.9% | 1277 |
| CONN@2004-01-02 | CONN | 0.042% | 4.9% | 1970 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-09 | OSTK@2004-01-02 | OSTK | -0.01170 | 30.7% | -0.3590% | -4.2% |  |
| 2012-11-07 | JRCC@2005-01-25 | JRCC | -0.01177 | -30.0% | 0.3531% | 4.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00238 | 134.8% | -0.3204% | -3.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00247 | 114.4% | 0.2830% | 3.3% |  |
| 2016-11-11 | GORO@2010-08-30 | GORO | -0.01923 | -14.2% | 0.2737% | 3.2% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00716 | 37.8% | -0.2706% | -3.2% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.01200 | 21.9% | 0.2623% | 3.1% |  |
| 2012-11-09 | JRCC@2005-01-25 | JRCC | -0.01177 | -19.6% | 0.2312% | 2.7% |  |
| 2016-05-09 | CLF@2004-01-02 | CLF | 0.01655 | -14.0% | -0.2311% | -2.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00238 | 92.7% | -0.2206% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: 295% of the gross P&L (12% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.14% against 0.14%).
- Against the market: long side -0.12% a year (Sharpe -0.14), short side 0.25% (Sharpe 0.32; positive = its names lagged the market); long share -84%. Raw: long 1.25%, short -1.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -68% | -0.09% | -0.19 | 0.07 |
| mid | -0% | -0.00% | -0.00 | 0.08 |
| high | 168% | 0.23% | 0.31 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.021% | 15.5% | 54 |
| NVAX@2004-01-02 | NVAX | 0.020% | 14.8% | 233 |
| BBY@2004-01-02 | BBY | 0.016% | 11.8% | 589 |
| WTW@2004-01-02 | WW | -0.015% | -11.1% | 565 |
| DRQ@2004-01-02 | DRQ | 0.015% | 10.6% | 589 |
| PETD@2004-01-02 | PDCE | 0.014% | 10.2% | 589 |
| EXAS@2004-01-02 | EXAS | -0.014% | -10.1% | 577 |
| SKYW@2004-01-02 | SKYW | -0.014% | -9.8% | 589 |
| MFRM@2011-11-18 |  | 0.014% | 9.8% | 146 |
| AAWW@2006-05-31 | AAWW | -0.013% | -9.8% | 589 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00100 | 151.2% | 0.1512% | 11.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00160 | -84.5% | 0.1353% | 9.8% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00123 | 108.0% | -0.1331% | -9.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00113 | 114.4% | 0.1289% | 9.4% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00198 | -54.7% | -0.1084% | -7.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00051 | 193.5% | -0.0978% | -7.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00076 | 112.4% | 0.0855% | 6.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00070 | 119.6% | 0.0831% | 6.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00116 | 67.9% | 0.0790% | 5.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00109 | 71.9% | -0.0782% | -5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.13 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **24,950**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
