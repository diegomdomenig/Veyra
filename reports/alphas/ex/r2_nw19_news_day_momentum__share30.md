# r2_nw19_news_day_momentum__share30

Main among names with 30% or more news days, gated.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.40 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.40 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 25% / 96% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 2.60% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.80% / 1.70% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.33 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.44 | 0.31 |
| residual Sharpe after momentum and reversal | 0.40 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.24 |
| rank IC x 100 | 0.00 | -0.00 |
| IC t-stat | 0.02 | -0.07 |
| P&L t-stat, gross, unsmoothed | 1.29 | 0.92 |
| Sharpe, gross, best-net half-life | 0.46 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.26 |
| best-net half-life | 10 | 10 |
| style R² | 0.08 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.47 | **0.40** | 0.37 | -0.03 | 0.05 |
| unsmoothed (h0) | 0.44 | 0.38 | 0.36 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | 0.15 | 0.02 | -0.01 | 0.05 | 0.21 | -0.02 | 0.07 | 0.02 | -0.11 | -0.09 | -0.16 | -0.11 | 0.08 | 0.08 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.44 | 1.53% | 1.72% | 13.6% |
| 2 | 0.32 | 0.47 | 2.49% | 0.88% | 7.0% |
| 5 | 0.34 | 0.47 | 2.63% | 0.67% | 5.3% |
| 10 | 0.35 | 0.46 | 2.60% | 0.57% | 4.5% |
| 20 | 0.32 | 0.42 | 2.28% | 0.50% | 3.9% |
| 40 | 0.28 | 0.38 | 1.88% | 0.45% | 3.6% |
| 60 | 0.25 | 0.35 | 1.61% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.01 | -0.00 | 0.02 | 0.03 | 0.05 | 0.04 | 0.03 | 0.02 | 0.03 | 0.00 | 0.02 | 0.01 | 0.01 | 0.03 | 0.01 | 0.00 | -0.02 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.08 | -0.11 | -0.06 | -0.49 | -0.06 | -0.22 |
| 2013 | -0.18 | -1.72 | -1.84 | -1.57 | -1.84 | -1.61 | -1.71 |
| 2014 | 0.07 | 1.67 | 1.50 | 1.34 | 0.99 | 1.82 | 1.68 |
| 2015 | -0.08 | -2.19 | -2.35 | -2.42 | -2.74 | -2.22 | -2.35 |
| 2016 | -0.17 | 0.63 | 0.53 | 0.69 | 0.47 | 0.62 | 0.52 |
| 2017 | -0.04 | -0.86 | -1.02 | -0.76 | -1.11 | -0.83 | -0.98 |
| 2018 | 0.24 | 1.86 | 1.74 | 2.17 | 1.94 | 1.78 | 1.67 |
| 2019 | -0.14 | -0.44 | -0.57 | -0.75 | -1.00 | -0.40 | -0.52 |
| 2020 | 0.25 | 2.68 | 2.59 | 2.71 | 2.57 | 2.64 | 2.55 |
| 2021 | 0.05 | 1.26 | 1.15 | 1.16 | 0.94 | 1.32 | 1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.47

- Top 1% of name-days: 102% of the gross P&L (25% of the absolute contributions); top 10 names: 96%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 2.95% against 3.55%).
- Against the market: long side 2.17% a year (Sharpe 0.30), short side 1.45% (Sharpe 0.23; positive = its names lagged the market); long share 60%. Raw: long 9.99%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.80% | -0.72 | 0.01 |
| mid | -8% | -0.27% | -0.19 | 0.02 |
| high | 130% | 4.62% | 0.62 | 0.98 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 1.651% | 46.4% | 2120 |
| AMD@2004-01-02 | AMD | 1.502% | 42.2% | 1256 |
| VRX@2004-01-02 | BHC | 0.834% | 23.5% | 1657 |
| SNAP@2017-03-02 | SNAP | 0.831% | 23.4% | 967 |
| RIMM@2004-01-02 | BB | -0.804% | -22.6% | 1856 |
| FSLR@2006-11-17 | FSLR | 0.763% | 21.5% | 1099 |
| INTC@2004-01-02 | INTC | -0.669% | -18.8% | 2517 |
| FON@2004-01-02 |  | -0.625% | -17.6% | 772 |
| TKMR@2010-11-15 | ABUS | -0.587% | -16.5% | 262 |
| MRNA@2018-12-07 | MRNA | 0.529% | 14.9% | 353 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-04-09 | FSLR@2006-11-17 | FSLR | 0.09881 | 45.5% | 4.4983% | 12.7% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.08084 | -51.5% | 4.1605% | 11.7% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.07150 | 40.8% | -2.9162% | -8.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.02859 | 95.2% | 2.7223% | 7.7% |  |
| 2013-06-28 | RIMM@2004-01-02 | BBRY | 0.09242 | -27.8% | -2.5659% | -7.2% |  |
| 2018-07-27 | TWTR@2013-11-07 | TWTR | 0.11392 | -20.5% | -2.3400% | -6.6% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.08719 | 25.4% | -2.2176% | -6.2% |  |
| 2016-11-01 | VRX@2004-01-02 | VRX | -0.06357 | 33.7% | -2.1450% | -6.0% |  |
| 2020-11-09 | ZM@2019-04-18 | ZM | -0.12248 | -17.4% | 2.1275% | 6.0% |  |
| 2019-08-08 | AMD@2004-01-02 | AMD | 0.12144 | 16.2% | 1.9678% | 5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 119% of the gross P&L (16% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 2.88% against 3.49%).
- Against the market: long side 2.27% a year (Sharpe 0.31), short side 1.25% (Sharpe 0.19; positive = its names lagged the market); long share 64%. Raw: long 10.13%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.81% | -0.70 | 0.01 |
| mid | -4% | -0.13% | -0.09 | 0.02 |
| high | 127% | 4.44% | 0.57 | 0.98 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 1.842% | 52.7% | 2120 |
| AMD@2004-01-02 | AMD | 1.460% | 41.8% | 1118 |
| RIMM@2004-01-02 | BB | -0.964% | -27.6% | 1112 |
| VRX@2004-01-02 | VRX | 0.831% | 23.8% | 908 |
| SNAP@2017-03-02 | SNAP | 0.784% | 22.4% | 648 |
| INTC@2004-01-02 | INTC | -0.760% | -21.7% | 2517 |
| FON@2004-01-02 |  | -0.721% | -20.6% | 772 |
| FSLR@2006-11-17 | FSLR | 0.576% | 16.5% | 327 |
| QCOM@2004-01-02 | QCOM | -0.555% | -15.9% | 1551 |
| TKMR@2010-11-15 | ABUS | -0.549% | -15.7% | 262 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-04-09 | FSLR@2006-11-17 | FSLR | 0.10152 | 45.5% | 4.6219% | 13.2% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.07855 | -51.5% | 4.0426% | 11.6% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.08663 | 40.8% | -3.5332% | -10.1% |  |
| 2013-06-28 | RIMM@2004-01-02 | BBRY | 0.08596 | -27.8% | -2.3864% | -6.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.02505 | 95.2% | 2.3858% | 6.8% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.08913 | 25.4% | -2.2669% | -6.5% |  |
| 2020-11-09 | ZM@2019-04-18 | ZM | -0.12087 | -17.4% | 2.0995% | 6.0% |  |
| 2018-07-27 | TWTR@2013-11-07 | TWTR | 0.10209 | -20.5% | -2.0969% | -6.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.03228 | 64.9% | 2.0942% | 6.0% |  |
| 2019-01-30 | AMD@2004-01-02 | AMD | 0.10017 | 19.9% | 1.9981% | 5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.26 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **71,073**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
