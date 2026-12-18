# r2_in25_sell_abnormal_breadth__past_w21

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending every 21 from 21 to 756 sessions before that the issuer's Form 4 history covers (at least two) (the firm's norm over every past window, at least 24); score -(NS - b) / sqrt(b + 1); W = 21 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.08 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 11% / 17% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 3.97 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0012 / 2.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / -0.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.80 |
| residual Sharpe after momentum and reversal | 1.08 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.94 |
| rank IC x 100 | 0.22 | 0.31 |
| IC t-stat | 3.97 | 4.72 |
| P&L t-stat, gross, unsmoothed | 2.98 | 2.49 |
| Sharpe, gross, best-net half-life | 0.22 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **1.08** | -0.08 | 0.01 | 0.10 |
| unsmoothed (h0) | 0.94 | 1.08 | -0.08 | 0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.25 | 0.12 | -0.02 | -0.09 | -0.38 | 0.02 | -0.03 | -0.01 | 0.09 | 0.11 | 0.26 | 0.12 | -0.11 | 0.23 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.94 | -0.27% | 1.05% | 8.3% |
| 2 | -0.31 | 0.67 | -0.34% | 0.83% | 6.6% |
| 5 | -0.38 | 0.48 | -0.44% | 0.74% | 5.8% |
| 10 | -0.39 | 0.36 | -0.46% | 0.63% | 5.0% |
| 20 | -0.32 | 0.28 | -0.40% | 0.50% | 3.9% |
| 40 | -0.26 | 0.23 | -0.33% | 0.38% | 3.0% |
| 60 | -0.23 | 0.22 | -0.30% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.17 | 0.14 | 0.12 | 0.12 | 0.11 | 0.10 | 0.10 | 0.08 | 0.08 | 0.07 | 0.05 | 0.04 | 0.03 | 0.04 | 0.03 | 0.02 | 0.02 | 0.01 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -0.01 | -1.27 | -0.01 | -1.27 | -1.22 | -1.68 |
| 2013 | -0.09 | -1.78 | -3.52 | -1.78 | -3.52 | -1.10 | -1.67 |
| 2014 | 0.31 | 0.80 | -0.69 | 0.80 | -0.69 | 0.61 | 0.09 |
| 2015 | 0.24 | 1.06 | -0.19 | 1.06 | -0.19 | -0.21 | -0.64 |
| 2016 | 0.43 | 2.71 | 1.43 | 2.71 | 1.43 | 2.39 | 1.95 |
| 2017 | 0.30 | 1.68 | 0.27 | 1.68 | 0.27 | -0.11 | -0.66 |
| 2018 | 0.06 | 0.72 | -0.55 | 0.72 | -0.55 | 0.82 | 0.33 |
| 2019 | 0.34 | 1.65 | 0.43 | 1.65 | 0.43 | 0.41 | -0.08 |
| 2020 | 0.22 | 1.28 | 0.49 | 1.28 | 0.49 | -0.26 | -0.62 |
| 2021 | 0.34 | 0.83 | -0.18 | 0.83 | -0.18 | 0.67 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 1.14% against 1.03%).
- Against the market: long side 0.65% a year (Sharpe 0.83), short side 0.37% (Sharpe 0.49; positive = its names lagged the market); long share 64%. Raw: long 8.52%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.34% | 0.52 | 0.32 |
| mid | 52% | 0.54% | 0.81 | 0.32 |
| high | 15% | 0.15% | 0.25 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BRKS@2004-01-02 | AZTA | 0.045% | 4.4% | 2517 |
| AMBA@2012-10-10 | AMBA | 0.043% | 4.2% | 1797 |
| GIII@2004-01-02 | GIII | 0.040% | 3.9% | 2517 |
| MOH@2004-01-02 | MOH | 0.038% | 3.7% | 2517 |
| CD@2004-01-02 | CAR | 0.036% | 3.6% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.035% | -3.4% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.031% | 3.0% | 1181 |
| CACC@2004-01-02 | CACC | 0.030% | 3.0% | 2142 |
| AVII@2004-01-02 | SRPT | -0.029% | -2.8% | 2328 |
| AMZN@2004-01-02 | AMZN | -0.028% | -2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00099 | 199.7% | -0.1971% | -1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00059 | 295.4% | -0.1747% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00105 | 134.8% | -0.1420% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1217% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00091 | 114.4% | 0.1040% | 1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00106 | 95.2% | -0.1014% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00070 | 140.1% | -0.0987% | -1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00104 | 92.7% | -0.0966% | -0.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00131 | 68.6% | -0.0897% | -0.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00137 | 65.2% | 0.0890% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.17 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **53,860**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
