# r2_ea5_surp_rev_margin_split__rz2_o63vs

EA5 revenue part alone in percent, own-scaled (EA4's rz) on the releases of __pct, held 63 sessions, inverse-volatility sizing (the weights-(1, 0) point).

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -33% / 11% / -1% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.96 |
| IC t-stat (Newey-West, 10 lags) | 5.37 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0063 / 5.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / 0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.66 |
| residual Sharpe after momentum and reversal | 0.89 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.69 |
| rank IC x 100 | 0.45 | 0.48 |
| IC t-stat | 5.37 | 5.34 |
| P&L t-stat, gross, unsmoothed | 2.64 | 2.01 |
| Sharpe, gross, best-net half-life | 0.71 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.89** | 0.20 | 0.00 | 0.48 |
| unsmoothed (h0) | 0.91 | 0.89 | 0.20 | 0.00 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | 0.22 | 0.05 | -0.05 | 0.09 | 0.67 | -0.04 | 0.41 | 0.08 | -0.39 | -0.35 | -0.30 | -0.29 | 0.40 | 0.58 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.91 | 0.25% | 0.71% | 5.6% |
| 2 | 0.15 | 0.70 | 0.19% | 0.51% | 4.0% |
| 5 | 0.12 | 0.61 | 0.16% | 0.44% | 3.5% |
| 10 | 0.13 | 0.57 | 0.18% | 0.40% | 3.2% |
| 20 | 0.19 | 0.58 | 0.27% | 0.37% | 2.9% |
| 40 | 0.31 | 0.66 | 0.48% | 0.33% | 2.6% |
| 60 | 0.39 | 0.71 | 0.62% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.42 | 0.41 | 0.39 | 0.39 | 0.39 | 0.39 | 0.39 | 0.38 | 0.37 | 0.38 | 0.38 | 0.38 | 0.37 | 0.36 | 0.36 | 0.36 | 0.36 | 0.37 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.37 | 1.89 | 1.10 | 1.89 | 1.10 | 1.03 | 0.59 |
| 2014 | 0.20 | 1.04 | -0.24 | 1.04 | -0.24 | 2.17 | 1.57 |
| 2015 | 0.83 | 1.95 | 1.19 | 1.95 | 1.19 | 1.79 | 1.42 |
| 2016 | 0.04 | -1.60 | -2.46 | -1.60 | -2.46 | -1.88 | -2.24 |
| 2017 | 0.72 | 2.12 | 1.24 | 2.12 | 1.24 | 2.36 | 1.96 |
| 2018 | 0.60 | 1.57 | 0.69 | 1.57 | 0.69 | 1.03 | 0.61 |
| 2019 | 0.09 | -0.56 | -1.28 | -0.56 | -1.28 | -0.90 | -1.26 |
| 2020 | 0.48 | 0.90 | 0.38 | 0.90 | 0.38 | 0.66 | 0.42 |
| 2021 | 0.72 | 1.80 | 1.09 | 1.80 | 1.09 | 1.80 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: -33% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.21% against 1.17%).
- Against the market: long side 1.25% a year (Sharpe 0.66), short side -0.09% (Sharpe -0.05; positive = its names lagged the market); long share 108%. Raw: long 7.63%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.26% | 0.50 | 0.23 |
| mid | 33% | 0.39% | 0.62 | 0.27 |
| high | 45% | 0.53% | 0.72 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.117% | 10.0% | 1085 |
| SONC@2004-01-02 |  | -0.088% | -7.5% | 1215 |
| IHS@2005-11-11 | INFO | -0.073% | -6.2% | 1957 |
| ESL@2004-01-02 |  | -0.070% | -5.9% | 1225 |
| RHAT@2004-01-02 |  | 0.069% | 5.9% | 1389 |
| PKE@2004-01-02 | PKE | -0.045% | -3.8% | 64 |
| AYI@2004-01-02 | AYI | 0.043% | 3.7% | 2086 |
| CAG@2004-01-02 | CAG | -0.037% | -3.2% | 2028 |
| GIS@2004-01-02 | GIS | 0.034% | 2.9% | 2085 |
| CONN@2004-01-02 | CONN | 0.033% | 2.8% | 1153 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.13387 | 2.5% | -0.3368% | -2.9% |  |
| 2013-07-05 | SONC@2004-01-02 | SONC | -0.07885 | 4.0% | -0.3129% | -2.7% |  |
| 2013-06-27 | RHAT@2004-01-02 | RHT | 0.08499 | 3.6% | 0.3052% | 2.6% |  |
| 2013-06-26 | BOBE@2004-01-02 | BOBE | 0.13387 | 2.0% | 0.2612% | 2.2% |  |
| 2013-06-27 | BOBE@2004-01-02 | BOBE | 0.14976 | 1.6% | 0.2415% | 2.1% |  |
| 2013-07-11 | RHAT@2004-01-02 | RHT | 0.04841 | 4.6% | 0.2244% | 1.9% |  |
| 2013-06-27 | IHS@2005-11-11 | IHS | -0.10244 | 2.2% | -0.2226% | -1.9% |  |
| 2013-06-26 | RHAT@2004-01-02 | RHT | 0.09916 | 2.0% | 0.2011% | 1.7% |  |
| 2013-07-08 | ALOG@2004-01-02 | ALOG | -0.04150 | -4.7% | 0.1950% | 1.7% |  |
| 2013-07-01 | BOBE@2004-01-02 | BOBE | 0.10362 | 1.9% | 0.1941% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.40 | 0.73 |

## Trials

Trials in this window, every evaluation counted: **40,112**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
