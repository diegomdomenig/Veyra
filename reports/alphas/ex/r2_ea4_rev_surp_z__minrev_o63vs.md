# r2_ea4_rev_surp_z__minrev_o63vs

EA4 __own63_vs on releases with a revenue consensus of at least $50M for the quarter.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 11% / -3% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 2.07 |
| IC t-stat (Newey-West, 10 lags) | 5.69 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0066 / 6.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.21% / -0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.66 |
| residual Sharpe after momentum and reversal | 0.87 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.71 |
| rank IC x 100 | 0.54 | 0.59 |
| IC t-stat | 5.69 | 5.72 |
| P&L t-stat, gross, unsmoothed | 2.60 | 2.04 |
| Sharpe, gross, best-net half-life | 0.68 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.87** | 0.23 | -0.00 | 0.51 |
| unsmoothed (h0) | 0.87 | 0.87 | 0.23 | -0.00 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.21 | 0.06 | -0.07 | 0.09 | 0.69 | -0.03 | 0.43 | 0.10 | -0.40 | -0.35 | -0.30 | -0.28 | 0.42 | 0.62 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.87 | 0.32% | 0.71% | 5.6% |
| 2 | 0.20 | 0.70 | 0.29% | 0.51% | 4.0% |
| 5 | 0.18 | 0.62 | 0.27% | 0.45% | 3.5% |
| 10 | 0.19 | 0.58 | 0.29% | 0.41% | 3.2% |
| 20 | 0.23 | 0.59 | 0.37% | 0.37% | 2.9% |
| 40 | 0.32 | 0.64 | 0.55% | 0.34% | 2.7% |
| 60 | 0.38 | 0.68 | 0.67% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.52 | 0.50 | 0.50 | 0.50 | 0.50 | 0.49 | 0.48 | 0.47 | 0.46 | 0.46 | 0.47 | 0.46 | 0.46 | 0.44 | 0.44 | 0.45 | 0.45 | 0.45 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.44 | 1.92 | 1.21 | 1.92 | 1.21 | 1.01 | 0.60 |
| 2014 | 0.25 | 0.90 | -0.32 | 0.90 | -0.32 | 2.21 | 1.63 |
| 2015 | 0.94 | 1.90 | 1.16 | 1.90 | 1.16 | 1.56 | 1.20 |
| 2016 | 0.07 | -1.90 | -2.69 | -1.90 | -2.69 | -2.15 | -2.49 |
| 2017 | 0.73 | 1.89 | 1.02 | 1.89 | 1.02 | 2.21 | 1.81 |
| 2018 | 0.59 | 1.66 | 0.84 | 1.66 | 0.84 | 1.50 | 1.12 |
| 2019 | 0.23 | -0.16 | -0.81 | -0.16 | -0.81 | -0.72 | -1.05 |
| 2020 | 0.67 | 0.92 | 0.47 | 0.92 | 0.47 | 0.71 | 0.50 |
| 2021 | 0.92 | 1.67 | 1.02 | 1.67 | 1.02 | 1.63 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: -26% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.31% against 1.25%).
- Against the market: long side 1.36% a year (Sharpe 0.87), short side -0.12% (Sharpe -0.08; positive = its names lagged the market); long share 110%. Raw: long 7.55%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.25% | 0.45 | 0.23 |
| mid | 37% | 0.46% | 0.67 | 0.28 |
| high | 43% | 0.54% | 0.68 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.079% | 6.3% | 1085 |
| SONC@2004-01-02 |  | -0.062% | -5.0% | 1215 |
| IHS@2005-11-11 | INFO | -0.057% | -4.5% | 1960 |
| SNX@2004-01-02 | SNX | 0.043% | 3.5% | 1989 |
| RHAT@2004-01-02 |  | 0.043% | 3.4% | 1455 |
| SCS@2004-01-02 | SCS | -0.036% | -2.9% | 2104 |
| MLHR@2004-01-02 | MLKN | 0.030% | 2.4% | 2081 |
| ESL@2004-01-02 |  | -0.029% | -2.3% | 1230 |
| FO@2004-01-02 |  | -0.027% | -2.2% | 216 |
| CAG@2004-01-02 | CAG | -0.027% | -2.1% | 2028 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.08592 | 5.7% | 0.4891% | 3.9% |  |
| 2013-06-21 | IHS@2005-11-11 | IHS | -0.08619 | -3.2% | 0.2743% | 2.2% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.11688 | -2.2% | -0.2587% | -2.1% |  |
| 2013-06-25 | IHS@2005-11-11 | IHS | -0.09023 | 2.9% | -0.2584% | -2.1% |  |
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.09512 | 2.5% | -0.2393% | -1.9% |  |
| 2013-06-20 | FO@2004-01-02 | BEAM | 0.06973 | -3.3% | -0.2304% | -1.9% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.07288 | -3.2% | -0.2300% | -1.8% |  |
| 2013-06-25 | ZQK@2004-01-02 | ZQK | -0.03947 | 5.7% | -0.2250% | -1.8% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.02181 | 10.2% | 0.2222% | 1.8% |  |
| 2013-06-20 | ADSK@2004-01-02 | ADSK | -0.08168 | -2.7% | 0.2174% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.51 | 0.87 |

## Trials

Trials in this window, every evaluation counted: **32,118**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
