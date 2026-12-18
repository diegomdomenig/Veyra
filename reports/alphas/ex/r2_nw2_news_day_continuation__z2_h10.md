# r2_nw2_news_day_continuation__z2_h10

As main with |z[k]| >= 2, decayed over 10 sessions.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.13 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2708% / 15% / -367% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.05 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -1.32% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / -0.36% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.31.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | -0.09 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | -0.01 | -0.09 |
| residual Sharpe after momentum and reversal | 0.13 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | -0.02 |
| rank IC x 100 | -0.05 | 0.06 |
| IC t-stat | -1.05 | 1.05 |
| P&L t-stat, gross, unsmoothed | -0.04 | -0.26 |
| Sharpe, gross, best-net half-life | -0.17 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.48 |
| best-net half-life | 60 | 2 |
| style R² | 0.10 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.01 | **0.13** | 0.08 | -0.52 | 0.04 |
| unsmoothed (h0) | -0.01 | 0.13 | 0.08 | -0.52 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.12 | -0.01 | 0.08 | -0.01 | -0.02 | 0.26 | 0.07 | 0.07 | 0.08 | -0.10 | -0.13 | -0.08 | -0.07 | 0.08 | 0.10 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.01 | -6.65% | 6.32% | 50.1% |
| 2 | -0.49 | -0.04 | -3.85% | 3.33% | 26.4% |
| 5 | -0.58 | -0.20 | -3.60% | 2.10% | 16.6% |
| 10 | -0.74 | -0.40 | -3.57% | 1.37% | 10.9% |
| 20 | -0.64 | -0.35 | -2.58% | 0.90% | 7.1% |
| 40 | -0.51 | -0.25 | -1.70% | 0.62% | 4.9% |
| 60 | -0.43 | -0.17 | -1.32% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.02 | -0.06 | -0.09 | -0.06 | -0.04 | -0.08 | -0.06 | -0.01 | -0.04 | -0.02 | -0.03 | -0.05 | -0.08 | -0.04 | -0.02 | -0.04 | -0.04 | -0.05 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | -0.28 | -1.07 | -0.28 | -1.07 | -0.18 | -0.47 |
| 2013 | 0.00 | 1.06 | 0.03 | 1.06 | 0.03 | 0.54 | 0.21 |
| 2014 | -0.24 | -1.13 | -2.11 | -1.13 | -2.11 | -1.14 | -1.36 |
| 2015 | -0.15 | -1.37 | -2.22 | -1.37 | -2.22 | 0.06 | -0.22 |
| 2016 | -0.18 | -0.81 | -1.37 | -0.81 | -1.37 | -1.58 | -1.88 |
| 2017 | 0.02 | 1.68 | 1.10 | 1.68 | 1.10 | 1.92 | 1.66 |
| 2018 | -0.21 | -0.97 | -1.70 | -0.97 | -1.70 | 0.80 | 0.55 |
| 2019 | -0.03 | 0.32 | -0.38 | 0.32 | -0.38 | -0.44 | -0.65 |
| 2020 | 0.33 | 1.43 | 1.03 | 1.43 | 1.03 | -1.45 | -1.69 |
| 2021 | -0.05 | -0.28 | -0.78 | -0.28 | -0.78 | 0.23 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.01

- Top 1% of name-days: 2708% of the gross P&L (15% of the absolute contributions); top 10 names: -367%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.95% against -0.12%).
- Against the market: long side -2.86% a year (Sharpe -0.38), short side 2.74% (Sharpe 0.36; positive = its names lagged the market); long share 2417%. Raw: long 1.92%, short -2.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2246% | 2.60% | 0.46 | 0.23 |
| mid | 502% | -0.58% | -0.09 | 0.29 |
| high | 1844% | -2.13% | -0.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.603% | -521.5% | 152 |
| INSY@2013-05-02 | INSY | 0.579% | -500.4% | 103 |
| KPTI@2013-11-06 | KPTI | 0.550% | -475.4% | 104 |
| VVUS@2004-01-02 | VVUS | -0.496% | 429.0% | 56 |
| NKTR@2004-01-02 | NKTR | 0.483% | -417.9% | 133 |
| HRTX@2014-01-23 | HRTX | -0.449% | 388.2% | 138 |
| PRVB@2018-07-24 | PRVB | -0.428% | 369.9% | 45 |
| AVII@2004-01-02 | SRPT | -0.414% | 357.8% | 234 |
| PTIE@2004-01-02 | SAVA | -0.403% | 348.4% | 33 |
| RETA@2016-05-26 | RETA | 0.399% | -345.2% | 43 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.06022 | 77.5% | -4.6689% | 404.1% |  |
| 2016-02-26 | PTCT@2013-06-20 | PTCT | -0.15306 | -29.4% | 4.5026% | -389.7% |  |
| 2020-02-10 | ENR@2004-01-02 | EPC | 0.12818 | 27.5% | 3.5283% | -305.4% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.11774 | -28.7% | -3.3845% | 292.9% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | 0.08398 | -39.7% | -3.3315% | 288.4% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.04402 | 73.9% | -3.2512% | 281.4% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.09871 | -32.3% | 3.1928% | -276.4% |  |
| 2017-05-24 | PBYI@2012-10-19 | PBYI | 0.10517 | 29.7% | 3.1207% | -270.1% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.06659 | 45.5% | 3.0325% | -262.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.03480 | 87.0% | -3.0273% | 262.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.08 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **24,376**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
