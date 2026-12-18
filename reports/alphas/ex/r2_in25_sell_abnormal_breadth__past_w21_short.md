# r2_in25_sell_abnormal_breadth__past_w21_short

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending every 21 from 21 to 756 sessions before that the issuer's Form 4 history covers (at least two); the shortfall side only: -min(NS - b, 0) / sqrt(b + 1); W = 21 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 11% / 17% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.27 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 26% |
| event IC (scored names only), mean / t-stat | 0.0026 / 3.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.71 |
| residual Sharpe after momentum and reversal | 0.97 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.87 |
| rank IC x 100 | 0.23 | 0.33 |
| IC t-stat | 4.27 | 5.14 |
| P&L t-stat, gross, unsmoothed | 2.74 | 2.20 |
| Sharpe, gross, best-net half-life | 0.22 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.97** | -0.07 | 0.01 | 0.08 |
| unsmoothed (h0) | 0.86 | 0.97 | -0.07 | 0.01 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.25 | 0.13 | -0.02 | -0.10 | -0.32 | 0.01 | -0.00 | 0.01 | 0.06 | 0.10 | 0.26 | 0.12 | -0.10 | 0.20 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.86 | -0.29% | 0.99% | 7.8% |
| 2 | -0.32 | 0.61 | -0.35% | 0.78% | 6.2% |
| 5 | -0.38 | 0.44 | -0.44% | 0.70% | 5.5% |
| 10 | -0.37 | 0.34 | -0.45% | 0.60% | 4.8% |
| 20 | -0.31 | 0.27 | -0.39% | 0.48% | 3.8% |
| 40 | -0.24 | 0.23 | -0.32% | 0.37% | 2.9% |
| 60 | -0.21 | 0.22 | -0.28% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.18 | 0.16 | 0.13 | 0.14 | 0.12 | 0.12 | 0.11 | 0.10 | 0.09 | 0.08 | 0.07 | 0.06 | 0.05 | 0.06 | 0.05 | 0.04 | 0.04 | 0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -0.19 | -1.39 | -0.19 | -1.39 | -1.22 | -1.67 |
| 2013 | -0.08 | -2.08 | -3.69 | -2.08 | -3.69 | -1.47 | -2.02 |
| 2014 | 0.34 | 0.82 | -0.55 | 0.82 | -0.55 | 0.54 | 0.06 |
| 2015 | 0.26 | 0.99 | -0.18 | 0.99 | -0.18 | -0.17 | -0.58 |
| 2016 | 0.41 | 2.62 | 1.43 | 2.62 | 1.43 | 2.32 | 1.90 |
| 2017 | 0.31 | 1.48 | 0.13 | 1.48 | 0.13 | -0.07 | -0.60 |
| 2018 | 0.08 | 0.78 | -0.40 | 0.78 | -0.40 | 0.76 | 0.29 |
| 2019 | 0.30 | 1.39 | 0.20 | 1.39 | 0.20 | 0.19 | -0.29 |
| 2020 | 0.23 | 1.31 | 0.52 | 1.31 | 0.52 | -0.08 | -0.44 |
| 2021 | 0.39 | 0.90 | -0.03 | 0.90 | -0.03 | 0.86 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 6% of the gross P&L (11% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.07% against 0.94%).
- Against the market: long side 0.65% a year (Sharpe 0.85), short side 0.28% (Sharpe 0.41; positive = its names lagged the market); long share 70%. Raw: long 8.52%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.28% | 0.42 | 0.32 |
| mid | 57% | 0.54% | 0.82 | 0.32 |
| high | 13% | 0.12% | 0.21 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BRKS@2004-01-02 | AZTA | 0.043% | 4.6% | 2517 |
| AMBA@2012-10-10 | AMBA | 0.041% | 4.3% | 1797 |
| GIII@2004-01-02 | GIII | 0.039% | 4.1% | 2517 |
| MOH@2004-01-02 | MOH | 0.037% | 3.9% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.036% | -3.8% | 2517 |
| CD@2004-01-02 | CAR | 0.035% | 3.7% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.033% | -3.5% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.032% | 3.4% | 1181 |
| CACC@2004-01-02 | CACC | 0.029% | 3.1% | 2142 |
| ALNY@2004-05-28 | ALNY | -0.029% | -3.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00066 | 295.4% | -0.1935% | -2.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00076 | 199.7% | -0.1525% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00057 | 230.9% | -0.1326% | -1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00089 | 134.8% | -0.1197% | -1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00082 | 140.1% | -0.1155% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00092 | 114.4% | 0.1056% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00057 | 171.6% | -0.0970% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00098 | 95.2% | -0.0934% | -1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00053 | 172.2% | -0.0921% | -1.0% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00116 | -73.9% | -0.0855% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.18 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **54,756**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
