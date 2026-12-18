# r2_fc12_expected_sue_next__lag4_w3

The lag-four term alone, -sue[3] (clipped +-3), on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 3.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.83 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.84 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 24% / 9% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 2.40 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0058 / 2.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.07 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -1.55 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 13.0% |
| cost-model cost a year | 5.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 1.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 38% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.94 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.68 | 0.47 |
| residual Sharpe after momentum and reversal | 0.83 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.92 |
| rank IC x 100 | 0.19 | 0.18 |
| IC t-stat | 2.40 | 2.25 |
| P&L t-stat, gross, unsmoothed | 2.07 | 1.44 |
| Sharpe, gross, best-net half-life | 0.85 | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.25 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.85 | **0.83** | 0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.68 | 0.68 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.03 | 0.01 | -0.01 | 0.00 | -0.01 | 0.04 | -0.03 | -0.05 | 0.06 | 0.01 | 0.01 | -0.05 | 0.02 | -0.01 | 0.02 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.68 | -1.39% | 3.86% | 30.6% |
| 2 | -0.01 | 0.70 | -0.03% | 2.16% | 17.2% |
| 5 | 0.13 | 0.85 | 0.31% | 1.64% | 13.0% |
| 10 | -0.18 | 0.65 | -0.36% | 1.50% | 11.9% |
| 20 | -0.36 | 0.24 | -0.62% | 0.80% | 6.3% |
| 40 | -0.83 | -0.40 | -1.31% | 0.42% | 3.3% |
| 60 | -0.82 | -0.42 | -1.31% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.03 | 0.15 | 0.11 | 0.02 | -0.00 | -0.03 | -0.11 | 0.02 | 0.00 | -0.09 | -0.03 | 0.06 | 0.07 | -0.01 | 0.01 | 0.01 | -0.11 | -0.08 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 2.00 | 1.44 | 1.40 | 0.61 | 2.00 | 1.44 |
| 2013 | -0.16 | 1.75 | 0.75 | 0.11 | -1.04 | 1.75 | 0.75 |
| 2014 | -0.24 | -0.32 | -1.19 | -1.48 | -2.41 | -0.32 | -1.19 |
| 2015 | 0.24 | 1.87 | 0.89 | 0.77 | -0.35 | 1.87 | 0.89 |
| 2016 | 0.24 | 3.46 | 2.54 | 0.76 | -0.31 | 3.46 | 2.54 |
| 2017 | 0.63 | 2.21 | 1.16 | 2.01 | 0.70 | 2.21 | 1.16 |
| 2018 | -0.04 | -0.17 | -1.11 | 0.10 | -1.05 | -0.17 | -1.11 |
| 2019 | 0.34 | 0.95 | 0.49 | 1.59 | 0.40 | 0.95 | 0.49 |
| 2020 | 0.25 | -0.67 | -1.26 | 0.76 | -0.25 | -0.67 | -1.26 |
| 2021 | 0.52 | -0.68 | -1.52 | 1.63 | 0.75 | -0.68 | -1.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.85

- Top 1% of name-days: 88% of the gross P&L (24% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.03% against 2.10%).
- Against the market: long side 0.77% a year (Sharpe 0.36), short side 1.33% (Sharpe 0.59; positive = its names lagged the market); long share 37%. Raw: long 4.72%, short -2.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.21% | 0.73 | 0.18 |
| mid | 14% | 0.30% | 0.22 | 0.19 |
| high | 28% | 0.58% | 0.41 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.188% | 9.0% | 22 |
| DLTH@2015-11-20 | DLTH | 0.149% | 7.1% | 22 |
| YEXT@2017-04-13 | YEXT | -0.148% | -7.1% | 72 |
| DOMO@2018-06-29 | DOMO | -0.145% | -6.9% | 11 |
| HQY@2014-07-31 | HQY | -0.144% | -6.9% | 33 |
| GCO@2004-01-02 | GCO | -0.143% | -6.8% | 146 |
| SIG@2004-11-16 | SIG | 0.134% | 6.4% | 202 |
| CMA@2004-01-02 | CMA | 0.103% | 4.9% | 1350 |
| CREE@2004-01-02 | WOLF | 0.096% | 4.6% | 1064 |
| PDCO@2004-01-02 | PDCO | 0.091% | 4.3% | 344 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-10 | CONN@2004-01-02 | CONN | -0.04403 | -33.4% | 1.4712% | 7.0% |  |
| 2019-12-05 | DLTH@2015-11-20 | DLTH | 0.05493 | 24.6% | 1.3505% | 6.5% |  |
| 2019-12-06 | GCO@2004-01-02 | GCO | -0.04048 | 32.3% | -1.3062% | -6.2% |  |
| 2019-12-11 | GME@2004-01-02 | GME | 0.06438 | -15.1% | -0.9691% | -4.6% |  |
| 2019-12-06 | YEXT@2017-04-13 | YEXT | 0.05818 | -14.1% | -0.8201% | -3.9% |  |
| 2020-12-02 | PDCO@2004-01-02 | PDCO | 0.05260 | 15.3% | 0.8052% | 3.8% |  |
| 2019-12-06 | FIZ@2004-01-02 | FIZZ | -0.05787 | 12.1% | -0.6982% | -3.3% |  |
| 2019-12-17 | GME@2004-01-02 | GME | 0.06280 | 10.2% | 0.6394% | 3.1% |  |
| 2014-01-16 | AVII@2004-01-02 | SRPT | -0.01493 | 40.1% | -0.5992% | -2.9% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | -0.02846 | 20.8% | -0.5930% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 17% of the gross P&L (20% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 2.70% against 2.56%).
- Against the market: long side -0.38% a year (Sharpe -0.11), short side 2.92% (Sharpe 0.85; positive = its names lagged the market); long share -15%. Raw: long 3.15%, short -0.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 1.82% | 0.67 | 0.12 |
| mid | -9% | -0.22% | -0.09 | 0.12 |
| high | 37% | 0.95% | 0.45 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -0.276% | -10.8% | 25 |
| ASPS@2009-08-10 | ASPS | -0.227% | -8.9% | 153 |
| AVII@2004-01-02 | SRPT | -0.213% | -8.3% | 124 |
| FOSL@2004-01-02 | FOSL | -0.183% | -7.2% | 121 |
| TDSC@2004-01-02 | DDD | -0.177% | -6.9% | 162 |
| NMBL@2013-12-13 | NMBL | 0.176% | 6.9% | 7 |
| GEB@2004-01-02 | INO | -0.170% | -6.6% | 54 |
| MRVL@2004-01-02 | MRVL | 0.169% | 6.6% | 62 |
| CUTR@2004-03-31 | CUTR | 0.167% | 6.5% | 74 |
| ALOG@2004-01-02 | ALOG | -0.164% | -6.4% | 11 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.05975 | 47.2% | -2.8213% | -11.0% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.03811 | 46.3% | 1.7638% | 6.9% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.02574 | -64.0% | -1.6477% | -6.5% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.03839 | 40.0% | -1.5350% | -6.0% |  |
| 2014-03-07 | NLNK@2011-11-11 | NLNK | 0.08102 | -16.2% | -1.3128% | -5.1% |  |
| 2015-08-11 | ENV@2010-07-29 | ENV | -0.03461 | -35.0% | 1.2118% | 4.7% |  |
| 2016-05-11 | FOSL@2004-01-02 | FOSL | 0.04082 | -29.1% | -1.1871% | -4.6% |  |
| 2016-03-01 | ASPS@2009-08-10 | ASPS | 0.04148 | -28.4% | -1.1780% | -4.6% |  |
| 2021-05-12 | LITE@2015-08-04 | LITE | -0.06680 | -16.9% | 1.1304% | 4.4% |  |
| 2018-05-24 | UVV@2004-01-02 | UVV | 0.03774 | 29.7% | 1.1218% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.23 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **62,792**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
