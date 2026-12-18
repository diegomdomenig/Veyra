# r2_ea2_surp_in_surprise__ez_o63vs_ed30

EA2 DIAGNOSTIC (decision 2, not tradable): __ez_own63_vs on records last edited within 30 days of the release.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.93 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.01 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 12% / -24% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.71 |
| IC t-stat (Newey-West, 10 lags) | 5.05 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0046 / 5.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.63 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.63 | 0.14 |
| residual Sharpe after momentum and reversal | 0.93 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.49 |
| rank IC x 100 | 0.33 | 0.44 |
| IC t-stat | 5.05 | 4.69 |
| P&L t-stat, gross, unsmoothed | 1.94 | 0.45 |
| Sharpe, gross, best-net half-life | 0.95 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.95 | **0.93** | 0.06 | -0.02 | 0.06 |
| unsmoothed (h0) | 0.63 | 0.55 | 0.08 | -0.00 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | -0.07 | 0.06 | -0.01 | -0.01 | 0.21 | 0.05 | 0.25 | 0.05 | -0.19 | -0.18 | 0.01 | -0.15 | 0.12 | 0.13 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.63 | -0.08% | 0.66% | 5.2% |
| 2 | 0.20 | 0.73 | 0.24% | 0.45% | 3.5% |
| 5 | 0.26 | 0.74 | 0.32% | 0.38% | 3.0% |
| 10 | 0.30 | 0.75 | 0.38% | 0.34% | 2.7% |
| 20 | 0.37 | 0.80 | 0.45% | 0.31% | 2.5% |
| 40 | 0.47 | 0.89 | 0.58% | 0.30% | 2.4% |
| 60 | 0.54 | 0.95 | 0.66% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.35 | 0.35 | 0.35 | 0.35 | 0.35 | 0.35 | 0.35 | 0.35 | 0.35 | 0.34 | 0.33 | 0.30 | 0.31 | 0.31 | 0.32 | 0.32 | 0.32 | 0.32 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.11 | 0.11 | -0.22 | -0.22 | -0.83 | 0.11 | -0.22 |
| 2014 | 0.12 | 1.08 | 0.68 | 0.25 | -0.48 | 1.08 | 0.68 |
| 2015 | 0.52 | 2.77 | 2.34 | 2.69 | 1.90 | 2.77 | 2.34 |
| 2016 | -0.04 | -0.18 | -0.62 | -1.03 | -1.76 | -0.18 | -0.62 |
| 2017 | 0.65 | 1.34 | 0.83 | 1.60 | 0.70 | 1.34 | 0.83 |
| 2018 | 0.43 | 1.87 | 1.41 | 1.67 | 0.88 | 1.87 | 1.41 |
| 2019 | 0.29 | -0.03 | -0.53 | -0.94 | -1.86 | -0.03 | -0.53 |
| 2020 | 0.19 | 0.10 | -0.37 | 0.57 | -0.05 | 0.10 | -0.37 |
| 2021 | 0.59 | 2.19 | 1.73 | 1.59 | 0.90 | 2.19 | 1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.95

- Top 1% of name-days: 11% of the gross P&L (12% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.22% against 1.16%).
- Against the market: long side 0.70% a year (Sharpe 0.51), short side 0.46% (Sharpe 0.37; positive = its names lagged the market); long share 60%. Raw: long 7.06%, short -5.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.78% | 0.94 | 0.30 |
| mid | 3% | 0.03% | 0.04 | 0.29 |
| high | 30% | 0.34% | 0.56 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESL@2004-01-02 |  | -0.213% | -18.3% | 1451 |
| MOV@2004-01-02 | MOV | 0.128% | 11.1% | 2146 |
| FNSR@2004-01-02 |  | -0.127% | -10.9% | 1578 |
| IHS@2005-11-11 | INFO | -0.097% | -8.3% | 2146 |
| BKS@2004-01-02 | BKS | -0.090% | -7.7% | 1220 |
| BOBE@2004-01-02 |  | -0.077% | -6.6% | 1160 |
| STMP@2004-01-02 |  | 0.055% | 4.7% | 2078 |
| SONC@2004-01-02 |  | 0.051% | 4.4% | 1390 |
| TIBX@2004-01-02 |  | 0.051% | 4.4% | 384 |
| EBIX@2004-01-02 | EBIX | 0.045% | 3.9% | 2113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-01 | BKS@2004-01-02 | BKS | -0.06329 | 9.0% | -0.5671% | -4.9% |  |
| 2013-06-27 | MOV@2004-01-02 | MOV | 0.08943 | 6.1% | 0.5458% | 4.7% |  |
| 2013-06-26 | BKS@2004-01-02 | BKS | -0.07329 | 5.4% | -0.3991% | -3.4% |  |
| 2013-07-11 | FNSR@2004-01-02 | FNSR | -0.06395 | 6.0% | -0.3846% | -3.3% |  |
| 2013-07-11 | APOL@2004-01-02 | APOL | 0.05147 | 6.0% | 0.3107% | 2.7% |  |
| 2013-06-27 | ESL@2004-01-02 | ESL | -0.12476 | 2.2% | -0.2763% | -2.4% |  |
| 2013-07-01 | ESL@2004-01-02 | ESL | -0.12830 | 2.1% | -0.2733% | -2.4% |  |
| 2013-07-10 | BKS@2004-01-02 | BKS | -0.04338 | -6.3% | 0.2728% | 2.4% |  |
| 2013-07-05 | SONC@2004-01-02 | SONC | 0.06311 | 4.0% | 0.2504% | 2.2% |  |
| 2013-07-09 | BKS@2004-01-02 | BKS | -0.04597 | 5.4% | -0.2473% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: 8% of the gross P&L (11% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 0.88% against 0.79%).
- Against the market: long side 0.70% a year (Sharpe 0.49), short side 0.08% (Sharpe 0.07; positive = its names lagged the market); long share 89%. Raw: long 7.07%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.61% | 0.74 | 0.29 |
| mid | -5% | -0.04% | -0.04 | 0.29 |
| high | 27% | 0.22% | 0.34 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESL@2004-01-02 |  | -0.201% | -25.4% | 1162 |
| MOV@2004-01-02 | MOV | 0.116% | 14.7% | 1740 |
| FNSR@2004-01-02 |  | -0.100% | -12.7% | 1470 |
| BKS@2004-01-02 | BKS | -0.090% | -11.4% | 1147 |
| IHS@2005-11-11 | INFO | -0.086% | -10.8% | 1134 |
| BOBE@2004-01-02 |  | -0.078% | -9.9% | 863 |
| IGTE@2004-01-02 |  | 0.063% | 8.0% | 494 |
| TIBX@2004-01-02 |  | 0.055% | 7.0% | 248 |
| VRNT@2004-01-02 | VRNT | 0.055% | 6.9% | 1796 |
| CMTL@2004-01-02 | CMTL | 0.053% | 6.7% | 1583 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-01 | BKS@2004-01-02 | BKS | -0.06376 | 9.0% | -0.5713% | -7.2% |  |
| 2013-06-27 | MOV@2004-01-02 | MOV | 0.07749 | 6.1% | 0.4729% | 6.0% |  |
| 2013-06-26 | BKS@2004-01-02 | BKS | -0.07329 | 5.4% | -0.3991% | -5.1% |  |
| 2013-07-11 | FNSR@2004-01-02 | FNSR | -0.06378 | 6.0% | -0.3836% | -4.9% |  |
| 2013-07-30 | POT@2004-01-02 | POT | -0.02218 | -16.5% | 0.3670% | 4.7% |  |
| 2013-06-27 | ESL@2004-01-02 | ESL | -0.13565 | 2.2% | -0.3004% | -3.8% |  |
| 2013-07-01 | ESL@2004-01-02 | ESL | -0.13251 | 2.1% | -0.2823% | -3.6% |  |
| 2013-07-11 | APOL@2004-01-02 | APOL | 0.04241 | 6.0% | 0.2560% | 3.2% |  |
| 2013-07-17 | AVAV@2007-01-23 | AVAV | 0.01774 | 14.1% | 0.2508% | 3.2% |  |
| 2013-06-27 | BKS@2004-01-02 | BKS | -0.06363 | -3.8% | 0.2397% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.29 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **22,892**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
