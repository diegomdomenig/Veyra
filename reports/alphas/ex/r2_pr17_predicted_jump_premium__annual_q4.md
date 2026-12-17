# r2_pr17_predicted_jump_premium__annual_q4

Any event 364 days back only (window -9..+3).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 188% / 24% / 20% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.57 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.88 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / -0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.74 |
| residual Sharpe after momentum and reversal | 0.66 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.64 |
| rank IC x 100 | -0.08 | -0.09 |
| IC t-stat | -0.57 | -0.73 |
| P&L t-stat, gross, unsmoothed | 2.26 | 2.14 |
| Sharpe, gross, best-net half-life | 0.09 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.66** | 0.04 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.74 | 0.66 | 0.04 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | 0.01 | 0.00 | -0.05 | 0.14 | -0.03 | -0.04 | -0.12 | 0.03 | -0.01 | -0.00 | 0.10 | 0.02 | -0.01 | 0.07 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | 0.74 | -1.85% | 3.16% | 25.0% |
| 2 | -0.63 | 0.59 | -1.26% | 2.18% | 17.3% |
| 5 | -0.78 | 0.33 | -1.33% | 1.64% | 13.0% |
| 10 | -0.90 | 0.12 | -1.31% | 1.24% | 9.8% |
| 20 | -0.90 | -0.00 | -1.20% | 0.94% | 7.5% |
| 40 | -0.70 | 0.03 | -0.94% | 0.73% | 5.8% |
| 60 | -0.54 | 0.09 | -0.76% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.05 | -0.07 | -0.05 | -0.10 | -0.13 | -0.22 | -0.24 | -0.33 | -0.23 | -0.14 | -0.19 | -0.02 | -0.03 | -0.00 | 0.02 | -0.05 | 0.01 | -0.03 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 1.90 | 0.18 | 1.90 | 0.18 | -0.02 | -0.62 |
| 2013 | -0.01 | -0.95 | -3.44 | -0.95 | -3.44 | 0.71 | -0.17 |
| 2014 | 0.37 | 2.02 | -0.28 | 2.02 | -0.28 | -0.33 | -1.06 |
| 2015 | 0.60 | 1.10 | -0.63 | 1.10 | -0.63 | 0.50 | -0.10 |
| 2016 | -0.32 | 2.17 | 0.25 | 2.17 | 0.25 | 0.49 | -0.22 |
| 2017 | -0.26 | 0.08 | -1.73 | 0.08 | -1.73 | -0.46 | -1.27 |
| 2018 | -0.46 | -0.50 | -2.37 | -0.50 | -2.37 | -1.08 | -1.82 |
| 2019 | -0.30 | 0.48 | -1.38 | 0.48 | -1.38 | -0.11 | -0.86 |
| 2020 | -0.12 | 2.24 | 1.16 | 2.24 | 1.16 | -0.34 | -0.80 |
| 2021 | -0.52 | -1.19 | -2.42 | -1.19 | -2.42 | 1.40 | 0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: 188% of the gross P&L (24% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.24% against 1.56%).
- Against the market: long side 1.91% a year (Sharpe 0.83), short side -0.33% (Sharpe -0.31; positive = its names lagged the market); long share 121%. Raw: long 9.72%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.36% | 0.25 | 0.32 |
| mid | 54% | 0.84% | 0.65 | 0.33 |
| high | 23% | 0.35% | 0.31 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | 0.085% | 5.4% | 636 |
| AVII@2004-01-02 | SRPT | 0.080% | 5.1% | 2328 |
| WKHS@2016-01-07 | WKHS | 0.078% | 5.0% | 357 |
| CREE@2004-01-02 | WOLF | -0.071% | -4.5% | 2517 |
| AIMT@2015-08-06 |  | 0.068% | 4.4% | 762 |
| SIGY@2004-01-02 | SIG | 0.065% | 4.2% | 2517 |
| MOV@2004-01-02 | MOV | 0.065% | 4.2% | 2517 |
| BBBY@2004-01-02 | BBBY | -0.065% | -4.2% | 2496 |
| CLVS@2011-11-16 | CLVS | -0.064% | -4.1% | 1730 |
| GIII@2004-01-02 | GIII | 0.064% | 4.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00588 | 146.0% | 0.8590% | 5.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00359 | 199.7% | 0.7180% | 4.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00373 | 171.6% | 0.6398% | 4.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00431 | 121.7% | 0.5249% | 3.4% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00544 | 92.4% | 0.5027% | 3.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00199 | 230.9% | 0.4606% | 3.0% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00532 | -69.6% | -0.3701% | -2.4% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.00571 | 60.2% | 0.3440% | 2.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00274 | 124.5% | 0.3414% | 2.2% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00586 | 57.4% | 0.3365% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.15 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **3,684**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
