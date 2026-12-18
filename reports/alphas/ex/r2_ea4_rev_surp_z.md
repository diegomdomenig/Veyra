# r2_ea4_rev_surp_z

EA4: revenue surprise (actual over consensus revenue - 1, clipped at +-0.5) scaled by the std of the firm's previous 8 revenue surprises (at least 4; else the median scale of the trailing 252 sessions), clipped at +-6, from the release's known session; linear decay over 42 sessions (variant a).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.23 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -119% / 14% / 12% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 4.26 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0045 / 4.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.17 |
| residual Sharpe after momentum and reversal | 0.23 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.49 |
| rank IC x 100 | 0.35 | 0.38 |
| IC t-stat | 4.26 | 4.38 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.51 |
| Sharpe, gross, best-net half-life | 0.45 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.23** | 0.37 | 0.01 | 0.54 |
| unsmoothed (h0) | 0.15 | -0.05 | 0.25 | -0.02 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.17 | 0.04 | -0.06 | 0.07 | 0.67 | -0.03 | 0.42 | 0.11 | -0.38 | -0.34 | -0.27 | -0.26 | 0.41 | 0.59 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | 0.15 | -1.75% | 1.80% | 14.3% |
| 2 | -0.62 | 0.15 | -1.15% | 1.19% | 9.5% |
| 5 | -0.32 | 0.27 | -0.57% | 0.83% | 6.6% |
| 10 | -0.11 | 0.33 | -0.21% | 0.59% | 4.7% |
| 20 | 0.01 | 0.36 | 0.02% | 0.46% | 3.6% |
| 40 | 0.13 | 0.41 | 0.28% | 0.38% | 3.0% |
| 60 | 0.18 | 0.45 | 0.41% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.37 | 0.34 | 0.33 | 0.34 | 0.37 | 0.38 | 0.39 | 0.38 | 0.39 | 0.39 | 0.38 | 0.36 | 0.36 | 0.32 | 0.32 | 0.31 | 0.33 | 0.34 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.47 | -0.54 | -0.80 | -0.53 | -1.16 | -0.54 | -0.80 |
| 2013 | 0.27 | 1.01 | 0.50 | 1.65 | 0.07 | 1.01 | 0.50 |
| 2014 | 0.23 | 1.98 | 1.53 | 2.21 | 0.32 | 1.98 | 1.53 |
| 2015 | 0.61 | 1.68 | 1.40 | 0.66 | -0.44 | 1.68 | 1.40 |
| 2016 | 0.06 | -2.73 | -3.01 | -2.49 | -3.74 | -2.73 | -3.01 |
| 2017 | 0.47 | 1.96 | 1.65 | 0.29 | -1.07 | 1.96 | 1.65 |
| 2018 | 0.48 | 1.63 | 1.33 | -0.05 | -1.40 | 1.63 | 1.33 |
| 2019 | 0.43 | -0.58 | -0.85 | -0.09 | -1.14 | -0.58 | -0.85 |
| 2020 | 0.56 | 0.66 | 0.48 | 0.91 | 0.19 | 0.66 | 0.48 |
| 2021 | 0.54 | 0.69 | 0.45 | -0.28 | -1.31 | 0.69 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: -119% of the gross P&L (14% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.17% against 1.00%).
- Against the market: long side 0.97% a year (Sharpe 0.73), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 98%. Raw: long 8.64%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.09% | 0.09 | 0.31 |
| mid | 72% | 0.72% | 0.64 | 0.32 |
| high | 19% | 0.19% | 0.18 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.115% | 11.5% | 2409 |
| GME@2004-01-02 | GME | -0.082% | -8.2% | 2127 |
| SHOP@2015-05-21 | SHOP | 0.051% | 5.1% | 1407 |
| AVII@2004-01-02 | SRPT | -0.049% | -4.9% | 2328 |
| TITN@2007-12-06 | TITN | 0.047% | 4.7% | 1043 |
| OCZ@2010-04-23 | OCZ | -0.044% | -4.4% | 57 |
| BLNK@2018-02-14 | BLNK | -0.042% | -4.2% | 336 |
| STMP@2004-01-02 |  | 0.042% | 4.2% | 2332 |
| TASR@2004-01-02 | AXON | 0.040% | 4.0% | 2232 |
| DXCM@2005-04-14 | DXCM | 0.040% | 3.9% | 2366 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.11548 | 4.6% | 0.5311% | 5.3% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.08090 | 5.6% | 0.4509% | 4.5% |  |
| 2012-06-07 | UNFI@2004-01-02 | UNFI | 0.13277 | -3.2% | -0.4289% | -4.3% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05001 | 7.3% | 0.3657% | 3.7% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.01367 | 23.0% | -0.3148% | -3.1% |  |
| 2012-06-29 | TITN@2007-12-06 | TITN | 0.04913 | 6.4% | 0.3132% | 3.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00154 | 199.7% | -0.3067% | -3.1% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02016 | -15.2% | 0.3060% | 3.1% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.02780 | 11.0% | -0.3056% | -3.1% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.03859 | 7.6% | -0.2939% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: -246% of the gross P&L (15% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.49% against 0.29%).
- Against the market: long side 0.96% a year (Sharpe 0.63), short side -0.68% (Sharpe -0.43; positive = its names lagged the market); long share 342%. Raw: long 8.63%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.11% | 0.12 | 0.31 |
| mid | 84% | 0.25% | 0.22 | 0.32 |
| high | -23% | -0.07% | -0.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.166% | -56.5% | 1420 |
| CYBX@2004-01-02 | LIVN | 0.091% | 31.1% | 1510 |
| TITN@2007-12-06 | TITN | 0.085% | 29.0% | 645 |
| AVII@2004-01-02 | SRPT | -0.085% | -28.9% | 1429 |
| BBBY@2004-01-02 | BBBY | -0.064% | -21.7% | 1478 |
| KMX@2004-01-02 | KMX | 0.056% | 19.1% | 1602 |
| LE@2014-04-07 | LE | 0.054% | 18.3% | 1150 |
| JOYG@2004-01-02 |  | -0.053% | -18.1% | 835 |
| CONN@2004-01-02 | CONN | 0.051% | 17.3% | 1285 |
| AZZ@2004-01-02 | AZZ | -0.044% | -15.1% | 1434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.11548 | 4.6% | 0.5311% | 18.1% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | -0.06678 | -6.9% | 0.4602% | 15.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00227 | 199.7% | -0.4527% | -15.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00323 | 134.8% | -0.4359% | -14.9% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.06760 | -6.4% | -0.4316% | -14.7% |  |
| 2012-06-07 | UNFI@2004-01-02 | UNFI | 0.13277 | -3.2% | -0.4289% | -14.7% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05783 | 7.3% | 0.4229% | 14.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00441 | 92.7% | -0.4092% | -14.0% |  |
| 2012-06-18 | FNSR@2004-01-02 | FNSR | -0.06407 | 5.7% | -0.3648% | -12.5% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.06143 | 5.6% | 0.3424% | 11.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.45 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **29,850**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
