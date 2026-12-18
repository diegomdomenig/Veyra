# r2_fc10_cash_vs_accrual_growth

SUR(y), y = (2 x cfo_q - net_income_q) / assets[1] (cash earnings minus accruals): the seasonal change standardised by its previous 8 values; held 60 sessions from the 10-Q (FC10 a).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -17% / 12% / -8% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 2.06 |
| IC t-stat (Newey-West, 10 lags) | 6.31 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 6.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.62 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.71 |
| residual Sharpe after momentum and reversal | 0.76 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.83 |
| rank IC x 100 | 0.39 | 0.38 |
| IC t-stat | 6.31 | 5.93 |
| P&L t-stat, gross, unsmoothed | 2.62 | 2.32 |
| Sharpe, gross, best-net half-life | 0.57 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | -0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.09 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.76** | 0.06 | 0.00 | 0.05 |
| unsmoothed (h0) | 0.82 | 0.76 | 0.06 | 0.00 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | -0.01 | -0.02 | -0.00 | -0.13 | 0.24 | -0.02 | 0.03 | 0.04 | -0.03 | -0.05 | -0.02 | -0.05 | 0.12 | 0.09 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.82 | -0.30% | 1.02% | 8.1% |
| 2 | -0.33 | 0.54 | -0.38% | 0.76% | 6.0% |
| 5 | -0.24 | 0.52 | -0.28% | 0.64% | 5.1% |
| 10 | -0.20 | 0.42 | -0.23% | 0.48% | 3.8% |
| 20 | -0.05 | 0.52 | -0.06% | 0.43% | 3.4% |
| 40 | 0.05 | 0.57 | 0.06% | 0.39% | 3.1% |
| 60 | 0.03 | 0.52 | 0.04% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.28 | 0.24 | 0.22 | 0.22 | 0.22 | 0.21 | 0.21 | 0.23 | 0.23 | 0.23 | 0.21 | 0.23 | 0.23 | 0.22 | 0.24 | 0.23 | 0.21 | 0.21 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.49 | 0.58 | 1.49 | 0.58 | 2.51 | 1.98 |
| 2013 | 0.23 | 0.44 | -0.99 | 0.44 | -0.99 | 0.78 | 0.10 |
| 2014 | 0.40 | 1.23 | -0.02 | 1.23 | -0.02 | 0.02 | -0.61 |
| 2015 | 0.44 | 1.49 | 0.16 | 1.49 | 0.16 | 0.63 | -0.01 |
| 2016 | 0.63 | 1.98 | 0.80 | 1.98 | 0.80 | 0.95 | 0.34 |
| 2017 | 0.46 | 1.03 | -0.20 | 1.03 | -0.20 | 1.15 | 0.65 |
| 2018 | 0.58 | 2.36 | 1.13 | 2.36 | 1.13 | 2.00 | 1.42 |
| 2019 | 0.09 | 0.33 | -1.01 | 0.33 | -1.01 | -0.23 | -0.81 |
| 2020 | -0.16 | -2.07 | -2.79 | -2.07 | -2.79 | -2.75 | -3.13 |
| 2021 | 0.63 | 2.04 | 1.04 | 2.04 | 1.04 | 2.53 | 2.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: -17% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.08% against 0.98%).
- Against the market: long side 0.71% a year (Sharpe 0.70), short side 0.27% (Sharpe 0.27; positive = its names lagged the market); long share 73%. Raw: long 8.58%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.41% | 0.63 | 0.29 |
| mid | 22% | 0.21% | 0.31 | 0.32 |
| high | 36% | 0.36% | 0.47 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.062% | -6.3% | 2087 |
| NVAX@2004-01-02 | NVAX | 0.055% | 5.6% | 878 |
| EBAY@2004-01-02 | EBAY | -0.037% | -3.7% | 2344 |
| FLGT@2016-09-29 | FLGT | -0.035% | -3.6% | 403 |
| TSRO@2012-06-28 |  | -0.034% | -3.5% | 1026 |
| CD@2004-01-02 | CAR | -0.032% | -3.3% | 2172 |
| CONN@2004-01-02 | CONN | 0.031% | 3.2% | 1466 |
| ANR@2005-02-15 | ANR | 0.031% | 3.2% | 503 |
| SCHL@2004-01-02 | SCHL | 0.029% | 3.0% | 2216 |
| PRTA@2012-12-21 | PRTA | -0.029% | -2.9% | 1519 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-08 | CSC@2004-01-02 | CSC | 0.01446 | 18.5% | 0.2681% | 2.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00256 | 103.9% | -0.2664% | -2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1889% | -1.9% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00361 | -49.1% | -0.1773% | -1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00104 | 151.2% | 0.1569% | 1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00116 | 134.8% | -0.1559% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00086 | 171.6% | -0.1471% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00084 | 168.1% | 0.1412% | 1.4% |  |
| 2012-02-14 | BKS@2004-01-02 | BKS | 0.01420 | 9.3% | 0.1317% | 1.3% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00304 | -42.8% | 0.1304% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.39 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **47,294**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
