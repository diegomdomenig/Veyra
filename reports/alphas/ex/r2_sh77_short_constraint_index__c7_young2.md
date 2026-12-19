# r2_sh77_short_constraint_index__c7_young2

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; young flag under 504 sessions since the first bar alone (the universe admits few names under 252; rank: two groups).

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.10 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.06 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 940% / 32% / 294% |
| rank IC (1 session ahead), mean | -0.0052 |
| IC information ratio, annualised | -0.80 |
| IC t-stat (Newey-West, 10 lags) | -2.63 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0052 / -2.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.47 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.20% / -0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | -0.02 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.16 | -0.06 |
| residual Sharpe after momentum and reversal | 0.10 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | 0.07 |
| rank IC x 100 | -0.52 | 0.02 |
| IC t-stat | -2.63 | 0.11 |
| P&L t-stat, gross, unsmoothed | -0.47 | -0.16 |
| Sharpe, gross, best-net half-life | -0.10 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.13 |
| best-net half-life | 10 | 10 |
| style R² | 0.30 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.10 | **0.10** | -0.26 | -0.09 | 0.11 |
| unsmoothed (h0) | -0.16 | 0.02 | -0.25 | -0.08 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | -0.33 | -0.02 | 0.09 | -0.26 | -0.33 | 0.10 | -0.31 | 0.11 | 0.19 | 0.24 | 0.27 | 0.26 | -0.26 | 0.30 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.16 | -1.40% | 0.54% | 4.3% |
| 2 | -0.33 | -0.14 | -1.22% | 0.46% | 3.6% |
| 5 | -0.30 | -0.12 | -1.11% | 0.43% | 3.4% |
| 10 | -0.29 | -0.10 | -1.04% | 0.41% | 3.3% |
| 20 | -0.29 | -0.11 | -1.04% | 0.40% | 3.2% |
| 40 | -0.31 | -0.12 | -1.06% | 0.39% | 3.1% |
| 60 | -0.30 | -0.12 | -1.04% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.52 | -0.52 | -0.52 | -0.51 | -0.51 | -0.51 | -0.51 | -0.50 | -0.49 | -0.52 | -0.52 | -0.53 | -0.52 | -0.53 | -0.53 | -0.54 | -0.54 | -0.55 | -0.56 | -0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.05 | 1.90 | 1.66 | 1.82 | 1.53 | 1.90 | 1.66 |
| 2013 | -0.84 | -2.20 | -2.42 | -2.00 | -2.27 | -2.20 | -2.42 |
| 2014 | -1.12 | -1.63 | -1.78 | -1.59 | -1.77 | -1.63 | -1.78 |
| 2015 | -1.11 | 0.51 | 0.33 | 0.56 | 0.34 | 0.51 | 0.33 |
| 2016 | -0.27 | 1.86 | 1.66 | 1.77 | 1.53 | 1.86 | 1.66 |
| 2017 | -0.01 | -1.61 | -1.85 | -2.25 | -2.53 | -1.61 | -1.85 |
| 2018 | 0.23 | 1.16 | 0.94 | 1.27 | 1.01 | 1.16 | 0.94 |
| 2019 | 0.22 | -0.54 | -0.75 | -0.46 | -0.71 | -0.54 | -0.75 |
| 2020 | 0.18 | -1.53 | -1.68 | -1.80 | -1.97 | -1.53 | -1.68 |
| 2021 | -1.48 | 1.37 | 1.23 | 1.35 | 1.18 | 1.37 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.10

- Top 1% of name-days: 940% of the gross P&L (32% of the absolute contributions); top 10 names: 294%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.19% against -0.38%).
- Against the market: long side -0.20% a year (Sharpe -0.08), short side -0.19% (Sharpe -0.04; positive = its names lagged the market); long share 51%. Raw: long 7.67%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -153% | 0.58% | 0.30 | 0.33 |
| mid | 192% | -0.73% | -0.30 | 0.39 |
| high | 61% | -0.23% | -0.14 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.209% | 55.0% | 2014 |
| PBYI@2012-10-19 | PBYI | -0.179% | 47.1% | 1951 |
| TRWH@2019-03-29 | BALY | -0.140% | 36.7% | 442 |
| MRNA@2018-12-07 | MRNA | -0.139% | 36.6% | 525 |
| CCw@2015-06-19 | CC | -0.120% | 31.5% | 1385 |
| PINS@2019-04-18 | PINS | -0.119% | 31.2% | 442 |
| RCPT@2013-05-09 |  | -0.112% | 29.4% | 337 |
| ALLK@2018-07-19 | ALLK | -0.106% | 27.8% | 610 |
| MAXR@2017-10-10 | MAXR | 0.105% | -27.6% | 756 |
| INMD@2019-08-08 | INMD | -0.101% | 26.7% | 293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00669 | 295.4% | -1.9764% | 52.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00678 | 281.1% | -1.9069% | 50.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00687 | 110.5% | -0.7594% | 20.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00697 | 85.8% | -0.5984% | 15.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00782 | 74.3% | -0.5815% | 15.3% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00628 | -91.8% | 0.5767% | -15.2% | yes |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00689 | 79.9% | -0.5511% | 14.5% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | -0.00887 | -55.7% | 0.4944% | -13.0% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.01037 | 45.9% | -0.4761% | 12.5% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00684 | 61.6% | -0.4215% | 11.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 711% of the gross P&L (34% of the absolute contributions); top 10 names: 195%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.34% against -0.60%).
- Against the market: long side -0.16% a year (Sharpe -0.07), short side -0.44% (Sharpe -0.09; positive = its names lagged the market); long share 27%. Raw: long 7.72%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -44% | 0.26% | 0.14 | 0.33 |
| mid | 94% | -0.56% | -0.22 | 0.40 |
| high | 50% | -0.30% | -0.18 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.212% | 35.3% | 2013 |
| PBYI@2012-10-19 | PBYI | -0.185% | 30.8% | 1951 |
| MRNA@2018-12-07 | MRNA | -0.162% | 27.0% | 525 |
| TRWH@2019-03-29 | BALY | -0.154% | 25.6% | 442 |
| PINS@2019-04-18 | PINS | -0.132% | 21.9% | 442 |
| MAXR@2017-10-10 | MAXR | 0.129% | -21.5% | 756 |
| CCw@2015-06-19 | CC | -0.122% | 20.3% | 1385 |
| RCPT@2013-05-09 |  | -0.114% | 18.9% | 336 |
| YELP@2012-03-02 | YELP | -0.111% | 18.5% | 2226 |
| ALLK@2018-07-19 | ALLK | -0.111% | 18.4% | 610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00687 | 295.4% | -2.0305% | 33.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00710 | 281.1% | -1.9969% | 33.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00711 | 110.5% | -0.7855% | 13.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00746 | 85.8% | -0.6402% | 10.7% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00689 | -91.8% | 0.6325% | -10.5% | yes |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00790 | 74.3% | -0.5875% | 9.8% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00707 | 79.9% | -0.5649% | 9.4% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.01108 | 45.9% | -0.5085% | 8.5% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00714 | 61.6% | -0.4401% | 7.3% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.00901 | -46.8% | 0.4219% | -7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.70 | -0.46 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **77,044**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
