# r2_in25_sell_abnormal_breadth__act

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); score -(NS - b) / sqrt(b + 1), carried; only firms whose insiders usually sell at this time of year (b > 0), others neutral; W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 138% / 11% / -6% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.93 |
| IC t-stat (Newey-West, 10 lags) | -3.07 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | -0.0021 / -2.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / -0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.50 |
| residual Sharpe after momentum and reversal | 0.91 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.42 |
| rank IC x 100 | -0.17 | -0.21 |
| IC t-stat | -3.07 | -3.19 |
| P&L t-stat, gross, unsmoothed | 1.34 | 1.57 |
| Sharpe, gross, best-net half-life | 0.00 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.91** | -0.22 | 0.01 | 0.48 |
| unsmoothed (h0) | 0.41 | 0.91 | -0.22 | 0.01 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.11 | -0.17 | -0.04 | 0.02 | 0.07 | -0.72 | -0.01 | -0.41 | -0.11 | 0.32 | 0.32 | 0.26 | 0.28 | -0.28 | 0.59 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.41 | -0.73% | 1.08% | 8.6% |
| 2 | -0.40 | 0.25 | -0.60% | 0.73% | 5.8% |
| 5 | -0.37 | 0.18 | -0.57% | 0.59% | 4.7% |
| 10 | -0.38 | 0.10 | -0.59% | 0.50% | 4.0% |
| 20 | -0.41 | 0.00 | -0.67% | 0.43% | 3.4% |
| 40 | -0.37 | -0.01 | -0.63% | 0.36% | 2.9% |
| 60 | -0.33 | 0.00 | -0.57% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.21 | -0.23 | -0.22 | -0.22 | -0.23 | -0.21 | -0.20 | -0.19 | -0.17 | -0.17 | -0.18 | -0.18 | -0.19 | -0.18 | -0.20 | -0.20 | -0.22 | -0.23 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.03 | -1.17 | 0.03 | -1.17 | -0.58 | -1.06 |
| 2013 | -0.15 | 1.28 | -0.04 | 1.28 | -0.04 | 0.82 | 0.32 |
| 2014 | -0.20 | -0.41 | -1.64 | -0.41 | -1.64 | -0.44 | -0.94 |
| 2015 | -0.53 | -0.94 | -1.84 | -0.94 | -1.84 | -0.90 | -1.23 |
| 2016 | 0.19 | 2.83 | 1.66 | 2.83 | 1.66 | 1.69 | 1.34 |
| 2017 | -0.29 | 0.01 | -1.08 | 0.01 | -1.08 | -1.31 | -1.71 |
| 2018 | -0.30 | 0.00 | -1.03 | 0.00 | -1.03 | 0.49 | 0.08 |
| 2019 | 0.13 | 1.85 | 0.85 | 1.85 | 0.85 | 0.71 | 0.37 |
| 2020 | -0.38 | -0.57 | -1.10 | -0.57 | -1.10 | -0.64 | -0.85 |
| 2021 | -0.06 | 1.45 | 0.62 | 1.45 | 0.62 | 0.54 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: 138% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.49% against 0.61%).
- Against the market: long side 0.59% a year (Sharpe 0.53), short side 0.03% (Sharpe 0.03; positive = its names lagged the market); long share 95%. Raw: long 8.45%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.41% | 0.55 | 0.30 |
| mid | 12% | 0.07% | 0.09 | 0.32 |
| high | 21% | 0.13% | 0.16 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVTA@2015-02-12 | NVTA | -0.055% | -9.0% | 689 |
| FMI@2013-09-25 |  | -0.040% | -6.6% | 543 |
| SAM@2004-01-02 | SAM | -0.039% | -6.4% | 2382 |
| OIS@2004-01-02 | OIS | 0.034% | 5.6% | 1147 |
| GIII@2004-01-02 | GIII | 0.033% | 5.5% | 2346 |
| CD@2004-01-02 | CAR | 0.031% | 5.1% | 2197 |
| OCw@2006-10-23 | OC | 0.029% | 4.8% | 2363 |
| MED@2004-01-02 | MED | 0.028% | 4.7% | 1936 |
| EBIX@2004-01-02 | EBIX | -0.028% | -4.7% | 1906 |
| RUBI@2014-04-02 | MGNI | -0.028% | -4.6% | 448 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00235 | 65.2% | 0.1530% | 2.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00167 | 87.7% | 0.1468% | 2.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00241 | 60.8% | 0.1463% | 2.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00154 | 92.6% | -0.1431% | -2.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00122 | 114.4% | 0.1400% | 2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00079 | 168.1% | -0.1330% | -2.2% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00163 | -73.9% | 0.1208% | 2.0% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00143 | -81.4% | -0.1160% | -1.9% | yes |
| 2020-03-17 | PCR@2004-01-02 | TPC | 0.00249 | -45.4% | -0.1133% | -1.9% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00171 | 65.5% | -0.1119% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.24 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **51,942**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
