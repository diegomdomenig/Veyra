# r2_in1_buy_scaled__bps0p3

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases of at least 0.3 bp of market cap; size LB, decayed over 40 sessions.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.24 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 966% / 25% / 152% |
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.37 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0057 / 2.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / 0.15% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.15 | 0.23 |
| residual Sharpe after momentum and reversal | 0.24 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.31 |
| rank IC x 100 | 0.64 | 0.11 |
| IC t-stat | 3.37 | 1.02 |
| P&L t-stat, gross, unsmoothed | 0.43 | 0.68 |
| Sharpe, gross, best-net half-life | 0.04 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.15 | **0.24** | -0.16 | 0.04 | 0.12 |
| unsmoothed (h0) | 0.15 | 0.24 | -0.16 | 0.04 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.18 | -0.17 | -0.08 | 0.04 | -0.00 | -0.46 | -0.06 | -0.26 | -0.07 | 0.30 | 0.34 | 0.24 | 0.37 | -0.21 | 0.36 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.15 | -1.03% | 1.09% | 8.6% |
| 2 | -0.48 | 0.02 | -1.01% | 0.79% | 6.3% |
| 5 | -0.45 | -0.02 | -0.95% | 0.66% | 5.2% |
| 10 | -0.42 | -0.03 | -0.87% | 0.55% | 4.4% |
| 20 | -0.36 | -0.01 | -0.74% | 0.46% | 3.6% |
| 40 | -0.28 | 0.03 | -0.57% | 0.38% | 3.0% |
| 60 | -0.26 | 0.04 | -0.52% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.63 | 0.61 | 0.63 | 0.63 | 0.63 | 0.62 | 0.63 | 0.64 | 0.60 | 0.65 | 0.66 | 0.68 | 0.67 | 0.67 | 0.66 | 0.68 | 0.66 | 0.68 | 0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | -0.26 | -0.96 | -0.26 | -0.96 | 0.19 | -0.13 |
| 2013 | 0.84 | 0.34 | -0.32 | 0.34 | -0.32 | 0.65 | 0.30 |
| 2014 | 1.13 | -1.16 | -1.87 | -1.16 | -1.87 | -1.27 | -1.63 |
| 2015 | 0.29 | -1.13 | -1.72 | -1.13 | -1.72 | -0.67 | -0.93 |
| 2016 | -0.53 | 1.68 | 1.11 | 1.68 | 1.11 | 2.17 | 1.86 |
| 2017 | 0.97 | 0.06 | -0.62 | 0.06 | -0.62 | 0.39 | 0.01 |
| 2018 | 0.53 | 0.81 | 0.10 | 0.81 | 0.10 | -0.67 | -1.00 |
| 2019 | 1.18 | 1.15 | 0.48 | 1.15 | 0.48 | 1.66 | 1.39 |
| 2020 | 0.71 | -0.35 | -0.91 | -0.35 | -0.91 | -0.81 | -1.07 |
| 2021 | 0.96 | 0.29 | -0.27 | 0.29 | -0.27 | -0.94 | -1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.15

- Top 1% of name-days: 966% of the gross P&L (25% of the absolute contributions); top 10 names: 152%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.69% against 0.31%).
- Against the market: long side 0.22% a year (Sharpe 0.07), short side 0.08% (Sharpe 0.04; positive = its names lagged the market); long share 74%. Raw: long 8.11%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 141% | 0.44% | 0.32 | 0.43 |
| mid | 60% | 0.19% | 0.14 | 0.34 |
| high | -100% | -0.32% | -0.34 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.120% | 38.3% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.103% | 32.7% | 2223 |
| AAVL@2014-07-31 | ADVM | -0.099% | -31.4% | 650 |
| AXK@2004-01-02 | AXDX | 0.084% | 26.8% | 1302 |
| AVEO@2010-03-12 | AVEO | -0.069% | -22.0% | 355 |
| MDCO@2004-01-02 |  | 0.069% | 21.9% | 2034 |
| KOD@2018-10-04 | KOD | 0.068% | 21.7% | 504 |
| WD@2010-12-15 | WD | 0.067% | 21.3% | 1616 |
| ARVN@2018-09-27 | ARVN | 0.067% | 21.2% | 525 |
| ZOLT@2004-01-02 |  | 0.066% | 21.0% | 543 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00353 | 199.7% | 0.7052% | 22.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00539 | 95.1% | 0.5124% | 16.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00600 | -81.2% | -0.4872% | -15.5% | yes |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00772 | -62.3% | -0.4811% | -15.3% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00727 | -64.0% | -0.4655% | -14.8% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00608 | 62.1% | 0.3775% | 12.0% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00650 | -49.6% | -0.3223% | -10.3% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00548 | -55.8% | -0.3054% | -9.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00377 | 76.3% | 0.2881% | 9.2% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.00737 | 38.4% | 0.2832% | 9.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.61 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **13,792**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
