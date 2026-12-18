# r2_ea4_rev_surp_z__vs

EA4: revenue surprise (actual over consensus revenue - 1, clipped at +-0.5) scaled by the std of the firm's previous 8 revenue surprises (at least 4; else the median scale of the trailing 252 sessions), clipped at +-6, from the release's known session; linear decay over 42 sessions; inverse-volatility sizing.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.66 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -61% / 12% / 20% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 4.26 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0045 / 4.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.57 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.49 | 0.47 |
| residual Sharpe after momentum and reversal | 0.46 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.62 |
| rank IC x 100 | 0.35 | 0.38 |
| IC t-stat | 4.26 | 4.38 |
| P&L t-stat, gross, unsmoothed | 1.48 | 1.45 |
| Sharpe, gross, best-net half-life | 0.60 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.46** | 0.32 | 0.01 | 0.57 |
| unsmoothed (h0) | 0.49 | 0.37 | 0.22 | -0.02 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.19 | 0.04 | -0.07 | 0.08 | 0.69 | -0.04 | 0.42 | 0.12 | -0.39 | -0.34 | -0.28 | -0.27 | 0.41 | 0.61 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 0.49 | -1.33% | 1.89% | 15.0% |
| 2 | -0.49 | 0.45 | -0.75% | 1.21% | 9.6% |
| 5 | -0.21 | 0.50 | -0.32% | 0.85% | 6.8% |
| 10 | -0.02 | 0.53 | -0.03% | 0.62% | 4.9% |
| 20 | 0.10 | 0.53 | 0.17% | 0.49% | 3.9% |
| 40 | 0.21 | 0.57 | 0.39% | 0.42% | 3.3% |
| 60 | 0.28 | 0.60 | 0.53% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.37 | 0.34 | 0.33 | 0.34 | 0.37 | 0.38 | 0.39 | 0.38 | 0.39 | 0.39 | 0.38 | 0.36 | 0.36 | 0.32 | 0.32 | 0.31 | 0.33 | 0.34 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.47 | -0.40 | -0.71 | -0.05 | -0.85 | -0.40 | -0.71 |
| 2013 | 0.27 | 0.93 | 0.22 | 1.57 | -0.53 | 0.93 | 0.22 |
| 2014 | 0.23 | 1.97 | 1.36 | 3.00 | 0.57 | 1.97 | 1.36 |
| 2015 | 0.61 | 1.78 | 1.42 | 0.90 | -0.44 | 1.78 | 1.42 |
| 2016 | 0.06 | -2.18 | -2.53 | -2.41 | -4.05 | -2.18 | -2.53 |
| 2017 | 0.47 | 2.34 | 1.92 | 0.66 | -1.07 | 2.34 | 1.92 |
| 2018 | 0.48 | 1.79 | 1.41 | 0.37 | -1.20 | 1.79 | 1.41 |
| 2019 | 0.43 | -0.55 | -0.88 | 0.09 | -1.20 | -0.55 | -0.88 |
| 2020 | 0.56 | 0.67 | 0.47 | 0.98 | 0.16 | 0.67 | 0.47 |
| 2021 | 0.54 | 1.28 | 0.98 | 0.72 | -0.63 | 1.28 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: -61% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.25% against 1.16%).
- Against the market: long side 1.04% a year (Sharpe 0.63), short side 0.11% (Sharpe 0.08; positive = its names lagged the market); long share 90%. Raw: long 8.70%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.18% | 0.22 | 0.29 |
| mid | 57% | 0.67% | 0.75 | 0.31 |
| high | 27% | 0.32% | 0.33 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.139% | 12.0% | 2409 |
| SHOP@2015-05-21 | SHOP | 0.037% | 3.2% | 1407 |
| GME@2004-01-02 | GME | -0.037% | -3.1% | 2127 |
| FIVN@2014-04-04 | FIVN | 0.032% | 2.8% | 1299 |
| WCN@2004-01-02 | WCN | 0.031% | 2.7% | 2376 |
| TASR@2004-01-02 | AXON | 0.030% | 2.6% | 2232 |
| STMP@2004-01-02 |  | 0.029% | 2.5% | 2332 |
| ALOG@2004-01-02 |  | -0.029% | -2.5% | 1526 |
| MOV@2004-01-02 | MOV | -0.029% | -2.5% | 2409 |
| VEEV@2013-10-16 | VEEV | 0.028% | 2.4% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.10762 | 5.6% | 0.5999% | 5.2% |  |
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.11949 | 4.6% | 0.5496% | 4.7% |  |
| 2012-06-07 | UNFI@2004-01-02 | UNFI | 0.16607 | -3.2% | -0.5365% | -4.6% |  |
| 2012-06-11 | UNFI@2004-01-02 | UNFI | 0.09724 | -3.5% | -0.3367% | -2.9% |  |
| 2012-06-08 | UNFI@2004-01-02 | UNFI | 0.11949 | 2.7% | 0.3277% | 2.8% |  |
| 2012-07-02 | CYBX@2004-01-02 | CYBX | 0.07017 | 4.5% | 0.3154% | 2.7% |  |
| 2012-06-18 | UNFI@2004-01-02 | UNFI | 0.07048 | 4.0% | 0.2840% | 2.4% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.02163 | 11.0% | -0.2378% | -2.1% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.01506 | -15.2% | 0.2285% | 2.0% |  |
| 2012-06-21 | UNFI@2004-01-02 | UNFI | 0.06645 | -3.4% | -0.2261% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -37% of the gross P&L (14% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.90% against 0.80%).
- Against the market: long side 0.97% a year (Sharpe 0.55), short side -0.18% (Sharpe -0.11; positive = its names lagged the market); long share 124%. Raw: long 8.64%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.31% | 0.37 | 0.29 |
| mid | 35% | 0.28% | 0.31 | 0.31 |
| high | 26% | 0.21% | 0.23 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.113% | 14.2% | 1510 |
| GME@2004-01-02 | GME | -0.093% | -11.7% | 1420 |
| KMX@2004-01-02 | KMX | 0.063% | 7.9% | 1602 |
| TITN@2007-12-06 | TITN | 0.055% | 6.9% | 645 |
| BBBY@2004-01-02 | BBBY | -0.047% | -5.9% | 1478 |
| AVAV@2007-01-23 | AVAV | 0.046% | 5.8% | 1610 |
| JOYG@2004-01-02 |  | -0.043% | -5.4% | 835 |
| AZZ@2004-01-02 | AZZ | -0.040% | -5.0% | 1434 |
| OXM@2004-01-02 | OXM | -0.039% | -4.9% | 1569 |
| RY@2004-01-02 | RY | -0.036% | -4.6% | 1357 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.11949 | 4.6% | 0.5496% | 6.9% |  |
| 2012-06-07 | UNFI@2004-01-02 | UNFI | 0.16607 | -3.2% | -0.5365% | -6.7% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.08829 | 5.6% | 0.4921% | 6.2% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | 0.01047 | 30.3% | 0.3171% | 4.0% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | -0.04449 | -6.9% | 0.3066% | 3.9% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | 0.02085 | -13.8% | -0.2868% | -3.6% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.03949 | -6.4% | -0.2522% | -3.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00187 | 134.8% | -0.2519% | -3.2% |  |
| 2012-06-29 | WOR@2004-01-02 | WOR | 0.03697 | 6.7% | 0.2466% | 3.1% |  |
| 2012-06-11 | CMTL@2004-01-02 | CMTL | 0.02644 | -9.3% | -0.2461% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.45 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **30,270**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
