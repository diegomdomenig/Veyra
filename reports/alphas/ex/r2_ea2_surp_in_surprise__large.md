# r2_ea2_surp_in_surprise__large

EA2 main score on releases by the more liquid half of the universe (63-session dollar volume rank through a-1, fixed at the release).

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 14% / 18% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.50 |
| IC t-stat (Newey-West, 10 lags) | 4.38 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0037 / 3.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 9.4% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.40 |
| residual Sharpe after momentum and reversal | 0.57 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.37 |
| rank IC x 100 | 0.22 | 0.22 |
| IC t-stat | 4.38 | 4.10 |
| P&L t-stat, gross, unsmoothed | 1.42 | 1.08 |
| Sharpe, gross, best-net half-life | 0.30 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.55 |
| best-net half-life | 2 | 0 |
| style R² | 0.07 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.57** | 0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.54 | 0.57 | 0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | -0.01 | -0.06 | 0.04 | 0.04 | -0.01 | 0.11 | -0.16 | 0.10 | -0.02 | -0.02 | 0.05 | 0.05 | -0.04 | 0.07 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.54 | -1.04% | 1.80% | 14.3% |
| 2 | -0.54 | 0.30 | -0.92% | 1.19% | 9.4% |
| 5 | -0.66 | 0.04 | -1.00% | 0.82% | 6.5% |
| 10 | -0.80 | -0.21 | -1.13% | 0.59% | 4.7% |
| 20 | -0.81 | -0.31 | -1.14% | 0.46% | 3.7% |
| 40 | -0.70 | -0.27 | -1.02% | 0.39% | 3.1% |
| 60 | -0.64 | -0.24 | -0.95% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.17 | 0.16 | 0.16 | 0.15 | 0.14 | 0.14 | 0.12 | 0.13 | 0.13 | 0.12 | 0.11 | 0.09 | 0.07 | 0.05 | 0.04 | 0.04 | 0.03 | 0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | -1.10 | -1.73 | -1.10 | -1.73 | -1.69 | -2.20 |
| 2013 | 0.17 | 0.99 | -0.43 | 0.99 | -0.43 | 0.92 | -0.19 |
| 2014 | 0.29 | -0.12 | -1.59 | -0.12 | -1.59 | -0.02 | -1.17 |
| 2015 | 0.31 | 2.00 | 0.69 | 2.00 | 0.69 | 1.52 | 0.49 |
| 2016 | 0.35 | 0.59 | -0.63 | 0.59 | -0.63 | -0.50 | -1.43 |
| 2017 | 0.38 | 2.40 | 0.94 | 2.40 | 0.94 | 1.94 | 0.84 |
| 2018 | 0.27 | -0.20 | -1.53 | -0.20 | -1.53 | -0.26 | -1.27 |
| 2019 | -0.08 | -0.59 | -1.95 | -0.59 | -1.95 | -0.34 | -1.36 |
| 2020 | 0.09 | -1.30 | -2.23 | -1.30 | -2.23 | -1.24 | -1.95 |
| 2021 | 0.44 | 2.79 | 1.99 | 2.79 | 1.99 | 2.31 | 1.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: -54% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.88% against 0.99%).
- Against the market: long side 1.14% a year (Sharpe 0.51), short side -0.16% (Sharpe -0.07; positive = its names lagged the market); long share 116%. Raw: long 8.68%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.11 | 0.00 |
| mid | -18% | -0.18% | -0.14 | 0.30 |
| high | 118% | 1.17% | 0.73 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.395% | 39.8% | 1352 |
| SIG@2004-11-16 | SIG | 0.106% | 10.7% | 1442 |
| BLI@2004-01-02 | BIG | -0.094% | -9.5% | 1470 |
| WDAY@2012-10-12 | WDAY | 0.093% | 9.4% | 1372 |
| APOL@2004-01-02 | APOL | -0.089% | -8.9% | 546 |
| BBBY@2004-01-02 | BBBY | -0.086% | -8.7% | 1320 |
| SVU@2004-01-02 |  | 0.076% | 7.6% | 399 |
| TSRO@2012-06-28 | TSRO | -0.075% | -7.6% | 504 |
| ATI@2004-01-02 | ATI | -0.073% | -7.3% | 1134 |
| COUP@2016-10-06 | COUP | -0.070% | -7.1% | 521 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00721 | 134.8% | 0.9726% | 9.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00932 | 92.7% | 0.8644% | 8.7% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | -0.05460 | -13.8% | 0.7510% | 7.6% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.01156 | 57.4% | 0.6632% | 6.7% |  |
| 2012-06-20 | FNSR@2004-01-02 | FNSR | -0.14431 | 4.0% | -0.5798% | -5.9% |  |
| 2021-01-22 | GME@2004-01-02 | GME | 0.01023 | 51.1% | 0.5228% | 5.3% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.01163 | 40.2% | 0.4677% | 4.7% |  |
| 2012-06-25 | FNSR@2004-01-02 | FNSR | -0.10923 | -4.2% | 0.4629% | 4.7% |  |
| 2012-06-21 | FNSR@2004-01-02 | FNSR | -0.12596 | -3.7% | 0.4600% | 4.6% |  |
| 2012-06-21 | CIEN@2004-01-02 | CIEN | 0.12596 | -3.6% | -0.4521% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.16 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **22,178**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
