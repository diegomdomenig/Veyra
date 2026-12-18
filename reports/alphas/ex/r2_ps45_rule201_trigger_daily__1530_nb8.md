# r2_ps45_rule201_trigger_daily__1530_nb8

__1530 with the near-miss band (-10%, -8%]: catalogue variant.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.09** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.09 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.02 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 87% / 67% / 16% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0085 / -1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.04 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -1.71 |
| annual return, net of 5 bps | -2.60% |
| daily turnover | 9.6% |
| cost-model cost a year | 8.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.89% / -0.24% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.09 | -0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.09 | -0.06 |
| residual Sharpe after momentum and reversal | -0.09 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | 0.01 |
| rank IC x 100 | 0.10 | -0.17 |
| IC t-stat | 0.47 | -1.02 |
| P&L t-stat, gross, unsmoothed | -0.29 | -0.18 |
| Sharpe, gross, best-net half-life | -0.21 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.09 | **-0.09** | -0.05 | 0.04 | 0.00 |
| unsmoothed (h0) | -0.09 | -0.09 | -0.05 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.02 | 0.04 | -0.07 | 0.02 | 0.06 | -0.01 | -0.12 | -0.03 | -0.03 | 0.04 | 0.02 | 0.04 | 0.02 | -0.02 | 0.03 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.04 | -0.09 | -22.01% | 20.79% | 165.0% |
| 2 | -2.26 | -1.06 | -13.86% | 7.09% | 56.3% |
| 5 | -1.58 | -0.81 | -8.14% | 3.72% | 29.5% |
| 10 | -1.03 | -0.51 | -5.14% | 2.36% | 18.7% |
| 20 | -0.66 | -0.28 | -3.28% | 1.64% | 13.0% |
| 40 | -0.50 | -0.21 | -2.63% | 1.30% | 10.3% |
| 60 | -0.47 | -0.21 | -2.60% | 1.21% | 9.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.53 | 0.28 | -0.25 | 0.25 | -0.05 | -0.21 | -0.14 | 0.04 | 0.20 | 0.01 | 0.11 | 0.14 | -0.14 | -0.06 | -0.01 | 0.15 | -0.23 | 0.06 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.20 | -0.97 | -2.78 | -0.97 | -2.78 | -1.06 | -1.16 |
| 2013 | 1.38 | 0.02 | -1.77 | 0.02 | -1.77 | -0.80 | -1.20 |
| 2014 | -1.50 | 0.51 | -1.31 | 0.51 | -1.31 | -0.52 | -0.94 |
| 2015 | 0.76 | -0.18 | -2.45 | -0.18 | -2.45 | -1.18 | -1.65 |
| 2016 | 0.41 | -0.32 | -1.83 | -0.32 | -1.83 | 1.42 | 0.94 |
| 2017 | 0.18 | 0.24 | -1.66 | 0.24 | -1.66 | -0.55 | -0.95 |
| 2018 | -0.37 | 0.33 | -2.09 | 0.33 | -2.09 | -0.31 | -0.76 |
| 2019 | -0.46 | 0.57 | -1.65 | 0.57 | -1.65 | 0.49 | -0.05 |
| 2020 | 0.53 | -1.82 | -4.03 | -1.82 | -4.03 | 1.00 | 0.59 |
| 2021 | 1.17 | 0.79 | -1.22 | 0.79 | -1.22 | 0.57 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.09

- Top 1% of name-days: 87% of the gross P&L (67% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.23% against -0.98%).
- Against the market: long side -9.86% a year (Sharpe -1.03), short side 8.89% (Sharpe 0.98; positive = its names lagged the market); long share 1021%. Raw: long -1.79%, short 0.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | -0.68% | -0.11 | 0.33 |
| mid | 150% | -1.47% | -0.18 | 0.33 |
| high | -119% | 1.17% | 0.22 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 |  | -1.257% | 127.7% | 1307 |
| GDP@2004-01-02 | GDP | 0.498% | -50.6% | 683 |
| I@2013-04-18 | I | -0.493% | 50.1% | 409 |
| AVII@2004-01-02 | SRPT | -0.452% | 46.0% | 2209 |
| TACX@2004-01-27 | HMNY | -0.432% | 43.9% | 77 |
| APPY@2007-08-28 | RIOT | 0.421% | -42.8% | 429 |
| UNXLD@2010-12-10 | UNXL | 0.421% | -42.8% | 358 |
| CLF@2004-01-02 | CLF | 0.389% | -39.6% | 2090 |
| ESPR@2013-06-26 | ESPR | 0.374% | -38.0% | 1704 |
| ARIA@2004-01-02 |  | 0.373% | -37.9% | 1153 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.11684 | 108.0% | -12.6197% | 128.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.03383 | 199.7% | -6.7564% | 68.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.04367 | 74.1% | 3.2382% | -33.0% |  |
| 2018-05-17 | BOLD@2016-07-20 | BOLD | 0.14248 | 21.9% | 3.1224% | -31.8% |  |
| 2014-11-28 | GDP@2004-01-02 | GDP | -0.08900 | -34.2% | 3.0471% | -31.0% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.06729 | 43.1% | 2.8980% | -29.5% |  |
| 2014-07-10 | LL@2007-11-09 | LL | -0.12965 | -21.5% | 2.7929% | -28.4% |  |
| 2014-07-22 | HLF@2004-12-16 | HLF | 0.10583 | 25.5% | 2.6936% | -27.4% |  |
| 2016-09-06 | DVAX@2004-02-19 | DVAX | 0.09366 | 28.3% | 2.6526% | -27.0% |  |
| 2013-07-09 | XXIA@2004-01-02 | XXIA | 0.13373 | -19.4% | -2.5932% | 26.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.14 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **45,978**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
