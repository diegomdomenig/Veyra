# r2_pa26_sparse_basket_coint__1530_hl10

__1530 with the spread's half-life capped at 10 sessions.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.33** |
| Sharpe, gross, unsmoothed | 1.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.30 / 1.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.41 / 1.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 13% / 13% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.76 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.14 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.91 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.42% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.33 | 1.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.33 | 1.23 |
| residual Sharpe after momentum and reversal | 1.30 | 1.19 |
| Sharpe, gross, returns clipped at ±30% | 1.41 | 1.30 |
| rank IC x 100 | 0.08 | 0.04 |
| IC t-stat | 0.76 | 0.34 |
| P&L t-stat, gross, unsmoothed | 3.14 | 3.08 |
| Sharpe, gross, best-net half-life | 0.48 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.06 |
| best-net half-life | 20 | 10 |
| style R² | 0.55 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.33 | **1.30** | -0.12 | 0.29 | 0.41 |
| unsmoothed (h0) | 1.33 | 1.30 | -0.12 | 0.29 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.21 | -0.07 | -0.05 | 0.05 | 0.13 | -0.65 | -0.09 | -0.19 | -0.34 | 0.25 | 0.26 | 0.19 | 0.19 | -0.15 | 0.55 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | 1.33 | -1.70% | 3.94% | 31.3% |
| 2 | -0.28 | 0.95 | -0.51% | 1.99% | 15.8% |
| 5 | -0.07 | 0.85 | -0.13% | 1.40% | 11.1% |
| 10 | -0.04 | 0.66 | -0.07% | 1.01% | 8.0% |
| 20 | -0.03 | 0.48 | -0.06% | 0.73% | 5.8% |
| 40 | -0.18 | 0.20 | -0.38% | 0.56% | 4.4% |
| 60 | -0.20 | 0.13 | -0.45% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.08 | -0.09 | -0.10 | -0.18 | -0.14 | -0.11 | -0.09 | -0.15 | -0.16 | -0.15 | -0.12 | -0.16 | -0.15 | -0.17 | -0.16 | -0.16 | -0.18 | -0.21 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 2.69 | -0.05 | 2.69 | -0.05 | 2.19 | 1.66 |
| 2013 | 0.10 | 1.31 | -2.72 | 1.31 | -2.72 | 0.61 | -0.15 |
| 2014 | 0.17 | 0.85 | -2.39 | 0.85 | -2.39 | 0.63 | -0.04 |
| 2015 | -0.37 | -0.73 | -4.04 | -0.73 | -4.04 | -0.84 | -1.47 |
| 2016 | 0.51 | 3.00 | 0.20 | 3.00 | 0.20 | 1.66 | 1.05 |
| 2017 | 0.20 | 1.53 | -2.19 | 1.53 | -2.19 | -0.24 | -0.97 |
| 2018 | -0.19 | 0.14 | -3.31 | 0.14 | -3.31 | -1.32 | -1.93 |
| 2019 | -0.08 | -0.67 | -3.33 | -0.67 | -3.33 | -0.04 | -0.59 |
| 2020 | 0.29 | 2.63 | 1.47 | 2.63 | 1.47 | 1.06 | 0.75 |
| 2021 | -0.16 | 1.67 | -0.16 | 1.67 | -0.16 | 0.48 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.33

- Top 1% of name-days: 78% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.41 (return a year 2.58% against 2.49%).
- Against the market: long side 1.53% a year (Sharpe 1.38), short side 0.96% (Sharpe 0.76; positive = its names lagged the market); long share 62%. Raw: long 9.42%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.98% | 0.93 | 0.30 |
| mid | 34% | 0.85% | 0.88 | 0.34 |
| high | 26% | 0.66% | 0.75 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCMP@2004-01-02 | CCMP | 0.046% | 1.9% | 2084 |
| PETQ@2017-07-21 | PETQ | 0.045% | 1.8% | 651 |
| AEIS@2004-01-02 | AEIS | 0.045% | 1.8% | 2032 |
| VCYT@2013-10-30 | VCYT | 0.045% | 1.8% | 616 |
| ATNX@2017-06-14 | ATNX | 0.044% | 1.8% | 319 |
| TWLO@2016-06-23 | TWLO | -0.040% | -1.6% | 949 |
| CUB@2004-01-02 | CUB | 0.039% | 1.6% | 1581 |
| BMI@2004-01-02 | BMI | 0.038% | 1.5% | 1839 |
| LFUS@2004-01-02 | LFUS | 0.036% | 1.4% | 2015 |
| AXNX@2018-10-31 | AXNX | 0.035% | 1.4% | 412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00126 | 281.1% | -0.3555% | -1.4% |  |
| 2020-04-06 | MYGN@2004-01-02 | MYGN | -0.01218 | 25.2% | -0.3066% | -1.2% |  |
| 2020-04-06 | CUB@2004-01-02 | CUB | 0.01674 | 16.7% | 0.2803% | 1.1% |  |
| 2020-03-19 | WHD@2018-02-08 | WHD | 0.00681 | 39.6% | 0.2695% | 1.1% |  |
| 2020-04-06 | ELF@2016-09-22 | ELF | 0.01639 | 15.5% | 0.2537% | 1.0% |  |
| 2020-03-24 | VNE@2018-07-02 | VNE | 0.00768 | 31.3% | 0.2408% | 1.0% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00395 | 57.4% | 0.2268% | 0.9% |  |
| 2020-03-24 | RNT@2004-01-02 | AAN | 0.00695 | 32.4% | 0.2249% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00116 | 193.5% | -0.2243% | -0.9% |  |
| 2020-03-24 | HIBB@2004-01-02 | HIBB | 0.00715 | 31.2% | 0.2232% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.03 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **60,286**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
