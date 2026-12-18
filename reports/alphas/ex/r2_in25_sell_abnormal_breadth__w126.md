# r2_in25_sell_abnormal_breadth__w126

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); score -(NS - b) / sqrt(b + 1), carried; W = 126 sessions (variant a).

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 166% / 11% / -11% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.75 |
| IC t-stat (Newey-West, 10 lags) | -2.50 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 18% |
| event IC (scored names only), mean / t-stat | -0.0021 / -2.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.44 |
| residual Sharpe after momentum and reversal | 0.86 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.45 |
| rank IC x 100 | -0.18 | -0.18 |
| IC t-stat | -2.50 | -2.17 |
| P&L t-stat, gross, unsmoothed | 1.00 | 1.52 |
| Sharpe, gross, best-net half-life | 0.20 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.86** | -0.25 | 0.02 | 0.59 |
| unsmoothed (h0) | 0.29 | 0.86 | -0.25 | 0.02 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.08 | -0.20 | 0.01 | 0.03 | 0.03 | -0.71 | 0.02 | -0.42 | -0.07 | 0.31 | 0.32 | 0.24 | 0.26 | -0.29 | 0.57 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.29 | -0.44% | 0.62% | 4.9% |
| 2 | -0.23 | 0.24 | -0.34% | 0.45% | 3.6% |
| 5 | -0.21 | 0.21 | -0.32% | 0.39% | 3.1% |
| 10 | -0.21 | 0.18 | -0.32% | 0.35% | 2.8% |
| 20 | -0.20 | 0.17 | -0.31% | 0.32% | 2.6% |
| 40 | -0.16 | 0.19 | -0.25% | 0.30% | 2.4% |
| 60 | -0.13 | 0.20 | -0.21% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.19 | -0.20 | -0.21 | -0.20 | -0.20 | -0.18 | -0.18 | -0.19 | -0.20 | -0.19 | -0.19 | -0.20 | -0.21 | -0.21 | -0.21 | -0.21 | -0.22 | -0.22 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | -0.37 | -1.18 | -0.37 | -1.18 | -0.61 | -1.07 |
| 2013 | -0.10 | 0.70 | -0.18 | 0.70 | -0.18 | 0.10 | -0.38 |
| 2014 | -0.18 | -0.49 | -1.38 | -0.49 | -1.38 | -0.51 | -1.01 |
| 2015 | -0.54 | -0.85 | -1.43 | -0.85 | -1.43 | -0.71 | -1.02 |
| 2016 | 0.34 | 2.13 | 1.50 | 2.13 | 1.50 | 1.59 | 1.28 |
| 2017 | -0.42 | -0.38 | -1.03 | -0.38 | -1.03 | -0.77 | -1.14 |
| 2018 | -0.22 | 1.15 | 0.45 | 1.15 | 0.45 | 1.14 | 0.74 |
| 2019 | 0.09 | 1.57 | 0.94 | 1.57 | 0.94 | 1.10 | 0.74 |
| 2020 | -0.34 | -0.36 | -0.71 | -0.36 | -0.71 | -0.08 | -0.32 |
| 2021 | -0.10 | 0.56 | -0.04 | 0.56 | -0.04 | 0.51 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: 166% of the gross P&L (11% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.45% against 0.44%).
- Against the market: long side 0.52% a year (Sharpe 0.55), short side -0.07% (Sharpe -0.08; positive = its names lagged the market); long share 116%. Raw: long 8.38%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 113% | 0.49% | 0.72 | 0.32 |
| mid | 2% | 0.01% | 0.01 | 0.33 |
| high | -15% | -0.07% | -0.09 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.045% | -10.3% | 2285 |
| SGMS@2004-01-02 | SGMS | 0.040% | 9.3% | 2517 |
| CD@2004-01-02 | CAR | 0.038% | 8.8% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.035% | -8.1% | 2517 |
| OIS@2004-01-02 | OIS | 0.033% | 7.5% | 2075 |
| UNT@2004-01-02 | UNT | 0.032% | 7.4% | 1929 |
| FLGT@2016-09-29 | FLGT | -0.030% | -6.9% | 442 |
| NVDA@2004-01-02 | NVDA | -0.028% | -6.5% | 2517 |
| NVTA@2015-02-12 | NVTA | -0.027% | -6.2% | 819 |
| RUN@2015-08-05 | RUN | -0.026% | -6.1% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00142 | 134.8% | -0.1916% | -4.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00095 | 199.7% | -0.1890% | -4.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00111 | 168.1% | -0.1867% | -4.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00118 | 114.4% | 0.1352% | 3.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00121 | 103.9% | -0.1263% | -2.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00133 | 92.7% | -0.1233% | -2.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00071 | 172.2% | 0.1218% | 2.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00099 | 120.1% | 0.1190% | 2.7% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00159 | 65.2% | 0.1036% | 2.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00157 | 60.8% | 0.0955% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.33 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **51,662**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
