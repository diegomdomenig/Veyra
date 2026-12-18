# r2_ea4_rev_surp_z__xfin

EA4: revenue surprise (actual over consensus revenue - 1, clipped at +-0.5) scaled by the std of the firm's previous 8 revenue surprises (at least 4; else the median scale of the trailing 252 sessions), clipped at +-6, from the release's known session; excluding banks and insurers (2-digit SIC 60-64 at the release; variant e).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.23 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -123% / 14% / 10% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 3.97 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0042 / 3.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.43 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.04 | 0.02 |
| residual Sharpe after momentum and reversal | 0.23 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.52 |
| rank IC x 100 | 0.33 | 0.36 |
| IC t-stat | 3.97 | 4.07 |
| P&L t-stat, gross, unsmoothed | -0.12 | 0.06 |
| Sharpe, gross, best-net half-life | 0.44 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.23** | 0.39 | 0.01 | 0.53 |
| unsmoothed (h0) | -0.04 | -0.29 | 0.27 | -0.02 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | 0.16 | 0.05 | -0.06 | 0.07 | 0.67 | -0.02 | 0.42 | 0.11 | -0.38 | -0.34 | -0.27 | -0.26 | 0.40 | 0.58 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.04 | -2.13% | 1.80% | 14.3% |
| 2 | -0.67 | 0.03 | -1.37% | 1.20% | 9.5% |
| 5 | -0.33 | 0.21 | -0.66% | 0.84% | 6.6% |
| 10 | -0.10 | 0.31 | -0.21% | 0.60% | 4.8% |
| 20 | 0.03 | 0.36 | 0.07% | 0.46% | 3.7% |
| 40 | 0.15 | 0.41 | 0.34% | 0.39% | 3.1% |
| 60 | 0.20 | 0.44 | 0.48% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.36 | 0.34 | 0.34 | 0.34 | 0.37 | 0.38 | 0.38 | 0.38 | 0.39 | 0.38 | 0.36 | 0.36 | 0.36 | 0.33 | 0.32 | 0.32 | 0.34 | 0.35 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.54 | -0.78 | -1.03 | -0.84 | -1.44 | -0.78 | -1.03 |
| 2013 | 0.25 | 1.19 | 0.73 | 1.28 | -0.14 | 1.19 | 0.73 |
| 2014 | 0.26 | 2.22 | 1.80 | 1.73 | 0.06 | 2.22 | 1.80 |
| 2015 | 0.63 | 1.61 | 1.35 | 0.70 | -0.30 | 1.61 | 1.35 |
| 2016 | -0.02 | -2.78 | -3.04 | -2.77 | -3.88 | -2.78 | -3.04 |
| 2017 | 0.40 | 2.01 | 1.72 | -0.15 | -1.36 | 2.01 | 1.72 |
| 2018 | 0.39 | 1.53 | 1.26 | -0.52 | -1.74 | 1.53 | 1.26 |
| 2019 | 0.47 | -0.46 | -0.70 | 0.07 | -0.85 | -0.46 | -0.70 |
| 2020 | 0.55 | 0.66 | 0.49 | 0.80 | 0.14 | 0.66 | 0.49 |
| 2021 | 0.56 | 0.64 | 0.42 | -0.37 | -1.28 | 0.64 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -123% of the gross P&L (14% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.29% against 1.08%).
- Against the market: long side 0.97% a year (Sharpe 0.54), short side 0.09% (Sharpe 0.07; positive = its names lagged the market); long share 91%. Raw: long 8.64%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.04% | -0.04 | 0.30 |
| mid | 78% | 0.84% | 0.70 | 0.32 |
| high | 26% | 0.28% | 0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.116% | 10.8% | 2409 |
| GME@2004-01-02 | GME | -0.097% | -8.9% | 2127 |
| SHOP@2015-05-21 | SHOP | 0.058% | 5.3% | 1407 |
| AVII@2004-01-02 | SRPT | -0.055% | -5.1% | 2328 |
| STMP@2004-01-02 |  | 0.049% | 4.5% | 2332 |
| BLNK@2018-02-14 | BLNK | -0.049% | -4.5% | 336 |
| TASR@2004-01-02 | AXON | 0.047% | 4.3% | 2232 |
| OCZ@2010-04-23 | OCZ | -0.046% | -4.2% | 57 |
| DXCM@2005-04-14 | DXCM | 0.045% | 4.2% | 2366 |
| TITN@2007-12-06 | TITN | 0.045% | 4.1% | 1043 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.11548 | 4.6% | 0.5311% | 4.9% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.08090 | 5.6% | 0.4509% | 4.2% |  |
| 2012-06-07 | UNFI@2004-01-02 | UNFI | 0.13277 | -3.2% | -0.4289% | -4.0% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.04990 | 7.3% | 0.3649% | 3.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00166 | 199.7% | -0.3322% | -3.1% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.01429 | 23.0% | -0.3290% | -3.0% |  |
| 2012-06-29 | TITN@2007-12-06 | TITN | 0.04902 | 6.4% | 0.3125% | 2.9% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02033 | -15.2% | 0.3086% | 2.9% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.02801 | 11.0% | -0.3079% | -2.8% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.01018 | 30.1% | -0.3069% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 1076% of the gross P&L (14% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.17% against -0.09%).
- Against the market: long side 0.59% a year (Sharpe 0.33), short side -0.69% (Sharpe -0.42; positive = its names lagged the market); long share -594%. Raw: long 8.27%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | -0.08% | -0.08 | 0.30 |
| mid | -156% | 0.13% | 0.11 | 0.31 |
| high | 161% | -0.14% | -0.12 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.226% | 263.9% | 1420 |
| AVII@2004-01-02 | SRPT | -0.092% | 107.4% | 1429 |
| CYBX@2004-01-02 | LIVN | 0.090% | -105.0% | 1510 |
| TITN@2007-12-06 | TITN | 0.085% | -98.8% | 645 |
| BBBY@2004-01-02 | BBBY | -0.078% | 91.4% | 1478 |
| KMX@2004-01-02 | KMX | 0.062% | -71.9% | 1602 |
| LE@2014-04-07 | LE | 0.060% | -70.1% | 1150 |
| RAD@2004-01-02 | RAD | 0.054% | -62.5% | 968 |
| JOYG@2004-01-02 |  | -0.052% | 60.7% | 835 |
| CONN@2004-01-02 | CONN | 0.051% | -59.7% | 1285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00562 | 134.8% | -0.7575% | 88.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00714 | 92.7% | -0.6616% | 77.4% |  |
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.11548 | 4.6% | 0.5311% | -62.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00232 | 199.7% | -0.4627% | 54.1% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | -0.06678 | -6.9% | 0.4602% | -53.8% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.06742 | -6.4% | -0.4305% | 50.3% |  |
| 2012-06-07 | UNFI@2004-01-02 | UNFI | 0.13277 | -3.2% | -0.4289% | 50.2% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05760 | 7.3% | 0.4212% | -49.3% |  |
| 2012-06-18 | FNSR@2004-01-02 | FNSR | -0.06407 | 5.7% | -0.3648% | 42.7% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00708 | 51.1% | -0.3615% | 42.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.40 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **30,102**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
