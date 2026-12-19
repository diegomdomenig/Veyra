# r2_fc31_cfo_resid_10q__diff

The plain difference c - e, SUR(cfo_q / A1) - SUR(net_income_q / A1), DECAY 20 from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names (FC31 f).

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 22% / 14% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.35 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.91 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.21 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.55 | 0.13 |
| residual Sharpe after momentum and reversal | 0.60 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.27 |
| rank IC x 100 | 0.06 | 0.03 |
| IC t-stat | 1.35 | 0.57 |
| P&L t-stat, gross, unsmoothed | 1.83 | 0.42 |
| Sharpe, gross, best-net half-life | 0.32 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.60** | -0.09 | 0.02 | 0.03 |
| unsmoothed (h0) | 0.55 | 0.60 | -0.09 | 0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.11 | -0.07 | -0.00 | 0.01 | -0.10 | -0.37 | 0.04 | -0.21 | -0.10 | 0.20 | 0.17 | 0.11 | 0.10 | -0.16 | 0.18 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | 0.55 | -2.26% | 3.40% | 27.0% |
| 2 | -1.16 | -0.07 | -2.48% | 2.08% | 16.5% |
| 5 | -1.15 | -0.12 | -1.75% | 1.32% | 10.5% |
| 10 | -0.69 | 0.24 | -0.81% | 0.84% | 6.7% |
| 20 | -0.45 | 0.27 | -0.52% | 0.58% | 4.6% |
| 40 | -0.24 | 0.34 | -0.29% | 0.46% | 3.7% |
| 60 | -0.20 | 0.32 | -0.26% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.02 | -0.01 | -0.04 | -0.01 | -0.05 | -0.01 | 0.03 | 0.03 | 0.03 | -0.00 | -0.01 | -0.01 | -0.02 | 0.01 | -0.02 | -0.04 | -0.04 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.66 | -0.69 | 0.66 | -0.69 | 0.95 | 0.49 |
| 2013 | 0.17 | 1.14 | -0.73 | 1.14 | -0.73 | 1.46 | 0.73 |
| 2014 | 0.07 | 0.31 | -1.66 | 0.31 | -1.66 | -0.75 | -1.48 |
| 2015 | -0.26 | -0.89 | -2.69 | -0.89 | -2.69 | -0.21 | -0.74 |
| 2016 | 0.29 | 0.67 | -0.69 | 0.67 | -0.69 | 2.28 | 1.74 |
| 2017 | -0.07 | 0.46 | -1.30 | 0.46 | -1.30 | 0.20 | -0.42 |
| 2018 | 0.12 | 1.43 | -0.17 | 1.43 | -0.17 | 2.29 | 1.67 |
| 2019 | 0.22 | 1.70 | 0.12 | 1.70 | 0.12 | 0.68 | 0.11 |
| 2020 | -0.01 | 0.81 | -0.18 | 0.81 | -0.18 | -2.25 | -2.63 |
| 2021 | 0.08 | -0.74 | -2.12 | -0.74 | -2.12 | 0.65 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: 25% of the gross P&L (22% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.37% against 1.38%).
- Against the market: long side -0.34% a year (Sharpe -0.13), short side 1.71% (Sharpe 0.70; positive = its names lagged the market); long share -25%. Raw: long 6.73%, short -5.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 1.18% | 0.75 | 0.28 |
| mid | -14% | -0.20% | -0.12 | 0.30 |
| high | 28% | 0.39% | 0.25 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLCE@2004-01-02 | PLCE | -0.168% | -12.2% | 787 |
| SFIX@2017-11-17 | SFIX | 0.148% | 10.7% | 171 |
| CTRN@2005-05-18 | CTRN | 0.111% | 8.1% | 591 |
| RSC@2004-01-02 | REX | -0.104% | -7.6% | 505 |
| KBH@2004-01-02 | KBH | 0.104% | 7.6% | 710 |
| CAMP@2004-01-02 | CAMP | 0.102% | 7.4% | 497 |
| IRTC@2016-10-20 | IRTC | 0.101% | 7.3% | 259 |
| AIR@2004-01-02 | AIR | 0.095% | 6.9% | 726 |
| SPWH@2014-04-17 | SPWH | -0.095% | -6.9% | 155 |
| BBBY@2004-01-02 | BBBY | -0.094% | -6.8% | 463 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | HPQ@2004-01-02 | HPQ | 0.06015 | -13.0% | -0.7796% | -5.7% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.02612 | 24.8% | 0.6480% | 4.7% |  |
| 2013-10-09 | MW@2004-01-02 | MW | 0.01996 | 27.8% | 0.5545% | 4.0% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00683 | 81.1% | 0.5537% | 4.0% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.01403 | 38.4% | 0.5384% | 3.9% |  |
| 2013-01-23 | KBH@2004-01-02 | KBH | 0.05607 | 8.9% | 0.4981% | 3.6% |  |
| 2016-10-18 | RECN@2004-01-02 | RECN | 0.04105 | 11.7% | 0.4809% | 3.5% |  |
| 2019-04-08 | NBEV@2017-02-14 | NBEV | -0.01246 | 38.6% | -0.4804% | -3.5% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | -0.02454 | -19.2% | 0.4723% | 3.4% |  |
| 2020-04-17 | GCO@2004-01-02 | GCO | -0.02217 | 20.2% | -0.4484% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | -0.06 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **73,551**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
