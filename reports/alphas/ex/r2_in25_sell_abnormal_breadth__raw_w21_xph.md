# r2_in25_sell_abnormal_breadth__raw_w21_xph

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); the raw count -NS on the names with a baseline, demeaned each session among names at the same distance from their last SEC release (10-session buckets); W = 21 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.21 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 218% / 12% / -64% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -1.17 |
| IC t-stat (Newey-West, 10 lags) | -3.12 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0021 / -3.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.33 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.36 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.30 | 0.35 |
| residual Sharpe after momentum and reversal | 0.50 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.27 |
| rank IC x 100 | -0.21 | -0.26 |
| IC t-stat | -3.12 | -3.32 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.97 |
| Sharpe, gross, best-net half-life | 0.08 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.16 |
| best-net half-life | 60 | 40 |
| style R² | 0.50 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.50** | -0.11 | 0.00 | 0.18 |
| unsmoothed (h0) | 0.30 | 0.50 | -0.11 | 0.00 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.07 | -0.18 | -0.01 | 0.03 | 0.03 | -0.63 | 0.03 | -0.41 | -0.09 | 0.34 | 0.33 | 0.24 | 0.30 | -0.29 | 0.50 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.33 | 0.30 | -4.07% | 4.18% | 33.2% |
| 2 | -1.72 | 0.21 | -2.17% | 2.18% | 17.3% |
| 5 | -1.10 | 0.24 | -1.41% | 1.46% | 11.6% |
| 10 | -0.74 | 0.28 | -0.97% | 1.09% | 8.6% |
| 20 | -0.49 | 0.25 | -0.69% | 0.79% | 6.3% |
| 40 | -0.40 | 0.14 | -0.61% | 0.57% | 4.5% |
| 60 | -0.38 | 0.08 | -0.60% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.22 | -0.19 | -0.19 | -0.17 | -0.20 | -0.17 | -0.17 | -0.12 | -0.10 | -0.10 | -0.05 | -0.08 | -0.08 | -0.08 | -0.09 | -0.10 | -0.07 | -0.07 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 1.25 | -3.34 | 1.25 | -3.34 | 0.82 | 0.26 |
| 2013 | -0.11 | 0.03 | -5.13 | 0.03 | -5.13 | 0.73 | -0.00 |
| 2014 | -0.30 | 0.40 | -4.19 | 0.40 | -4.19 | -0.18 | -0.86 |
| 2015 | -0.04 | 0.53 | -3.69 | 0.53 | -3.69 | -1.08 | -1.58 |
| 2016 | -0.25 | 0.38 | -3.53 | 0.38 | -3.53 | 1.73 | 1.21 |
| 2017 | -0.36 | 0.36 | -3.89 | 0.36 | -3.89 | -0.65 | -1.18 |
| 2018 | -0.02 | 0.76 | -3.34 | 0.76 | -3.34 | 0.32 | -0.21 |
| 2019 | -0.07 | 1.69 | -2.46 | 1.69 | -2.46 | 1.22 | 0.72 |
| 2020 | -0.92 | -2.38 | -4.55 | -2.38 | -4.55 | -0.68 | -0.98 |
| 2021 | -0.00 | 2.28 | -0.85 | 2.28 | -0.85 | -0.34 | -0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: 218% of the gross P&L (12% of the absolute contributions); top 10 names: -64%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.24% against 0.36%).
- Against the market: long side 0.58% a year (Sharpe 0.65), short side -0.23% (Sharpe -0.24; positive = its names lagged the market); long share 165%. Raw: long 8.45%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.17% | 0.25 | 0.32 |
| mid | 42% | 0.15% | 0.21 | 0.32 |
| high | 12% | 0.04% | 0.07 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.067% | -18.7% | 2285 |
| TGI@2004-01-02 | TGI | -0.037% | -10.3% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.034% | -9.4% | 1281 |
| MPWR@2004-11-19 | MPWR | -0.032% | -8.8% | 2517 |
| ARWR@2004-09-03 | ARWR | -0.031% | -8.6% | 1429 |
| NVDA@2004-01-02 | NVDA | -0.029% | -7.9% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.028% | 7.7% | 2223 |
| LGIH@2013-11-07 | LGIH | -0.028% | -7.7% | 1528 |
| EXAS@2004-01-02 | EXAS | 0.027% | 7.4% | 2517 |
| SNAP@2017-03-02 | SNAP | -0.026% | -7.4% | 694 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00223 | 134.8% | -0.3008% | -8.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00102 | 295.4% | 0.3003% | 8.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00125 | 199.7% | -0.2490% | -6.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00249 | 92.7% | -0.2308% | -6.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00126 | 170.8% | 0.2157% | 6.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00217 | 67.9% | -0.1471% | -4.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00082 | 171.6% | 0.1401% | 3.9% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00265 | 51.1% | -0.1354% | -3.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00195 | -60.0% | 0.1168% | 3.3% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00138 | 72.5% | 0.1004% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.19 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **55,442**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
