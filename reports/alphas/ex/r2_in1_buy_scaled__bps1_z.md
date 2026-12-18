# r2_in1_buy_scaled__bps1_z

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases of at least 1 bp of market cap; size LB, decayed over 40 sessions, z-scored.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 379% / 35% / 67% |
| rank IC (1 session ahead), mean | 0.0079 |
| IC information ratio, annualised | 1.14 |
| IC t-stat (Newey-West, 10 lags) | 3.78 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.25% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.40 |
| residual Sharpe after momentum and reversal | 0.60 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.43 |
| rank IC x 100 | 0.79 | 0.19 |
| IC t-stat | 3.78 | 1.53 |
| P&L t-stat, gross, unsmoothed | 1.47 | 1.23 |
| Sharpe, gross, best-net half-life | 0.37 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.60** | -0.15 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.48 | 0.60 | -0.15 | -0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.16 | -0.07 | -0.09 | 0.03 | 0.02 | -0.33 | -0.02 | -0.20 | -0.07 | 0.22 | 0.24 | 0.12 | 0.27 | -0.12 | 0.19 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.48 | -0.04% | 1.19% | 9.5% |
| 2 | -0.06 | 0.34 | -0.16% | 0.88% | 7.0% |
| 5 | -0.07 | 0.27 | -0.21% | 0.73% | 5.8% |
| 10 | -0.03 | 0.28 | -0.08% | 0.60% | 4.8% |
| 20 | 0.03 | 0.31 | 0.07% | 0.49% | 3.9% |
| 40 | 0.09 | 0.35 | 0.23% | 0.41% | 3.3% |
| 60 | 0.11 | 0.37 | 0.28% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.79 | 0.79 | 0.78 | 0.79 | 0.81 | 0.81 | 0.81 | 0.78 | 0.81 | 0.78 | 0.81 | 0.82 | 0.88 | 0.85 | 0.88 | 0.86 | 0.85 | 0.85 | 0.85 | 0.85 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.74 | 0.67 | 0.21 | 0.67 | 0.21 | 0.56 | 0.36 |
| 2013 | 0.82 | 1.01 | 0.47 | 1.01 | 0.47 | 0.14 | -0.11 |
| 2014 | 1.52 | -1.04 | -1.62 | -1.04 | -1.62 | -0.73 | -1.03 |
| 2015 | 0.46 | -0.64 | -1.10 | -0.64 | -1.10 | -0.48 | -0.70 |
| 2016 | -0.22 | 1.30 | 0.85 | 1.30 | 0.85 | 2.31 | 2.02 |
| 2017 | 1.07 | 1.47 | 0.93 | 1.47 | 0.93 | 0.41 | 0.09 |
| 2018 | 0.33 | -0.11 | -0.64 | -0.11 | -0.64 | -0.57 | -0.86 |
| 2019 | 0.93 | 1.85 | 1.34 | 1.85 | 1.34 | 2.89 | 2.65 |
| 2020 | 0.69 | 0.69 | 0.22 | 0.69 | 0.22 | -0.08 | -0.33 |
| 2021 | 1.61 | -0.35 | -0.83 | -0.35 | -0.83 | -0.81 | -1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: 379% of the gross P&L (35% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.66% against 1.40%).
- Against the market: long side 1.01% a year (Sharpe 0.27), short side 0.38% (Sharpe 0.17; positive = its names lagged the market); long share 73%. Raw: long 8.87%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 1.71% | 0.78 | 0.45 |
| mid | -30% | -0.42% | -0.22 | 0.32 |
| high | 8% | 0.11% | 0.10 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.232% | 16.6% | 1292 |
| ARVN@2018-09-27 | ARVN | 0.178% | 12.7% | 513 |
| ASPS@2009-08-10 | ASPS | 0.171% | 12.2% | 2223 |
| AAVL@2014-07-31 | ADVM | -0.163% | -11.7% | 640 |
| REXX@2007-07-25 | REXX | -0.149% | -10.6% | 839 |
| KOD@2018-10-04 | KOD | 0.146% | 10.4% | 492 |
| AAOI@2013-09-26 | AAOI | 0.133% | 9.5% | 1541 |
| HIBB@2004-01-02 | HIBB | 0.133% | 9.5% | 2505 |
| AVII@2004-01-02 | SRPT | 0.132% | 9.4% | 2316 |
| ZOLT@2004-01-02 |  | 0.125% | 8.9% | 543 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00921 | 199.7% | 1.8403% | 13.2% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01988 | -62.3% | -1.2389% | -8.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.01114 | 95.1% | 1.0587% | 7.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00924 | -81.2% | -0.7497% | -5.4% | yes |
| 2021-05-07 | EPZM@2013-05-31 | EPZM | 0.02706 | 21.7% | 0.5880% | 4.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00816 | 67.6% | 0.5515% | 3.9% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.03019 | 18.1% | 0.5473% | 3.9% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.01238 | 38.4% | 0.4760% | 3.4% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.01298 | -36.0% | -0.4671% | -3.3% |  |
| 2013-08-02 | BTH@2004-01-02 | BTH | 0.02133 | -21.9% | -0.4671% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | 0.67 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **14,142**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
