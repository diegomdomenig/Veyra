# r2_in25_sell_abnormal_breadth__past_w10

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending every 10 from 10 to 750 sessions before that the issuer's Form 4 history covers (at least two) (the firm's norm over every past window, at least two years of them); score -(NS - b) / sqrt(b + 1); W = 10 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.92 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.12 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.85 |
| IC t-stat (Newey-West, 10 lags) | 5.87 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0021 / 3.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 0.65 |
| residual Sharpe after momentum and reversal | 0.92 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.83 |
| rank IC x 100 | 0.32 | 0.42 |
| IC t-stat | 5.87 | 6.18 |
| P&L t-stat, gross, unsmoothed | 2.95 | 1.98 |
| Sharpe, gross, best-net half-life | 0.30 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **0.92** | -0.02 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.95 | 0.92 | -0.02 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.05 | -0.20 | 0.13 | -0.02 | -0.12 | -0.12 | 0.02 | 0.15 | 0.01 | -0.05 | -0.03 | 0.18 | -0.01 | -0.01 | 0.15 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.95 | -0.40% | 1.20% | 9.5% |
| 2 | -0.35 | 0.68 | -0.39% | 0.90% | 7.1% |
| 5 | -0.31 | 0.54 | -0.36% | 0.73% | 5.8% |
| 10 | -0.27 | 0.42 | -0.31% | 0.57% | 4.5% |
| 20 | -0.20 | 0.35 | -0.24% | 0.42% | 3.3% |
| 40 | -0.16 | 0.31 | -0.19% | 0.32% | 2.5% |
| 60 | -0.15 | 0.30 | -0.17% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.26 | 0.24 | 0.24 | 0.24 | 0.23 | 0.22 | 0.22 | 0.23 | 0.23 | 0.23 | 0.22 | 0.23 | 0.23 | 0.22 | 0.22 | 0.20 | 0.20 | 0.19 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -0.53 | -1.92 | -0.53 | -1.92 | -1.56 | -2.02 |
| 2013 | 0.02 | -1.76 | -3.79 | -1.76 | -3.79 | -1.41 | -1.99 |
| 2014 | 0.36 | 0.67 | -0.96 | 0.67 | -0.96 | 0.81 | 0.32 |
| 2015 | 0.30 | 0.94 | -0.48 | 0.94 | -0.48 | 0.45 | -0.01 |
| 2016 | 0.51 | 3.05 | 1.65 | 3.05 | 1.65 | 2.11 | 1.65 |
| 2017 | 0.50 | 2.04 | 0.41 | 2.04 | 0.41 | 0.33 | -0.21 |
| 2018 | 0.16 | 0.57 | -0.74 | 0.57 | -0.74 | 0.82 | 0.37 |
| 2019 | 0.34 | 0.88 | -0.53 | 0.88 | -0.53 | 0.11 | -0.36 |
| 2020 | 0.45 | 2.27 | 1.36 | 2.27 | 1.36 | 0.26 | -0.14 |
| 2021 | 0.48 | 0.52 | -0.47 | 0.52 | -0.47 | 0.61 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: 30% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 1.19% against 1.04%).
- Against the market: long side 0.66% a year (Sharpe 0.84), short side 0.37% (Sharpe 0.55; positive = its names lagged the market); long share 64%. Raw: long 8.53%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.23% | 0.34 | 0.32 |
| mid | 62% | 0.65% | 0.99 | 0.32 |
| high | 16% | 0.16% | 0.27 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.038% | -3.6% | 2517 |
| MUR@2004-01-02 | MUR | 0.037% | 3.6% | 2517 |
| BRKS@2004-01-02 | AZTA | 0.037% | 3.5% | 2517 |
| AMBA@2012-10-10 | AMBA | 0.036% | 3.4% | 1812 |
| AMZN@2004-01-02 | AMZN | -0.034% | -3.2% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.033% | 3.2% | 1196 |
| CACC@2004-01-02 | CACC | 0.032% | 3.1% | 2142 |
| GIII@2004-01-02 | GIII | 0.032% | 3.1% | 2517 |
| CD@2004-01-02 | CAR | 0.030% | 2.9% | 2517 |
| RRC@2004-01-02 | RRC | -0.030% | -2.9% | 2330 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00062 | 295.4% | -0.1818% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00097 | 134.8% | -0.1309% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00055 | 230.9% | -0.1267% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00094 | 114.4% | 0.1071% | 1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00051 | 199.7% | -0.1013% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00068 | 140.1% | -0.0958% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00098 | 95.2% | -0.0935% | -0.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00115 | 81.1% | 0.0932% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00096 | 92.7% | -0.0891% | -0.9% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00114 | -73.9% | -0.0845% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.28 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **54,448**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
