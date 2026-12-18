# r2_nw3_bad_news_drift_asymmetry__h21

Main, H = 21 (variant d).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.02** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.06 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.01 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1666% / 15% / 296% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.12 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.61% / 0.19% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.02 | 0.23 |
| residual Sharpe after momentum and reversal | 0.06 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | 0.28 |
| rank IC x 100 | -0.05 | 0.09 |
| IC t-stat | -1.12 | 1.77 |
| P&L t-stat, gross, unsmoothed | 0.06 | 0.78 |
| Sharpe, gross, best-net half-life | -0.19 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.02 | **0.06** | 0.06 | -0.08 | 0.01 |
| unsmoothed (h0) | 0.02 | 0.06 | 0.06 | -0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.06 | 0.30 | -0.00 | -0.04 | 0.17 | 0.36 | -0.01 | 0.10 | -0.10 | -0.17 | -0.11 | -0.20 | -0.12 | 0.20 | 0.21 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 0.02 | -2.83% | 2.65% | 21.0% |
| 2 | -0.92 | -0.31 | -3.02% | 1.76% | 14.0% |
| 5 | -1.03 | -0.48 | -3.06% | 1.38% | 10.9% |
| 10 | -0.99 | -0.50 | -2.66% | 1.06% | 8.4% |
| 20 | -0.82 | -0.40 | -1.97% | 0.76% | 6.0% |
| 40 | -0.64 | -0.27 | -1.39% | 0.55% | 4.4% |
| 60 | -0.54 | -0.19 | -1.13% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.03 | -0.03 | -0.05 | -0.05 | -0.07 | -0.07 | -0.06 | -0.06 | -0.07 | -0.05 | -0.09 | -0.09 | -0.06 | -0.04 | -0.05 | -0.05 | -0.05 | -0.06 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.08 | -0.96 | -0.08 | -0.96 | -0.22 | -0.63 |
| 2013 | -0.03 | 1.16 | 0.17 | 1.16 | 0.17 | 1.07 | 0.64 |
| 2014 | -0.17 | -1.44 | -2.61 | -1.44 | -2.61 | -2.12 | -2.48 |
| 2015 | 0.01 | -0.50 | -1.46 | -0.50 | -1.46 | -0.50 | -0.86 |
| 2016 | -0.01 | 0.47 | -0.34 | 0.47 | -0.34 | -0.42 | -0.82 |
| 2017 | -0.06 | -0.58 | -1.47 | -0.58 | -1.47 | 1.41 | 1.00 |
| 2018 | 0.01 | -2.11 | -2.95 | -2.11 | -2.95 | -0.16 | -0.49 |
| 2019 | -0.19 | -0.33 | -1.17 | -0.33 | -1.17 | -0.34 | -0.69 |
| 2020 | 0.03 | 1.26 | 0.74 | 1.26 | 0.74 | -0.49 | -0.78 |
| 2021 | -0.08 | 1.02 | 0.32 | 1.02 | 0.32 | 0.33 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.02

- Top 1% of name-days: -1666% of the gross P&L (15% of the absolute contributions); top 10 names: 296%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.02% against 0.07%).
- Against the market: long side -0.86% a year (Sharpe -0.29), short side 0.96% (Sharpe 0.28; positive = its names lagged the market); long share -828%. Raw: long 6.98%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1386% | 0.98% | 0.47 | 0.24 |
| mid | -1063% | -0.75% | -0.32 | 0.31 |
| high | -223% | -0.16% | -0.08 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.176% | -249.3% | 520 |
| ARCT@2017-11-16 | ARCT | 0.146% | 206.6% | 92 |
| CMTL@2004-01-02 | CMTL | 0.136% | 193.6% | 1056 |
| ALLY@2014-04-10 | ALLY | 0.124% | 176.2% | 200 |
| SGMO@2004-01-02 | SGMO | -0.124% | -175.8% | 451 |
| CEMP@2012-02-03 | CEMP | -0.117% | -165.8% | 193 |
| CCXI@2012-02-08 | CCXI | 0.115% | 163.7% | 85 |
| AERI@2013-10-25 | AERI | 0.110% | 156.2% | 458 |
| MMR@2004-01-02 |  | -0.110% | -155.7% | 124 |
| AVII@2004-01-02 | SRPT | 0.103% | 145.8% | 884 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.02202 | -61.9% | 1.3641% | 193.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.01346 | 88.3% | -1.1889% | -168.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01243 | 87.0% | -1.0812% | -153.6% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.02001 | 51.7% | -1.0344% | -146.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00927 | 103.9% | 0.9628% | 136.8% |  |
| 2020-05-29 | ARVN@2018-09-27 | ARVN | -0.03083 | -25.8% | 0.7959% | 113.1% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.01197 | 57.0% | -0.6820% | -96.9% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.01242 | 54.5% | 0.6764% | 96.1% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | -0.01806 | 37.2% | -0.6725% | -95.5% |  |
| 2019-10-07 | AKCA@2017-07-14 | AKCA | -0.02095 | 31.3% | -0.6564% | -93.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.00 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **33,266**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
