# r2_pa26_sparse_basket_coint__1530

PA26 with the spread taken at 15:30 of t (logp_1530 of the stock and its basket, same frozen coefficients).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.24 / 1.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.38 / 1.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 13% / 14% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.73 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.06 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.95 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.40% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 1.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.29 | 1.19 |
| residual Sharpe after momentum and reversal | 1.24 | 1.14 |
| Sharpe, gross, returns clipped at ±30% | 1.38 | 1.26 |
| rank IC x 100 | 0.08 | 0.03 |
| IC t-stat | 0.73 | 0.29 |
| P&L t-stat, gross, unsmoothed | 3.06 | 2.99 |
| Sharpe, gross, best-net half-life | 0.46 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.02 |
| best-net half-life | 20 | 10 |
| style R² | 0.56 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.29 | **1.24** | -0.12 | 0.29 | 0.41 |
| unsmoothed (h0) | 1.29 | 1.24 | -0.12 | 0.29 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.21 | -0.07 | -0.05 | 0.05 | 0.13 | -0.65 | -0.09 | -0.19 | -0.34 | 0.25 | 0.26 | 0.19 | 0.19 | -0.16 | 0.56 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | 1.29 | -1.77% | 3.93% | 31.2% |
| 2 | -0.30 | 0.92 | -0.56% | 1.99% | 15.8% |
| 5 | -0.10 | 0.83 | -0.17% | 1.40% | 11.1% |
| 10 | -0.07 | 0.63 | -0.12% | 1.01% | 8.0% |
| 20 | -0.05 | 0.46 | -0.10% | 0.73% | 5.8% |
| 40 | -0.23 | 0.14 | -0.50% | 0.56% | 4.4% |
| 60 | -0.24 | 0.09 | -0.55% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.09 | -0.09 | -0.10 | -0.18 | -0.14 | -0.11 | -0.10 | -0.16 | -0.17 | -0.15 | -0.13 | -0.17 | -0.15 | -0.17 | -0.17 | -0.17 | -0.18 | -0.21 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 2.64 | -0.10 | 2.64 | -0.10 | 2.14 | 1.61 |
| 2013 | 0.10 | 1.27 | -2.75 | 1.27 | -2.75 | 0.52 | -0.24 |
| 2014 | 0.19 | 0.87 | -2.36 | 0.87 | -2.36 | 0.62 | -0.05 |
| 2015 | -0.37 | -0.80 | -4.15 | -0.80 | -4.15 | -0.84 | -1.47 |
| 2016 | 0.48 | 2.92 | 0.11 | 2.92 | 0.11 | 1.64 | 1.03 |
| 2017 | 0.19 | 1.38 | -2.33 | 1.38 | -2.33 | -0.32 | -1.04 |
| 2018 | -0.20 | 0.08 | -3.35 | 0.08 | -3.35 | -1.40 | -2.01 |
| 2019 | -0.07 | -0.64 | -3.30 | -0.64 | -3.30 | 0.01 | -0.54 |
| 2020 | 0.28 | 2.54 | 1.38 | 2.54 | 1.38 | 1.05 | 0.75 |
| 2021 | -0.16 | 1.71 | -0.12 | 1.71 | -0.12 | 0.47 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.29

- Top 1% of name-days: 78% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.38 (return a year 2.51% against 2.41%).
- Against the market: long side 1.50% a year (Sharpe 1.35), short side 0.92% (Sharpe 0.74; positive = its names lagged the market); long share 62%. Raw: long 9.38%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.93% | 0.87 | 0.30 |
| mid | 35% | 0.85% | 0.89 | 0.34 |
| high | 26% | 0.64% | 0.73 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCMP@2004-01-02 | CCMP | 0.046% | 1.9% | 2084 |
| AEIS@2004-01-02 | AEIS | 0.046% | 1.9% | 2053 |
| PETQ@2017-07-21 | PETQ | 0.045% | 1.9% | 651 |
| ATNX@2017-06-14 | ATNX | 0.045% | 1.9% | 340 |
| VCYT@2013-10-30 | VCYT | 0.044% | 1.8% | 616 |
| TWLO@2016-06-23 | TWLO | -0.040% | -1.6% | 949 |
| CUB@2004-01-02 | CUB | 0.039% | 1.6% | 1581 |
| BMI@2004-01-02 | BMI | 0.038% | 1.6% | 1839 |
| LFUS@2004-01-02 | LFUS | 0.036% | 1.5% | 2015 |
| AXNX@2018-10-31 | AXNX | 0.035% | 1.4% | 412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00127 | 281.1% | -0.3563% | -1.5% |  |
| 2020-04-06 | MYGN@2004-01-02 | MYGN | -0.01218 | 25.2% | -0.3066% | -1.3% |  |
| 2020-04-06 | CUB@2004-01-02 | CUB | 0.01673 | 16.7% | 0.2800% | 1.2% |  |
| 2020-03-19 | WHD@2018-02-08 | WHD | 0.00674 | 39.6% | 0.2669% | 1.1% |  |
| 2020-04-06 | ELF@2016-09-22 | ELF | 0.01634 | 15.5% | 0.2529% | 1.0% |  |
| 2020-03-24 | VNE@2018-07-02 | VNE | 0.00750 | 31.3% | 0.2349% | 1.0% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00396 | 57.4% | 0.2272% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00116 | 193.5% | -0.2238% | -0.9% |  |
| 2020-03-24 | HIBB@2004-01-02 | HIBB | 0.00714 | 31.2% | 0.2229% | 0.9% |  |
| 2020-03-24 | RNT@2004-01-02 | AAN | 0.00686 | 32.4% | 0.2222% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.02 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **58,718**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
