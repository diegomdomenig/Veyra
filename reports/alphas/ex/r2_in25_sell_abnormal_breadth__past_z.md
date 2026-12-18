# r2_in25_sell_abnormal_breadth__past_z

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending every 63 from 63 to 756 sessions before that the issuer's Form 4 history covers (at least two) (at least eight); score -(NS - b) / (s + 0.5), s the standard deviation of NS over those windows; W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.40 / 1.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 11% / -5% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.76 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | -0.0009 / -1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.47 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.25% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.77 |
| residual Sharpe after momentum and reversal | 1.40 | 1.25 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.81 |
| rank IC x 100 | -0.05 | -0.03 |
| IC t-stat | -0.76 | -0.48 |
| P&L t-stat, gross, unsmoothed | 2.47 | 2.54 |
| Sharpe, gross, best-net half-life | 0.76 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.14 |
| best-net half-life | 0 | 0 |
| style R² | 0.47 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **1.40** | -0.20 | 0.01 | 0.49 |
| unsmoothed (h0) | 0.76 | 1.40 | -0.20 | 0.01 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.09 | -0.22 | 0.05 | 0.02 | -0.00 | -0.64 | -0.02 | -0.19 | -0.14 | 0.24 | 0.26 | 0.28 | 0.21 | -0.22 | 0.47 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.76 | 0.02% | 0.72% | 5.7% |
| 2 | 0.01 | 0.60 | 0.02% | 0.53% | 4.2% |
| 5 | -0.00 | 0.52 | -0.00% | 0.47% | 3.7% |
| 10 | -0.05 | 0.42 | -0.07% | 0.43% | 3.4% |
| 20 | -0.12 | 0.30 | -0.18% | 0.39% | 3.1% |
| 40 | -0.15 | 0.22 | -0.25% | 0.35% | 2.8% |
| 60 | -0.16 | 0.19 | -0.26% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.09 | -0.11 | -0.11 | -0.10 | -0.11 | -0.11 | -0.10 | -0.10 | -0.10 | -0.09 | -0.10 | -0.10 | -0.10 | -0.11 | -0.11 | -0.12 | -0.12 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.55 | -0.38 | 0.55 | -0.38 | 0.55 | -0.38 |
| 2013 | -0.15 | 0.46 | -0.68 | 0.46 | -0.68 | 0.46 | -0.68 |
| 2014 | -0.05 | 0.72 | -0.33 | 0.72 | -0.33 | 0.72 | -0.33 |
| 2015 | -0.27 | 0.00 | -0.74 | 0.00 | -0.74 | 0.00 | -0.74 |
| 2016 | 0.34 | 2.91 | 2.10 | 2.91 | 2.10 | 2.91 | 2.10 |
| 2017 | -0.17 | 0.92 | 0.03 | 0.92 | 0.03 | 0.92 | 0.03 |
| 2018 | -0.21 | 0.71 | -0.18 | 0.71 | -0.18 | 0.71 | -0.18 |
| 2019 | 0.22 | 1.97 | 1.16 | 1.97 | 1.16 | 1.97 | 1.16 |
| 2020 | -0.27 | -0.04 | -0.46 | -0.04 | -0.46 | -0.04 | -0.46 |
| 2021 | 0.10 | 0.65 | -0.09 | 0.65 | -0.09 | 0.65 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 80% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.04% against 0.99%).
- Against the market: long side 0.75% a year (Sharpe 0.88), short side 0.25% (Sharpe 0.27; positive = its names lagged the market); long share 75%. Raw: long 8.61%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.67% | 1.03 | 0.31 |
| mid | 38% | 0.38% | 0.54 | 0.32 |
| high | -6% | -0.06% | -0.09 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.050% | -5.0% | 2285 |
| AVII@2004-01-02 | SRPT | -0.034% | -3.4% | 2328 |
| NVTA@2015-02-12 | NVTA | -0.033% | -3.3% | 819 |
| NVDA@2004-01-02 | NVDA | -0.031% | -3.2% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.029% | -2.9% | 442 |
| OIS@2004-01-02 | OIS | 0.027% | 2.7% | 2075 |
| IMAX@2004-01-02 | IMAX | 0.026% | 2.6% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.025% | 2.5% | 2517 |
| AIR@2004-01-02 | AIR | 0.024% | 2.5% | 2517 |
| GIII@2004-01-02 | GIII | 0.024% | 2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00120 | 199.7% | -0.2394% | -2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00145 | 134.8% | -0.1960% | -2.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00133 | 103.9% | -0.1382% | -1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00145 | 92.7% | -0.1346% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00070 | 168.1% | -0.1176% | -1.2% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00171 | 65.2% | 0.1112% | 1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00091 | 114.4% | 0.1045% | 1.1% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00167 | 60.8% | 0.1013% | 1.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00146 | 68.6% | -0.1000% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00034 | 295.4% | -0.0991% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | -0.09 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **53,930**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
