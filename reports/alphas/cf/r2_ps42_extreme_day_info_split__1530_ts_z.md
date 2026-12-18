# r2_ps42_extreme_day_info_split__1530_ts_z

__1530_ts with the winsorised z transform.

Family PS, catalogue idea PS42; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.23** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.25 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.42 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 23% / 34% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0096 / -1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | 1.38% |
| daily turnover | 12.0% |
| cost-model cost a year | 5.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.54% / 0.60% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 1.03 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.64 | 0.95 |
| residual Sharpe after momentum and reversal | 1.25 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 1.42 | 1.15 |
| rank IC x 100 | -0.09 | 0.08 |
| IC t-stat | -0.52 | 0.35 |
| P&L t-stat, gross, unsmoothed | 0.92 | 1.32 |
| Sharpe, gross, best-net half-life | 1.23 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.50 |
| best-net half-life | 10 | 20 |
| style R² | 0.19 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.23 | **1.25** | 0.15 | -0.06 | 0.11 |
| unsmoothed (h0) | 0.64 | 0.61 | 0.12 | 0.27 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.12 | -0.02 | 0.06 | -0.07 | -0.05 | 0.30 | 0.25 | 0.01 | 0.02 | -0.15 | -0.06 | 0.01 | 0.01 | 0.06 | 0.19 | 0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.64 | -7.15% | 14.43% | 114.5% |
| 2 | -0.44 | 0.54 | -2.68% | 5.74% | 45.6% |
| 5 | 0.40 | 1.22 | 1.44% | 2.70% | 21.4% |
| 10 | 0.54 | 1.23 | 1.38% | 1.51% | 12.0% |
| 20 | 0.45 | 1.02 | 0.93% | 0.95% | 7.5% |
| 40 | 0.00 | 0.49 | 0.00% | 0.67% | 5.3% |
| 60 | -0.37 | 0.10 | -0.66% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | 0.29 | 0.02 | 0.07 | 0.17 | 0.18 | 0.25 | 0.16 | 0.12 | 0.03 | 0.09 | 0.01 | 0.09 | -0.11 | 0.07 | 0.03 | -0.28 | -0.05 | -0.09 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.28 | 1.74 | 1.04 | 0.48 | -1.14 | 1.74 | 1.04 |
| 2023 | -0.44 | 0.75 | 0.07 | 0.77 | -0.32 | 0.75 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.23

- Top 1% of name-days: 61% of the gross P&L (23% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 1.42 (return a year 3.38% against 3.14%).
- Against the market: long side 2.54% a year (Sharpe 1.52), short side 0.60% (Sharpe 0.27; positive = its names lagged the market); long share 81%. Raw: long 3.47%, short -0.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 1.65% | 1.10 | 0.35 |
| mid | 26% | 0.83% | 0.54 | 0.34 |
| high | 21% | 0.67% | 0.50 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | -0.491% | -15.6% | 439 |
| BLI@2004-01-02 | BIG | 0.271% | 8.6% | 461 |
| CVI@2007-10-23 | CVI | 0.269% | 8.6% | 501 |
| APLS@2017-11-09 | APLS | 0.231% | 7.4% | 501 |
| BBIO@2019-06-27 | BBIO | 0.222% | 7.1% | 501 |
| KOD@2018-10-04 | KOD | 0.201% | 6.4% | 40 |
| SSP@2004-01-02 | SSP | 0.187% | 6.0% | 501 |
| HMST@2012-02-10 | HMST | 0.184% | 5.8% | 461 |
| EVA@2015-04-29 | EVA | -0.175% | -5.6% | 125 |
| MORF@2019-06-27 | MORF | 0.166% | 5.3% | 68 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00480 | 198.9% | -0.9541% | -15.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00227 | 124.8% | -0.2833% | -4.5% |  |
| 2023-09-25 | MORF@2019-06-27 | MORF | -0.00749 | -36.9% | 0.2767% | 4.4% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | 0.00439 | -62.6% | -0.2747% | -4.4% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | -0.00534 | -47.1% | 0.2515% | 4.0% |  |
| 2023-08-28 | HE@2004-01-02 | HE | -0.00537 | 44.6% | -0.2396% | -3.8% |  |
| 2022-07-13 | ATRA@2014-10-16 | ATRA | -0.00430 | -55.1% | 0.2366% | 3.8% |  |
| 2023-06-06 | BLI@2004-01-02 | BIG | 0.00810 | 26.8% | 0.2169% | 3.5% |  |
| 2023-07-18 | APLS@2017-11-09 | APLS | -0.00884 | -23.8% | 0.2101% | 3.4% |  |
| 2023-10-04 | NUVL@2021-07-29 | NUVL | -0.00587 | 35.6% | -0.2087% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: 185% of the gross P&L (17% of the absolute contributions); top 10 names: 143%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 6.08% against 7.47%).
- Against the market: long side 8.58% a year (Sharpe 1.23), short side -1.10% (Sharpe -0.11; positive = its names lagged the market); long share 115%. Raw: long 13.88%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -1.87% | -0.29 | 0.29 |
| mid | 67% | 5.02% | 0.62 | 0.25 |
| high | 58% | 4.31% | 0.78 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MORF@2019-06-27 | MORF | 4.262% | 57.1% | 2 |
| APLS@2017-11-09 | APLS | 1.523% | 20.4% | 10 |
| FCBP@2004-01-02 | PACW | 1.411% | 18.9% | 34 |
| SNAP@2017-03-02 | SNAP | -1.283% | -17.2% | 9 |
| PLAB@2004-01-02 | PLAB | 1.270% | 17.0% | 12 |
| TLRY@2018-07-19 | TLRY | 1.258% | 16.8% | 2 |
| AEHR@2004-01-02 | AEHR | 1.182% | 15.8% | 7 |
| HRMY@2020-08-19 | HRMY | -1.155% | -15.5% | 8 |
| HE@2004-01-02 | HE | 1.102% | 14.7% | 17 |
| DCT@2020-08-14 | DCT | 1.081% | 14.5% | 22 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-25 | MORF@2019-06-27 | MORF | -0.19960 | -36.9% | 7.3681% | 49.6% |  |
| 2023-07-18 | APLS@2017-11-09 | APLS | -0.11391 | -23.8% | 2.7055% | 18.2% |  |
| 2023-03-10 | FCBP@2004-01-02 | PACW | -0.06642 | -37.9% | 2.5177% | 17.0% |  |
| 2022-03-25 | TLRY@2018-07-19 | TLRY | 0.10931 | 22.8% | 2.4937% | 16.8% |  |
| 2023-01-09 | FATE@2013-10-01 | FATE | -0.08921 | 24.3% | -2.1672% | -14.6% |  |
| 2023-11-30 | BMEA@2021-04-16 | BMEA | 0.11738 | 18.2% | 2.1359% | 14.4% |  |
| 2023-08-15 | HE@2004-01-02 | HE | -0.06864 | -31.1% | 2.1334% | 14.4% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.03392 | -55.0% | 1.8658% | 12.6% |  |
| 2022-12-08 | RXDX@2021-03-12 | RXDX | 0.08170 | 22.3% | 1.8258% | 12.3% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | 0.03644 | 46.5% | 1.6943% | 11.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.52 | -0.16 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **2,780**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
