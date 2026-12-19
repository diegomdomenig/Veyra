# r2_nw78_same_article_laggard__wide_g

Post-hoc: __wide gated (live names only, at least 10), neutralised to market and styles.

Family NW, catalogue idea NW78; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.52 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.54 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 35% / 0% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.24 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.15 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.38% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.76.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.31 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.05 | 0.16 |
| residual Sharpe after momentum and reversal | 0.52 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.35 |
| rank IC x 100 | -0.01 | -0.01 |
| IC t-stat | -0.24 | -0.27 |
| P&L t-stat, gross, unsmoothed | 0.15 | 0.47 |
| Sharpe, gross, best-net half-life | 0.55 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | -0.09 |
| best-net half-life | 40 | 60 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.60 | **0.52** | 0.05 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.05 | -0.03 | 0.05 | 0.15 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | 0.09 | -0.03 | 0.02 | 0.07 | 0.13 | -0.01 | 0.05 | -0.04 | -0.08 | -0.04 | -0.09 | -0.00 | 0.07 | 0.03 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.45 | 0.05 | -11.97% | 12.14% | 96.4% |
| 2 | -0.57 | 0.38 | -3.27% | 5.23% | 41.5% |
| 5 | -0.26 | 0.48 | -1.08% | 2.80% | 22.2% |
| 10 | -0.03 | 0.57 | -0.09% | 1.69% | 13.4% |
| 20 | 0.12 | 0.60 | 0.31% | 1.04% | 8.3% |
| 40 | 0.15 | 0.55 | 0.35% | 0.70% | 5.5% |
| 60 | 0.13 | 0.50 | 0.28% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.10 | 0.04 | 0.08 | -0.00 | -0.02 | 0.03 | -0.06 | 0.03 | 0.07 | 0.04 | 0.00 | -0.04 | 0.00 | 0.00 | -0.04 | -0.09 | -0.08 | -0.08 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.40 | -0.22 | 0.33 | -1.36 | 0.48 | -0.05 |
| 2013 | -0.01 | 0.65 | -0.07 | 0.50 | -1.54 | 0.54 | -0.05 |
| 2014 | -0.11 | 0.02 | -0.94 | -1.91 | -4.34 | 0.28 | -0.49 |
| 2015 | -0.20 | 1.89 | 1.27 | -1.42 | -3.08 | 1.06 | 0.55 |
| 2016 | -0.01 | 0.21 | -0.27 | -0.38 | -1.89 | 0.02 | -0.39 |
| 2017 | -0.01 | -0.58 | -1.12 | 0.12 | -1.80 | -0.25 | -0.68 |
| 2018 | -0.24 | 1.04 | 0.62 | -0.11 | -1.33 | 0.94 | 0.54 |
| 2019 | 0.08 | 1.13 | 0.73 | 1.63 | 0.16 | 1.18 | 0.81 |
| 2020 | 0.10 | 0.92 | 0.60 | 0.51 | -0.45 | 1.17 | 0.88 |
| 2021 | 0.16 | 0.24 | -0.21 | 0.57 | -0.83 | 0.06 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.60

- Top 1% of name-days: 43% of the gross P&L (35% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.41% against 1.60%).
- Against the market: long side 0.88% a year (Sharpe 0.32), short side 0.74% (Sharpe 0.28; positive = its names lagged the market); long share 54%. Raw: long 8.74%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.22% | 0.28 | 0.09 |
| mid | 20% | 0.32% | 0.27 | 0.18 |
| high | 66% | 1.06% | 0.45 | 0.73 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BA@2004-01-02 | BA | -0.266% | -16.6% | 2517 |
| LYFT@2019-03-29 | LYFT | 0.257% | 16.0% | 441 |
| NVAX@2004-01-02 | NVAX | 0.195% | 12.2% | 955 |
| FD@2004-01-02 | M | -0.163% | -10.2% | 2496 |
| ZM@2019-04-18 | ZM | -0.146% | -9.1% | 436 |
| MGG@2004-01-02 | MGM | 0.129% | 8.0% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.127% | -7.9% | 1536 |
| TSRO@2012-06-28 |  | 0.126% | 7.9% | 531 |
| TSLA@2010-06-29 | TSLA | 0.116% | 7.3% | 2487 |
| AMD@2004-01-02 | AMD | -0.114% | -7.1% | 1493 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | LYFT@2019-03-29 | LYFT | 0.07371 | 17.0% | 1.2498% | 7.8% |  |
| 2020-03-19 | ARMK@2013-12-12 | ARMK | -0.02098 | 41.2% | -0.8641% | -5.4% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.01140 | 72.7% | 0.8282% | 5.2% |  |
| 2020-03-18 | CCL@2004-01-02 | CCL | -0.03039 | -26.8% | 0.8153% | 5.1% |  |
| 2020-03-16 | BA@2004-01-02 | BA | 0.03182 | -23.8% | -0.7588% | -4.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00787 | 92.6% | -0.7286% | -4.5% |  |
| 2019-10-24 | TWTR@2013-11-07 | TWTR | 0.03282 | -20.8% | -0.6830% | -4.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00979 | 68.6% | 0.6717% | 4.2% |  |
| 2020-03-12 | CCL@2004-01-02 | CCL | -0.02057 | -31.2% | 0.6411% | 4.0% |  |
| 2020-03-11 | BA@2004-01-02 | BA | 0.03482 | -18.2% | -0.6320% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: 323% of the gross P&L (16% of the absolute contributions); top 10 names: 209%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.22% against 0.39%).
- Against the market: long side -2.56% a year (Sharpe -0.38), short side 2.86% (Sharpe 0.44; positive = its names lagged the market); long share -874%. Raw: long 2.97%, short -2.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -136% | -0.53% | -0.27 | 0.06 |
| mid | 132% | 0.51% | 0.15 | 0.11 |
| high | 104% | 0.40% | 0.05 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -1.085% | -280.3% | 701 |
| ARMK@2013-12-12 | ARMK | 0.812% | 209.9% | 17 |
| LCC@2005-09-27 | AAL | 0.687% | 177.5% | 286 |
| BA@2004-01-02 | BA | -0.545% | -140.7% | 457 |
| NFLX@2004-01-02 | NFLX | 0.491% | 126.8% | 672 |
| AMZN@2004-01-02 | AMZN | 0.463% | 119.5% | 1160 |
| GM@2010-11-18 | GM | -0.403% | -104.1% | 598 |
| QCOM@2004-01-02 | QCOM | 0.385% | 99.6% | 271 |
| FB@2012-05-18 | FB | 0.371% | 96.0% | 791 |
| AMD@2004-01-02 | AMD | -0.368% | -95.2% | 201 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | ARMK@2013-12-12 | ARMK | -0.25390 | -28.5% | 7.2363% | 187.2% |  |
| 2020-03-12 | CCL@2004-01-02 | CCL | -0.15885 | -31.2% | 4.9517% | 128.1% |  |
| 2020-03-12 | NCLH@2013-01-18 | NCLH | 0.10166 | -35.8% | -3.6391% | -94.1% |  |
| 2020-03-12 | DALw@2007-04-26 | DAL | 0.16408 | -21.0% | -3.4455% | -89.1% |  |
| 2020-03-13 | CCL@2004-01-02 | CCL | -0.19665 | 17.4% | -3.4285% | -88.7% |  |
| 2021-02-04 | GME@2004-01-02 | GME | 0.07681 | -42.1% | -3.2341% | -83.7% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.07571 | 35.8% | 2.7108% | 70.1% |  |
| 2018-05-09 | DOV@2004-01-02 | DOV | -0.14259 | -18.0% | 2.5631% | 66.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01863 | 134.8% | 2.5121% | 65.0% |  |
| 2020-03-13 | NCLH@2013-01-18 | NCLH | 0.15046 | 15.0% | 2.2608% | 58.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.03 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **86,837**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
