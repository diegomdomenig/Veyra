# r2_ea1_surp_firmz__rev

EA1 main score on releases with a revenue consensus (the complement of __norev).

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.25 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.29 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -226% / 14% / -61% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.62 |
| IC t-stat (Newey-West, 10 lags) | 4.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0040 / 4.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / -0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.09 | 0.11 |
| residual Sharpe after momentum and reversal | 0.25 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.38 |
| rank IC x 100 | 0.28 | 0.33 |
| IC t-stat | 4.42 | 4.36 |
| P&L t-stat, gross, unsmoothed | 0.24 | 0.31 |
| Sharpe, gross, best-net half-life | 0.32 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.25** | 0.15 | -0.03 | 0.19 |
| unsmoothed (h0) | 0.09 | 0.02 | 0.10 | -0.02 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.16 | -0.11 | 0.04 | -0.00 | -0.08 | 0.36 | 0.07 | 0.12 | 0.15 | -0.20 | -0.17 | -0.01 | -0.09 | 0.12 | 0.20 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | 0.09 | -1.96% | 1.86% | 14.7% |
| 2 | -1.18 | -0.21 | -1.76% | 1.22% | 9.7% |
| 5 | -0.96 | -0.18 | -1.34% | 0.84% | 6.7% |
| 10 | -0.69 | -0.09 | -0.97% | 0.60% | 4.8% |
| 20 | -0.45 | 0.04 | -0.64% | 0.46% | 3.7% |
| 40 | -0.19 | 0.22 | -0.29% | 0.39% | 3.1% |
| 60 | -0.06 | 0.32 | -0.09% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.25 | 0.25 | 0.22 | 0.22 | 0.22 | 0.24 | 0.24 | 0.23 | 0.24 | 0.25 | 0.24 | 0.22 | 0.22 | 0.22 | 0.22 | 0.19 | 0.18 | 0.20 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -1.25 | -1.47 | -0.80 | -1.31 | -1.25 | -1.47 |
| 2013 | 0.28 | 0.24 | -0.37 | 2.68 | 0.96 | 0.24 | -0.37 |
| 2014 | 0.18 | 0.88 | 0.33 | 0.28 | -1.60 | 0.88 | 0.33 |
| 2015 | 0.69 | 1.91 | 1.52 | 2.23 | 0.96 | 1.91 | 1.52 |
| 2016 | 0.13 | -1.63 | -2.03 | -0.96 | -2.53 | -1.63 | -2.03 |
| 2017 | 0.45 | 0.75 | 0.33 | 0.90 | -0.75 | 0.75 | 0.33 |
| 2018 | 0.31 | 1.20 | 0.76 | -0.41 | -2.01 | 1.20 | 0.76 |
| 2019 | -0.13 | -1.33 | -1.78 | -2.16 | -3.65 | -1.33 | -1.78 |
| 2020 | 0.10 | 0.01 | -0.35 | -1.72 | -2.84 | 0.01 | -0.35 |
| 2021 | 0.82 | 3.01 | 2.67 | 2.11 | 0.76 | 3.01 | 2.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: -226% of the gross P&L (14% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.44% against 0.50%).
- Against the market: long side 0.59% a year (Sharpe 0.63), short side -0.10% (Sharpe -0.08; positive = its names lagged the market); long share 120%. Raw: long 8.28%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 0.38% | 0.40 | 0.32 |
| mid | 62% | 0.31% | 0.32 | 0.32 |
| high | -37% | -0.19% | -0.19 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.122% | -24.2% | 2302 |
| ADM@2004-01-02 | ADM | -0.102% | -20.2% | 2408 |
| MODI@2004-01-02 | MOD | 0.064% | 12.6% | 1966 |
| STMP@2004-01-02 |  | 0.062% | 12.4% | 2332 |
| SGMS@2004-01-02 | SGMS | -0.059% | -11.7% | 2366 |
| APOL@2004-01-02 |  | -0.054% | -10.6% | 1176 |
| BF.B@2004-01-02 | BF.B | -0.051% | -10.2% | 2408 |
| TSLA@2010-06-29 | TSLA | -0.047% | -9.2% | 2374 |
| OCZ@2010-04-23 | OCZ | -0.042% | -8.3% | 57 |
| AVII@2004-01-02 | SRPT | 0.041% | 8.1% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.09261 | 17.6% | -1.6325% | -32.4% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04604 | -15.2% | 0.6988% | 13.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00286 | 199.7% | 0.5706% | 11.3% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04920 | 11.0% | -0.5409% | -10.7% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05331 | 7.6% | -0.4061% | -8.1% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05480 | 7.3% | -0.4016% | -8.0% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.07399 | -5.0% | 0.3731% | 7.4% |  |
| 2012-06-29 | MODI@2004-01-02 | MOD | 0.06173 | 6.0% | 0.3681% | 7.3% |  |
| 2012-06-08 | MODI@2004-01-02 | MOD | 0.09261 | 3.8% | 0.3556% | 7.1% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.01176 | 30.1% | -0.3547% | -7.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -565% of the gross P&L (15% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.14% against 0.14%).
- Against the market: long side 1.04% a year (Sharpe 0.71), short side -0.92% (Sharpe -0.58; positive = its names lagged the market); long share 851%. Raw: long 8.74%, short -8.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -146% | -0.20% | -0.20 | 0.31 |
| mid | -26% | -0.04% | -0.03 | 0.32 |
| high | 272% | 0.38% | 0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.137% | -98.6% | 1508 |
| AVII@2004-01-02 | SRPT | 0.094% | 67.3% | 1429 |
| ADM@2004-01-02 | ADM | -0.070% | -50.1% | 1444 |
| AZZ@2004-01-02 | AZZ | -0.061% | -43.7% | 1434 |
| SIG@2004-11-16 | SIG | 0.060% | 43.3% | 1526 |
| CMTL@2004-01-02 | CMTL | 0.055% | 39.5% | 1442 |
| APOL@2004-01-02 |  | -0.055% | -39.2% | 748 |
| HRB@2004-01-02 | HRB | -0.053% | -38.4% | 1561 |
| SCHN@2004-01-02 | SCHN | 0.053% | 37.8% | 1596 |
| MODI@2004-01-02 | MOD | 0.050% | 36.0% | 1169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.09261 | 17.6% | -1.6325% | -117.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00515 | 199.7% | 1.0284% | 73.9% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03726 | -15.2% | 0.5655% | 40.7% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03914 | 11.0% | -0.4303% | -30.9% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05673 | 7.3% | -0.4157% | -29.9% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05407 | 7.6% | -0.4119% | -29.6% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.07540 | -5.0% | 0.3802% | 27.3% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | -0.05295 | -6.9% | 0.3649% | 26.2% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.07791 | 4.6% | -0.3565% | -25.6% |  |
| 2012-06-08 | MODI@2004-01-02 | MOD | 0.09261 | 3.8% | 0.3556% | 25.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.29 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **13,008**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
