# r2_ea1_surp_firmz__large

EA1 main score on releases by the more liquid half of the universe (63-session dollar volume rank through a-1, fixed at the release).

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -116% / 15% / 24% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 4.53 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0044 / 3.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / 0.60% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.24 |
| residual Sharpe after momentum and reversal | 0.34 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.33 |
| rank IC x 100 | 0.23 | 0.26 |
| IC t-stat | 4.53 | 4.32 |
| P&L t-stat, gross, unsmoothed | 0.98 | 0.67 |
| Sharpe, gross, best-net half-life | 0.29 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.34** | 0.08 | -0.05 | 0.05 |
| unsmoothed (h0) | 0.33 | 0.34 | 0.08 | -0.05 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.18 | -0.11 | 0.10 | -0.02 | -0.08 | 0.27 | 0.18 | 0.10 | 0.11 | -0.19 | -0.18 | -0.06 | -0.10 | 0.12 | 0.17 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.33 | -1.60% | 1.97% | 15.6% |
| 2 | -0.70 | 0.21 | -1.16% | 1.26% | 10.0% |
| 5 | -0.54 | 0.19 | -0.81% | 0.86% | 6.8% |
| 10 | -0.44 | 0.13 | -0.65% | 0.61% | 4.8% |
| 20 | -0.36 | 0.10 | -0.54% | 0.46% | 3.7% |
| 40 | -0.18 | 0.21 | -0.28% | 0.38% | 3.0% |
| 60 | -0.07 | 0.29 | -0.11% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.24 | 0.23 | 0.19 | 0.20 | 0.19 | 0.20 | 0.20 | 0.21 | 0.19 | 0.21 | 0.20 | 0.18 | 0.16 | 0.16 | 0.14 | 0.14 | 0.12 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -1.01 | -1.64 | -1.01 | -1.64 | -1.56 | -1.85 |
| 2013 | 0.12 | 1.17 | -0.36 | 1.17 | -0.36 | 0.57 | 0.06 |
| 2014 | 0.22 | -0.02 | -1.35 | -0.02 | -1.35 | 1.18 | 0.79 |
| 2015 | 0.55 | 2.93 | 1.57 | 2.93 | 1.57 | 1.97 | 1.58 |
| 2016 | 0.05 | -0.28 | -1.48 | -0.28 | -1.48 | -1.35 | -1.72 |
| 2017 | 0.28 | 1.33 | -0.19 | 1.33 | -0.19 | 1.11 | 0.68 |
| 2018 | 0.36 | -0.43 | -1.77 | -0.43 | -1.77 | 0.54 | 0.15 |
| 2019 | 0.12 | 0.05 | -1.33 | 0.05 | -1.33 | -1.05 | -1.45 |
| 2020 | 0.14 | -1.04 | -2.04 | -1.04 | -2.04 | -0.59 | -0.89 |
| 2021 | 0.52 | 1.57 | 0.38 | 1.57 | 0.38 | 2.45 | 2.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: -116% of the gross P&L (15% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.79% against 0.60%).
- Against the market: long side 0.62% a year (Sharpe 0.28), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 106%. Raw: long 8.17%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.19 | 0.00 |
| mid | -93% | -0.56% | -0.44 | 0.30 |
| high | 195% | 1.18% | 0.75 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.106% | 17.5% | 1442 |
| APOL@2004-01-02 | APOL | -0.103% | -17.0% | 546 |
| BBBY@2004-01-02 | BBBY | -0.089% | -14.7% | 1320 |
| STZ@2004-01-02 | STZ | 0.081% | 13.4% | 1470 |
| SVU@2004-01-02 |  | 0.079% | 13.1% | 399 |
| WDAY@2012-10-12 | WDAY | 0.079% | 13.0% | 1372 |
| TSRO@2012-06-28 | TSRO | -0.072% | -12.0% | 504 |
| OCGN@2019-09-30 | OCGN | 0.066% | 10.9% | 113 |
| CREE@2004-01-02 | WOLF | -0.064% | -10.6% | 1470 |
| DBRN@2004-01-02 | ASNA | 0.061% | 10.2% | 530 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-13 | SVU@2004-01-02 | SVU | -0.05520 | -13.8% | 0.7593% | 12.6% |  |
| 2016-01-22 | GLNG@2004-01-02 | GLNG | -0.01201 | 50.7% | -0.6086% | -10.1% |  |
| 2012-06-20 | FNSR@2004-01-02 | FNSR | -0.14900 | 4.0% | -0.5986% | -9.9% |  |
| 2012-06-21 | FNSR@2004-01-02 | FNSR | -0.12937 | -3.7% | 0.4724% | 7.8% |  |
| 2012-06-21 | CIEN@2004-01-02 | CIEN | 0.12937 | -3.6% | -0.4644% | -7.7% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.01005 | 42.9% | 0.4314% | 7.1% |  |
| 2012-07-06 | BKS@2004-01-02 | BKS | -0.06681 | -6.4% | 0.4251% | 7.0% |  |
| 2012-06-25 | FNSR@2004-01-02 | FNSR | -0.09790 | -4.2% | 0.4149% | 6.9% |  |
| 2012-07-06 | TIBX@2004-01-02 | TIBX | 0.06543 | -6.3% | -0.4135% | -6.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00363 | 108.0% | -0.3916% | -6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.09 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **12,924**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
