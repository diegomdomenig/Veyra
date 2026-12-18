# r2_in25_sell_abnormal_breadth__past_w21_xph

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending every 21 from 21 to 756 sessions before that the issuer's Form 4 history covers (at least two) (the firm's norm over every past window, at least two years of them); score -(NS - b) / sqrt(b + 1); W = 21 sessions; demeaned each session among names at the same distance from their last SEC release (10-session buckets).

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 11% / 22% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 2.12 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.27 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / -0.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.83 |
| residual Sharpe after momentum and reversal | 1.06 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.91 |
| rank IC x 100 | 0.11 | 0.18 |
| IC t-stat | 2.12 | 3.06 |
| P&L t-stat, gross, unsmoothed | 2.83 | 2.71 |
| Sharpe, gross, best-net half-life | 0.23 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **1.06** | -0.08 | 0.00 | 0.12 |
| unsmoothed (h0) | 0.86 | 1.06 | -0.08 | 0.00 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.24 | 0.12 | -0.02 | -0.06 | -0.43 | 0.04 | -0.06 | -0.04 | 0.11 | 0.11 | 0.25 | 0.12 | -0.13 | 0.25 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | 0.86 | -1.32% | 1.96% | 15.6% |
| 2 | -0.72 | 0.60 | -0.77% | 1.15% | 9.1% |
| 5 | -0.60 | 0.48 | -0.65% | 0.92% | 7.3% |
| 10 | -0.49 | 0.40 | -0.56% | 0.76% | 6.1% |
| 20 | -0.35 | 0.34 | -0.43% | 0.58% | 4.6% |
| 40 | -0.28 | 0.26 | -0.35% | 0.43% | 3.4% |
| 60 | -0.25 | 0.23 | -0.32% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.06 | 0.04 | 0.03 | 0.04 | 0.05 | 0.04 | 0.04 | 0.05 | 0.05 | 0.04 | 0.04 | 0.03 | 0.02 | 0.04 | 0.04 | 0.03 | 0.04 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.06 | -2.09 | 0.06 | -2.09 | -1.15 | -1.63 |
| 2013 | -0.03 | -1.30 | -4.37 | -1.30 | -4.37 | -0.95 | -1.58 |
| 2014 | 0.08 | 0.32 | -2.20 | 0.32 | -2.20 | 0.66 | 0.10 |
| 2015 | 0.10 | 0.97 | -1.22 | 0.97 | -1.22 | -0.36 | -0.81 |
| 2016 | 0.22 | 1.79 | -0.43 | 1.79 | -0.43 | 2.30 | 1.83 |
| 2017 | 0.13 | 1.26 | -1.17 | 1.26 | -1.17 | -0.46 | -1.04 |
| 2018 | 0.02 | 1.02 | -1.27 | 1.02 | -1.27 | 1.03 | 0.50 |
| 2019 | 0.28 | 1.80 | -0.50 | 1.80 | -0.50 | 0.86 | 0.33 |
| 2020 | 0.03 | 0.62 | -0.78 | 0.62 | -0.78 | -0.30 | -0.67 |
| 2021 | 0.34 | 1.76 | -0.26 | 1.76 | -0.26 | 0.66 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 57% of the gross P&L (11% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 0.95% against 0.89%).
- Against the market: long side 0.67% a year (Sharpe 0.85), short side 0.22% (Sharpe 0.29; positive = its names lagged the market); long share 75%. Raw: long 8.54%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.33% | 0.52 | 0.32 |
| mid | 55% | 0.49% | 0.79 | 0.32 |
| high | 9% | 0.08% | 0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.047% | -5.2% | 2285 |
| BRKS@2004-01-02 | AZTA | 0.046% | 5.1% | 2517 |
| MOH@2004-01-02 | MOH | 0.038% | 4.2% | 2517 |
| GIII@2004-01-02 | GIII | 0.037% | 4.1% | 2517 |
| CD@2004-01-02 | CAR | 0.035% | 3.9% | 2517 |
| AMBA@2012-10-10 | AMBA | 0.032% | 3.6% | 1797 |
| CACC@2004-01-02 | CACC | 0.030% | 3.3% | 2142 |
| NFLX@2004-01-02 | NFLX | -0.029% | -3.2% | 2517 |
| LL@2007-11-09 | LL | 0.027% | 3.0% | 2075 |
| SEDG@2015-03-26 | SEDG | 0.026% | 2.9% | 1181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00161 | 134.8% | -0.2172% | -2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00103 | 199.7% | -0.2051% | -2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00106 | 170.8% | 0.1816% | 2.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00164 | 92.7% | -0.1522% | -1.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00166 | 67.9% | -0.1130% | -1.3% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00149 | 72.5% | 0.1080% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00046 | 230.9% | -0.1052% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00089 | 114.4% | 0.1012% | 1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00106 | 95.2% | -0.1005% | -1.1% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00159 | -60.0% | 0.0957% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.10 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **55,372**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
