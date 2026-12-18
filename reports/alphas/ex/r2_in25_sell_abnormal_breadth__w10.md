# r2_in25_sell_abnormal_breadth__w10

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); score -(NS - b) / sqrt(b + 1), carried; W = 10 sessions (window plateau).

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.55 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 340% / 17% / -2% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.67 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 74% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.23 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.55 |
| residual Sharpe after momentum and reversal | 0.67 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.57 |
| rank IC x 100 | -0.15 | -0.04 |
| IC t-stat | -1.67 | -0.51 |
| P&L t-stat, gross, unsmoothed | 1.65 | 1.71 |
| Sharpe, gross, best-net half-life | 0.29 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.67** | -0.10 | 0.01 | 0.13 |
| unsmoothed (h0) | 0.52 | 0.67 | -0.10 | 0.01 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.05 | -0.25 | 0.06 | 0.02 | -0.06 | -0.65 | 0.04 | -0.30 | -0.09 | 0.27 | 0.25 | 0.28 | 0.20 | -0.28 | 0.48 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.23 | 0.52 | -2.86% | 3.28% | 26.1% |
| 2 | -1.62 | 0.33 | -2.06% | 2.23% | 17.7% |
| 5 | -1.10 | 0.42 | -1.37% | 1.65% | 13.1% |
| 10 | -0.67 | 0.46 | -0.86% | 1.19% | 9.5% |
| 20 | -0.38 | 0.41 | -0.52% | 0.85% | 6.7% |
| 40 | -0.25 | 0.32 | -0.38% | 0.62% | 4.9% |
| 60 | -0.20 | 0.29 | -0.31% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.21 | -0.19 | -0.16 | -0.12 | -0.11 | -0.07 | -0.04 | -0.04 | -0.10 | -0.03 | -0.00 | -0.06 | -0.09 | -0.08 | -0.11 | -0.16 | -0.18 | -0.07 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.50 | -2.73 | 0.50 | -2.73 | -0.76 | -1.38 |
| 2013 | -0.39 | -1.61 | -5.37 | -1.61 | -5.37 | 0.27 | -0.43 |
| 2014 | -0.27 | 0.35 | -3.31 | 0.35 | -3.31 | 0.06 | -0.64 |
| 2015 | 0.11 | 0.31 | -3.02 | 0.31 | -3.02 | -1.17 | -1.65 |
| 2016 | -0.10 | 0.78 | -2.13 | 0.78 | -2.13 | 1.57 | 1.07 |
| 2017 | -0.46 | -0.06 | -3.26 | -0.06 | -3.26 | 0.10 | -0.45 |
| 2018 | -0.54 | -0.69 | -3.95 | -0.69 | -3.95 | 0.65 | 0.05 |
| 2019 | -0.04 | 1.98 | -1.14 | 1.98 | -1.14 | 1.58 | 1.03 |
| 2020 | 0.38 | 0.49 | -1.16 | 0.49 | -1.16 | -0.32 | -0.62 |
| 2021 | -0.38 | 2.17 | -0.07 | 2.17 | -0.07 | 1.45 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: 340% of the gross P&L (17% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.68% against 0.67%).
- Against the market: long side 0.44% a year (Sharpe 0.32), short side 0.24% (Sharpe 0.22; positive = its names lagged the market); long share 65%. Raw: long 8.30%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 0.64% | 0.81 | 0.31 |
| mid | 23% | 0.15% | 0.18 | 0.32 |
| high | -18% | -0.12% | -0.15 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.123% | -18.3% | 2285 |
| RRC@2004-01-02 | RRC | -0.070% | -10.5% | 2330 |
| STRP@2013-08-01 |  | 0.060% | 8.9% | 565 |
| KERX@2004-01-02 | KERX | -0.059% | -8.7% | 991 |
| PANW@2012-07-20 | PANW | 0.046% | 6.9% | 1865 |
| PETD@2004-01-02 | PDCE | 0.045% | 6.7% | 2517 |
| AMBA@2012-10-10 | AMBA | 0.044% | 6.6% | 1808 |
| GBX@2004-01-02 | GBX | 0.044% | 6.5% | 2517 |
| NFX@2004-01-02 |  | 0.040% | 5.9% | 1801 |
| CCL@2004-01-02 | CCL | -0.038% | -5.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00500 | 134.8% | -0.6739% | -10.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00530 | 92.7% | -0.4918% | -7.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00276 | 151.2% | 0.4177% | 6.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00500 | 72.5% | 0.3626% | 5.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00452 | 67.9% | -0.3070% | -4.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00494 | -60.0% | 0.2965% | 4.4% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00352 | 69.6% | 0.2450% | 3.6% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00469 | 51.1% | -0.2398% | -3.6% |  |
| 2021-10-25 | BE@2018-07-25 | BE | 0.00612 | 37.1% | 0.2273% | 3.4% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.00507 | 43.4% | 0.2202% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.16 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **53,678**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
