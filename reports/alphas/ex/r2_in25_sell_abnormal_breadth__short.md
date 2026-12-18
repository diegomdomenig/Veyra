# r2_in25_sell_abnormal_breadth__short

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); the shortfall side only: -min(NS - b, 0) / sqrt(b + 1) (variant c); W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 10% / -10% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.73 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 57% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.92 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / -0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.63 |
| residual Sharpe after momentum and reversal | 0.98 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.68 |
| rank IC x 100 | -0.10 | -0.03 |
| IC t-stat | -1.73 | -0.59 |
| P&L t-stat, gross, unsmoothed | 1.92 | 2.08 |
| Sharpe, gross, best-net half-life | 0.43 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.09 |
| best-net half-life | 5 | 2 |
| style R² | 0.38 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.98** | -0.15 | 0.01 | 0.37 |
| unsmoothed (h0) | 0.59 | 0.98 | -0.15 | 0.01 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.05 | -0.23 | 0.06 | 0.02 | -0.01 | -0.58 | -0.03 | -0.20 | -0.07 | 0.21 | 0.23 | 0.30 | 0.20 | -0.21 | 0.38 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.59 | -0.36% | 0.78% | 6.2% |
| 2 | -0.21 | 0.49 | -0.24% | 0.57% | 4.5% |
| 5 | -0.19 | 0.43 | -0.22% | 0.50% | 3.9% |
| 10 | -0.22 | 0.34 | -0.27% | 0.45% | 3.6% |
| 20 | -0.27 | 0.22 | -0.36% | 0.40% | 3.2% |
| 40 | -0.27 | 0.15 | -0.39% | 0.35% | 2.8% |
| 60 | -0.24 | 0.15 | -0.36% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.11 | -0.13 | -0.15 | -0.12 | -0.12 | -0.11 | -0.12 | -0.11 | -0.12 | -0.11 | -0.11 | -0.10 | -0.10 | -0.10 | -0.11 | -0.12 | -0.13 | -0.14 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.03 | -1.08 | 0.03 | -1.08 | -0.06 | -0.84 |
| 2013 | -0.05 | 0.62 | -0.62 | 0.62 | -0.62 | 0.37 | -0.45 |
| 2014 | 0.12 | 0.14 | -1.10 | 0.14 | -1.10 | -0.07 | -0.91 |
| 2015 | -0.36 | -0.93 | -1.79 | -0.93 | -1.79 | -1.01 | -1.60 |
| 2016 | 0.26 | 3.09 | 2.14 | 3.09 | 2.14 | 2.76 | 2.11 |
| 2017 | -0.25 | 0.58 | -0.41 | 0.58 | -0.41 | 0.02 | -0.65 |
| 2018 | -0.30 | 0.69 | -0.37 | 0.69 | -0.37 | 0.66 | -0.09 |
| 2019 | 0.07 | 1.12 | 0.10 | 1.12 | 0.10 | 0.77 | 0.09 |
| 2020 | -0.26 | -0.03 | -0.60 | -0.03 | -0.60 | -0.07 | -0.46 |
| 2021 | -0.29 | 1.34 | 0.41 | 1.34 | 0.41 | 1.46 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: 83% of the gross P&L (10% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.71% against 0.67%).
- Against the market: long side 0.72% a year (Sharpe 0.77), short side -0.04% (Sharpe -0.07; positive = its names lagged the market); long share 106%. Raw: long 8.58%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.33% | 0.48 | 0.32 |
| mid | 42% | 0.28% | 0.44 | 0.32 |
| high | 9% | 0.06% | 0.10 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.043% | -6.4% | 2328 |
| MED@2004-01-02 | MED | 0.035% | 5.2% | 2517 |
| NVTA@2015-02-12 | NVTA | -0.033% | -4.9% | 819 |
| GME@2004-01-02 | GME | -0.028% | -4.2% | 2285 |
| GIII@2004-01-02 | GIII | 0.026% | 3.9% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.024% | -3.6% | 2517 |
| CD@2004-01-02 | CAR | 0.024% | 3.6% | 2517 |
| CLR@2007-05-15 | CLR | 0.023% | 3.4% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.023% | -3.4% | 1824 |
| GTLS@2006-07-26 | GTLS | -0.023% | -3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00088 | 151.2% | 0.1338% | 2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00044 | 295.4% | -0.1292% | -1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00057 | 199.7% | -0.1142% | -1.7% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00173 | 65.2% | 0.1126% | 1.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00127 | 87.7% | 0.1111% | 1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00077 | 134.8% | -0.1037% | -1.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00090 | 114.4% | 0.1034% | 1.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00084 | 120.1% | 0.1005% | 1.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00122 | -81.4% | -0.0989% | -1.5% | yes |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00162 | 60.8% | 0.0983% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.16 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **51,844**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
