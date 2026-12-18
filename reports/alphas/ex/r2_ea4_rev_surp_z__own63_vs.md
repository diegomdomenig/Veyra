# r2_ea4_rev_surp_z__own63_vs

EA4 on releases with their own scale (at least 4 previous revenue surprises), held 63 sessions, inverse-volatility sizing (EA1's three levers).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 11% / -5% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 2.13 |
| IC t-stat (Newey-West, 10 lags) | 5.78 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0063 / 5.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / -0.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.64 |
| residual Sharpe after momentum and reversal | 0.82 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.69 |
| rank IC x 100 | 0.57 | 0.63 |
| IC t-stat | 5.78 | 5.89 |
| P&L t-stat, gross, unsmoothed | 2.49 | 1.97 |
| Sharpe, gross, best-net half-life | 0.64 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.82** | 0.23 | -0.00 | 0.51 |
| unsmoothed (h0) | 0.83 | 0.82 | 0.23 | -0.00 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.18 | 0.07 | -0.07 | 0.08 | 0.68 | -0.03 | 0.42 | 0.11 | -0.39 | -0.34 | -0.29 | -0.26 | 0.42 | 0.61 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.83 | 0.28% | 0.71% | 5.7% |
| 2 | 0.18 | 0.67 | 0.26% | 0.52% | 4.1% |
| 5 | 0.16 | 0.60 | 0.25% | 0.45% | 3.6% |
| 10 | 0.17 | 0.56 | 0.27% | 0.41% | 3.3% |
| 20 | 0.21 | 0.56 | 0.35% | 0.38% | 3.0% |
| 40 | 0.30 | 0.61 | 0.53% | 0.34% | 2.7% |
| 60 | 0.35 | 0.64 | 0.64% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.55 | 0.53 | 0.53 | 0.52 | 0.53 | 0.53 | 0.52 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.49 | 0.48 | 0.48 | 0.49 | 0.49 | 0.48 | 0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.28 | 1.23 | 0.53 | 1.23 | 0.53 | 0.18 | -0.21 |
| 2014 | 0.26 | 0.73 | -0.49 | 0.73 | -0.49 | 2.12 | 1.53 |
| 2015 | 0.97 | 1.90 | 1.21 | 1.90 | 1.21 | 1.54 | 1.21 |
| 2016 | 0.08 | -1.98 | -2.75 | -1.98 | -2.75 | -2.11 | -2.43 |
| 2017 | 0.78 | 1.99 | 1.11 | 1.99 | 1.11 | 2.22 | 1.83 |
| 2018 | 0.65 | 1.72 | 0.90 | 1.72 | 0.90 | 1.61 | 1.23 |
| 2019 | 0.22 | -0.21 | -0.86 | -0.21 | -0.86 | -0.75 | -1.08 |
| 2020 | 0.73 | 0.97 | 0.52 | 0.97 | 0.52 | 0.74 | 0.54 |
| 2021 | 1.02 | 1.84 | 1.20 | 1.84 | 1.20 | 1.80 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: -39% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.28% against 1.21%).
- Against the market: long side 1.36% a year (Sharpe 0.92), short side -0.16% (Sharpe -0.11; positive = its names lagged the market); long share 113%. Raw: long 7.59%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.24% | 0.42 | 0.25 |
| mid | 39% | 0.47% | 0.67 | 0.28 |
| high | 41% | 0.50% | 0.65 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.069% | 5.7% | 1085 |
| SONC@2004-01-02 |  | -0.054% | -4.5% | 1215 |
| IHS@2005-11-11 | INFO | -0.045% | -3.7% | 1960 |
| PKE@2004-01-02 | PKE | -0.044% | -3.7% | 64 |
| SNX@2004-01-02 | SNX | 0.042% | 3.5% | 1989 |
| ADSK@2004-01-02 | ADSK | 0.038% | 3.1% | 2102 |
| ESL@2004-01-02 |  | -0.035% | -2.9% | 1233 |
| WAG@2004-01-02 | WBA | -0.034% | -2.9% | 2020 |
| RHAT@2004-01-02 |  | 0.034% | 2.8% | 1455 |
| FO@2004-01-02 |  | -0.034% | -2.8% | 219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.08592 | 5.7% | 0.4891% | 4.0% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.12807 | -2.2% | 0.2820% | 2.3% |  |
| 2013-06-21 | IHS@2005-11-11 | IHS | -0.08619 | -3.2% | 0.2743% | 2.3% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.11688 | -2.2% | -0.2587% | -2.1% |  |
| 2013-06-25 | IHS@2005-11-11 | IHS | -0.09023 | 2.9% | -0.2584% | -2.1% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.02472 | 10.2% | 0.2518% | 2.1% |  |
| 2013-06-18 | MW@2004-01-02 | MW | 0.13041 | 1.8% | 0.2374% | 2.0% |  |
| 2013-06-20 | FO@2004-01-02 | BEAM | 0.06973 | -3.3% | -0.2304% | -1.9% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.07288 | -3.2% | -0.2300% | -1.9% |  |
| 2013-06-25 | ZQK@2004-01-02 | ZQK | -0.03947 | 5.7% | -0.2250% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.58 | 0.86 |

## Trials

Trials in this window, every evaluation counted: **30,326**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
