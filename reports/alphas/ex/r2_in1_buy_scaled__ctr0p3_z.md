# r2_in1_buy_scaled__ctr0p3_z

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; signed size ln((1 + bps) / (1 + centre)), centre 0.3 bp, decayed over 40 sessions, z-scored.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 415% / 31% / 69% |
| rank IC (1 session ahead), mean | 0.0073 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.86 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0063 / -2.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.15% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.34 |
| residual Sharpe after momentum and reversal | 0.49 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.36 |
| rank IC x 100 | 0.73 | 0.12 |
| IC t-stat | 3.86 | 1.05 |
| P&L t-stat, gross, unsmoothed | 1.19 | 1.00 |
| Sharpe, gross, best-net half-life | 0.35 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.49** | -0.11 | -0.01 | 0.04 |
| unsmoothed (h0) | 0.40 | 0.49 | -0.11 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.17 | -0.05 | -0.09 | 0.03 | 0.05 | -0.31 | -0.03 | -0.16 | -0.08 | 0.20 | 0.22 | 0.10 | 0.25 | -0.11 | 0.17 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.40 | -0.53% | 1.27% | 10.0% |
| 2 | -0.26 | 0.21 | -0.65% | 0.92% | 7.3% |
| 5 | -0.25 | 0.17 | -0.60% | 0.75% | 6.0% |
| 10 | -0.18 | 0.19 | -0.43% | 0.62% | 4.9% |
| 20 | -0.08 | 0.25 | -0.18% | 0.50% | 4.0% |
| 40 | 0.03 | 0.32 | 0.06% | 0.41% | 3.3% |
| 60 | 0.07 | 0.35 | 0.15% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.73 | 0.73 | 0.71 | 0.71 | 0.73 | 0.73 | 0.72 | 0.70 | 0.70 | 0.68 | 0.71 | 0.69 | 0.71 | 0.69 | 0.70 | 0.69 | 0.68 | 0.68 | 0.69 | 0.69 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 0.82 | 0.25 | 0.82 | 0.25 | 0.60 | 0.37 |
| 2013 | 0.63 | 0.63 | -0.09 | 0.63 | -0.09 | 0.02 | -0.26 |
| 2014 | 1.34 | -1.58 | -2.27 | -1.58 | -2.27 | -0.92 | -1.25 |
| 2015 | 0.48 | -0.64 | -1.21 | -0.64 | -1.21 | -0.53 | -0.77 |
| 2016 | -0.19 | 1.29 | 0.77 | 1.29 | 0.77 | 2.57 | 2.27 |
| 2017 | 0.91 | 1.22 | 0.56 | 1.22 | 0.56 | 0.71 | 0.36 |
| 2018 | 0.45 | 0.02 | -0.68 | 0.02 | -0.68 | -0.70 | -1.02 |
| 2019 | 0.88 | 2.00 | 1.35 | 2.00 | 1.35 | 2.89 | 2.63 |
| 2020 | 0.70 | 0.63 | 0.07 | 0.63 | 0.07 | -0.07 | -0.34 |
| 2021 | 1.45 | -0.48 | -1.08 | -0.48 | -1.08 | -1.30 | -1.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 415% of the gross P&L (31% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.23% against 0.98%).
- Against the market: long side 0.87% a year (Sharpe 0.27), short side 0.10% (Sharpe 0.05; positive = its names lagged the market); long share 90%. Raw: long 8.76%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | 1.13% | 0.61 | 0.42 |
| mid | -29% | -0.29% | -0.17 | 0.31 |
| high | 14% | 0.13% | 0.13 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAVL@2014-07-31 | ADVM | -0.148% | -15.1% | 650 |
| AXK@2004-01-02 | AXDX | 0.142% | 14.5% | 1302 |
| ASPS@2009-08-10 | ASPS | 0.134% | 13.7% | 2223 |
| AVII@2004-01-02 | SRPT | 0.131% | 13.4% | 2328 |
| ARVN@2018-09-27 | ARVN | 0.130% | 13.3% | 525 |
| REXX@2007-07-25 | REXX | -0.126% | -12.9% | 839 |
| KOD@2018-10-04 | KOD | 0.117% | 11.9% | 504 |
| AAOI@2013-09-26 | AAOI | 0.104% | 10.6% | 1553 |
| MDCO@2004-01-02 |  | 0.099% | 10.1% | 2034 |
| HIBB@2004-01-02 | HIBB | 0.097% | 9.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00823 | 199.7% | 1.6444% | 16.8% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01598 | -62.3% | -0.9959% | -10.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00834 | 95.1% | 0.7926% | 8.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00662 | -81.2% | -0.5371% | -5.5% | yes |
| 2021-05-07 | EPZM@2013-05-31 | EPZM | 0.02164 | 21.7% | 0.4703% | 4.8% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00670 | 67.6% | 0.4529% | 4.6% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.02229 | 18.1% | 0.4041% | 4.1% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00883 | -44.1% | -0.3892% | -4.0% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00688 | -49.6% | -0.3416% | -3.5% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00529 | -64.1% | -0.3392% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 0.60 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **14,590**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
