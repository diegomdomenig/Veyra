# r2_fc32_cash_confirmation__h5

The main held 5 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 23% / 43% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 2.15 |
| IC t-stat (Newey-West, 10 lags) | 4.15 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0094 / 3.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.88 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.46 |
| residual Sharpe after momentum and reversal | 0.55 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.50 |
| rank IC x 100 | 0.35 | 0.40 |
| IC t-stat | 4.15 | 4.36 |
| P&L t-stat, gross, unsmoothed | 1.50 | 1.36 |
| Sharpe, gross, best-net half-life | 0.08 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.55** | 0.14 | -0.11 | 0.06 |
| unsmoothed (h0) | 0.50 | 0.55 | 0.14 | -0.11 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.19 | -0.02 | 0.04 | -0.02 | -0.04 | 0.56 | -0.02 | 0.23 | 0.18 | -0.22 | -0.26 | 0.04 | -0.14 | 0.33 | 0.46 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | 0.50 | -2.71% | 4.14% | 32.9% |
| 2 | -1.10 | -0.11 | -2.98% | 2.55% | 20.2% |
| 5 | -1.10 | -0.08 | -2.03% | 1.70% | 13.5% |
| 10 | -0.92 | -0.06 | -1.66% | 1.34% | 10.7% |
| 20 | -0.44 | 0.03 | -0.81% | 0.61% | 4.9% |
| 40 | -0.31 | 0.05 | -0.59% | 0.42% | 3.4% |
| 60 | -0.25 | 0.08 | -0.48% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.31 | 0.31 | 0.24 | 0.26 | 0.24 | 0.23 | 0.20 | 0.21 | 0.20 | 0.16 | 0.12 | 0.26 | 0.15 | 0.13 | 0.14 | 0.10 | -0.00 | 0.03 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | -0.01 | -1.70 | -0.01 | -1.70 | 0.29 | -0.12 |
| 2013 | 0.40 | 0.40 | -1.97 | 0.40 | -1.97 | -0.01 | -0.53 |
| 2014 | 0.14 | -1.00 | -3.35 | -1.00 | -3.35 | 0.73 | 0.17 |
| 2015 | 0.73 | 2.20 | 0.32 | 2.20 | 0.32 | 1.51 | 1.18 |
| 2016 | 0.43 | -0.07 | -1.77 | -0.07 | -1.77 | -1.50 | -1.82 |
| 2017 | 0.93 | 2.89 | 0.81 | 2.89 | 0.81 | 0.92 | 0.57 |
| 2018 | 0.20 | 0.20 | -1.76 | 0.20 | -1.76 | 0.52 | 0.14 |
| 2019 | 0.06 | -0.71 | -2.14 | -0.71 | -2.14 | -1.80 | -2.19 |
| 2020 | 0.26 | 1.16 | 0.48 | 1.16 | 0.48 | -0.87 | -1.09 |
| 2021 | 0.05 | -0.23 | -1.63 | -0.23 | -1.63 | 1.72 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 28% of the gross P&L (23% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.40% against 1.54%).
- Against the market: long side 1.70% a year (Sharpe 0.71), short side -0.16% (Sharpe -0.06; positive = its names lagged the market); long share 110%. Raw: long 1.92%, short -0.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 1.22% | 0.67 | 0.12 |
| mid | 34% | 0.52% | 0.27 | 0.13 |
| high | -13% | -0.20% | -0.12 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | 0.391% | 25.4% | 6 |
| CHUY@2012-07-24 | CHUY | 0.226% | 14.7% | 127 |
| AVM@2004-01-02 |  | 0.171% | 11.1% | 105 |
| CMTL@2004-01-02 | CMTL | 0.168% | 10.9% | 105 |
| TGI@2004-01-02 | TGI | 0.164% | 10.6% | 158 |
| LTD@2004-01-02 | LB | -0.160% | -10.4% | 104 |
| COHU@2004-01-02 | COHU | -0.150% | -9.7% | 49 |
| TDSC@2004-01-02 | DDD | -0.144% | -9.4% | 164 |
| DDS@2004-01-02 | DDS | 0.136% | 8.8% | 106 |
| FLXN@2014-02-12 |  | -0.135% | -8.8% | 98 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.05605 | 46.8% | 2.6250% | 17.0% |  |
| 2020-03-17 | UNFI@2004-01-02 | UNFI | 0.06027 | 35.5% | 2.1366% | 13.9% |  |
| 2020-03-16 | REGI@2012-01-19 | REGI | 0.06811 | -26.6% | -1.8116% | -11.8% |  |
| 2020-03-19 | RDNT@2007-02-14 | RDNT | -0.04620 | 33.4% | -1.5425% | -10.0% |  |
| 2020-03-16 | UNFI@2004-01-02 | UNFI | 0.04931 | 29.2% | 1.4397% | 9.3% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.02208 | 58.4% | -1.2891% | -8.4% |  |
| 2020-03-18 | RDNT@2007-02-14 | RDNT | -0.03792 | -32.8% | 1.2447% | 8.1% |  |
| 2020-03-19 | PETQ@2017-07-21 | PETQ | -0.04061 | 28.0% | -1.1383% | -7.4% |  |
| 2020-03-16 | CHUY@2012-07-24 | CHUY | -0.05410 | -20.7% | 1.1189% | 7.3% |  |
| 2020-06-15 | SPWH@2014-04-17 | SPWH | 0.08782 | 12.5% | 1.1007% | 7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.31 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **77,618**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
