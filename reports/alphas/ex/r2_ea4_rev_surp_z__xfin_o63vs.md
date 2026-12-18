# r2_ea4_rev_surp_z__xfin_o63vs

EA4 __own63_vs excluding banks and insurers (2-digit SIC 60-64 at the release).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 11% / -11% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 2.08 |
| IC t-stat (Newey-West, 10 lags) | 5.64 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0064 / 5.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.61 |
| residual Sharpe after momentum and reversal | 0.74 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.67 |
| rank IC x 100 | 0.56 | 0.63 |
| IC t-stat | 5.64 | 5.74 |
| P&L t-stat, gross, unsmoothed | 2.32 | 1.89 |
| Sharpe, gross, best-net half-life | 0.65 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **0.74** | 0.25 | -0.01 | 0.50 |
| unsmoothed (h0) | 0.78 | 0.74 | 0.25 | -0.01 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.18 | 0.07 | -0.07 | 0.08 | 0.68 | -0.02 | 0.43 | 0.11 | -0.40 | -0.34 | -0.29 | -0.26 | 0.41 | 0.61 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.78 | 0.31% | 0.73% | 5.8% |
| 2 | 0.21 | 0.66 | 0.34% | 0.53% | 4.2% |
| 5 | 0.20 | 0.60 | 0.35% | 0.46% | 3.7% |
| 10 | 0.21 | 0.57 | 0.37% | 0.42% | 3.3% |
| 20 | 0.25 | 0.58 | 0.46% | 0.38% | 3.0% |
| 40 | 0.34 | 0.62 | 0.66% | 0.35% | 2.8% |
| 60 | 0.38 | 0.65 | 0.78% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.55 | 0.54 | 0.54 | 0.54 | 0.54 | 0.54 | 0.54 | 0.52 | 0.51 | 0.51 | 0.52 | 0.52 | 0.51 | 0.50 | 0.49 | 0.51 | 0.51 | 0.50 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.22 | 0.87 | 0.19 | 0.87 | 0.19 | -0.04 | -0.42 |
| 2014 | 0.24 | 0.83 | -0.29 | 0.83 | -0.29 | 2.30 | 1.77 |
| 2015 | 1.04 | 2.00 | 1.37 | 2.00 | 1.37 | 1.48 | 1.18 |
| 2016 | 0.03 | -2.05 | -2.74 | -2.05 | -2.74 | -2.12 | -2.42 |
| 2017 | 0.70 | 1.95 | 1.13 | 1.95 | 1.13 | 2.27 | 1.91 |
| 2018 | 0.54 | 1.23 | 0.50 | 1.23 | 0.50 | 1.49 | 1.15 |
| 2019 | 0.32 | -0.03 | -0.60 | -0.03 | -0.60 | -0.64 | -0.93 |
| 2020 | 0.76 | 1.04 | 0.62 | 1.04 | 0.62 | 0.81 | 0.62 |
| 2021 | 1.07 | 1.77 | 1.20 | 1.77 | 1.20 | 1.82 | 1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: -43% of the gross P&L (11% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.34% against 1.26%).
- Against the market: long side 1.38% a year (Sharpe 0.80), short side -0.14% (Sharpe -0.10; positive = its names lagged the market); long share 111%. Raw: long 7.62%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.19% | 0.31 | 0.23 |
| mid | 43% | 0.54% | 0.71 | 0.27 |
| high | 42% | 0.53% | 0.63 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.070% | 5.5% | 1085 |
| SONC@2004-01-02 |  | -0.056% | -4.4% | 1215 |
| IHS@2005-11-11 | INFO | -0.048% | -3.8% | 1960 |
| PKE@2004-01-02 | PKE | -0.046% | -3.6% | 64 |
| SNX@2004-01-02 | SNX | 0.043% | 3.4% | 1989 |
| ESL@2004-01-02 |  | -0.038% | -3.0% | 1233 |
| ADSK@2004-01-02 | ADSK | 0.037% | 3.0% | 2102 |
| WAG@2004-01-02 | WBA | -0.035% | -2.8% | 2020 |
| SCS@2004-01-02 | SCS | -0.034% | -2.7% | 2104 |
| FO@2004-01-02 |  | -0.034% | -2.7% | 219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.08592 | 5.7% | 0.4891% | 3.9% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.12807 | -2.2% | 0.2820% | 2.2% |  |
| 2013-06-21 | IHS@2005-11-11 | IHS | -0.08619 | -3.2% | 0.2743% | 2.2% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.11688 | -2.2% | -0.2587% | -2.1% |  |
| 2013-06-25 | IHS@2005-11-11 | IHS | -0.09023 | 2.9% | -0.2584% | -2.1% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.02472 | 10.2% | 0.2518% | 2.0% |  |
| 2013-06-18 | MW@2004-01-02 | MW | 0.13041 | 1.8% | 0.2374% | 1.9% |  |
| 2013-06-20 | FO@2004-01-02 | BEAM | 0.06973 | -3.3% | -0.2304% | -1.8% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.07288 | -3.2% | -0.2300% | -1.8% |  |
| 2013-06-25 | ZQK@2004-01-02 | ZQK | -0.03947 | 5.7% | -0.2250% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.56 | 0.89 |

## Trials

Trials in this window, every evaluation counted: **31,502**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
