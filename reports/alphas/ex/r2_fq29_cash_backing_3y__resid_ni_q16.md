# r2_fq29_cash_backing_3y__resid_ni_q16

__resid_ni over 16 quarters: the 16-quarter score at equal 16-quarter profitability.

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.05 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.94 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 12% / -14% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.26 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.69% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.80 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.72 | 0.61 |
| residual Sharpe after momentum and reversal | 1.05 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.78 |
| rank IC x 100 | 0.18 | 0.21 |
| IC t-stat | 2.26 | 2.54 |
| P&L t-stat, gross, unsmoothed | 2.22 | 1.91 |
| Sharpe, gross, best-net half-life | 0.90 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.41 |
| best-net half-life | 20 | 20 |
| style R² | 0.15 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.95 | **1.05** | 0.07 | -0.07 | 0.08 |
| unsmoothed (h0) | 0.72 | 0.80 | 0.06 | -0.07 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.11 | 0.04 | 0.01 | 0.01 | -0.01 | 0.14 | 0.16 | -0.02 | 0.04 | -0.13 | -0.29 | -0.19 | -0.19 | 0.06 | 0.15 | 1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.72 | -0.15% | 1.08% | 8.6% |
| 2 | 0.05 | 0.80 | 0.07% | 0.95% | 7.5% |
| 5 | 0.25 | 0.93 | 0.38% | 0.78% | 6.2% |
| 10 | 0.52 | 0.95 | 0.78% | 0.40% | 3.2% |
| 20 | 0.56 | 0.90 | 0.82% | 0.27% | 2.1% |
| 40 | 0.52 | 0.86 | 0.77% | 0.26% | 2.1% |
| 60 | 0.47 | 0.82 | 0.70% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.16 | 0.16 | 0.15 | 0.16 | 0.16 | 0.15 | 0.17 | 0.18 | 0.18 | 0.19 | 0.19 | 0.20 | 0.19 | 0.17 | 0.17 | 0.15 | 0.16 | 0.17 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.50 | 0.06 | 0.59 | 0.10 | 0.49 | 0.05 |
| 2013 | -0.06 | -0.31 | -0.77 | -0.22 | -0.78 | -0.32 | -0.76 |
| 2014 | 0.44 | 1.66 | 1.24 | 1.43 | 0.83 | 1.69 | 1.33 |
| 2015 | 0.40 | 2.30 | 1.81 | 1.68 | 0.79 | 2.18 | 1.81 |
| 2016 | 0.22 | 1.07 | 0.62 | 0.32 | -0.58 | 0.67 | 0.35 |
| 2017 | 0.31 | 0.59 | 0.09 | 1.20 | 0.10 | 0.74 | 0.38 |
| 2018 | 0.54 | 2.01 | 1.56 | 1.92 | 0.88 | 2.10 | 1.76 |
| 2019 | -0.24 | -1.04 | -1.56 | -1.09 | -2.16 | -1.37 | -1.76 |
| 2020 | -0.51 | -0.29 | -0.66 | -0.62 | -1.34 | -0.13 | -0.44 |
| 2021 | 0.54 | 2.70 | 2.33 | 2.22 | 1.39 | 2.65 | 2.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.95

- Top 1% of name-days: 45% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.36% against 1.43%).
- Against the market: long side 0.71% a year (Sharpe 0.52), short side 0.72% (Sharpe 0.53; positive = its names lagged the market); long share 50%. Raw: long 8.58%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.16% | 0.18 | 0.32 |
| mid | 35% | 0.49% | 0.58 | 0.33 |
| high | 54% | 0.77% | 1.01 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.084% | 5.9% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.075% | -5.3% | 2365 |
| EXAS@2004-01-02 | EXAS | -0.060% | -4.2% | 2370 |
| TTD@2016-09-21 | TTD | -0.057% | -4.0% | 1039 |
| MED@2004-01-02 | MED | 0.055% | 3.9% | 2363 |
| ZGNX@2010-11-23 | ZGNX | -0.050% | -3.5% | 1574 |
| ITMN@2004-01-02 |  | -0.048% | -3.3% | 538 |
| BOOT@2014-10-30 | BOOT | -0.047% | -3.3% | 1469 |
| NVDA@2004-01-02 | NVDA | 0.045% | 3.2% | 2406 |
| PAYC@2014-04-15 | PAYC | -0.045% | -3.2% | 1700 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00114 | 281.1% | 0.3197% | 2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00152 | 199.7% | -0.3044% | -2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00158 | 172.2% | -0.2721% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00114 | 230.9% | -0.2624% | -1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00149 | 170.8% | -0.2549% | -1.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00228 | 97.6% | -0.2223% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00157 | 130.4% | -0.2050% | -1.4% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00180 | 108.3% | 0.1947% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00064 | 295.4% | 0.1893% | 1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00115 | 151.2% | 0.1736% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: 36% of the gross P&L (13% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.12% against 1.17%).
- Against the market: long side 0.32% a year (Sharpe 0.19), short side 0.86% (Sharpe 0.54; positive = its names lagged the market); long share 27%. Raw: long 8.18%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.13% | 0.13 | 0.33 |
| mid | 20% | 0.23% | 0.24 | 0.34 |
| high | 69% | 0.81% | 0.95 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.083% | -7.0% | 1311 |
| TTD@2016-09-21 | TTD | -0.079% | -6.7% | 972 |
| TSLA@2010-06-29 | TSLA | -0.071% | -6.0% | 2011 |
| RUN@2015-08-05 | RUN | -0.065% | -5.6% | 1202 |
| STRP@2013-08-01 | STRP | 0.060% | 5.1% | 551 |
| MED@2004-01-02 | MED | 0.056% | 4.8% | 2002 |
| LE@2014-04-07 | LE | -0.055% | -4.7% | 1424 |
| ADPT@2014-06-25 | ADPT | 0.054% | 4.6% | 420 |
| CDIS@2004-01-02 | HLX | 0.053% | 4.5% | 1653 |
| PAYC@2014-04-15 | PAYC | -0.053% | -4.5% | 1472 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00339 | 130.4% | -0.4426% | -3.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00128 | 281.1% | 0.3600% | 3.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00119 | 295.4% | 0.3523% | 3.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00150 | 199.7% | -0.2992% | -2.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00173 | 172.2% | -0.2978% | -2.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00160 | 170.8% | -0.2740% | -2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00166 | 151.2% | 0.2503% | 2.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00220 | 97.6% | -0.2145% | -1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00147 | 146.0% | -0.2145% | -1.8% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.00557 | 35.7% | -0.1990% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.11 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **52,474**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
