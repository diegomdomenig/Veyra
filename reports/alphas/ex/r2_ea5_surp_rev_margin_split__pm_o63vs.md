# r2_ea5_surp_rev_margin_split__pm_o63vs

EA5 blend: this release's percent split (rz + 0.25 msz, own scales) plus 0.5 x the previous release's own-scaled margin surprise (0 where it has none), held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -41% / 11% / -5% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 2.08 |
| IC t-stat (Newey-West, 10 lags) | 5.68 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 5.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.70 |
| residual Sharpe after momentum and reversal | 0.91 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.72 |
| rank IC x 100 | 0.49 | 0.51 |
| IC t-stat | 5.68 | 5.34 |
| P&L t-stat, gross, unsmoothed | 2.70 | 2.10 |
| Sharpe, gross, best-net half-life | 0.80 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.91** | 0.20 | 0.00 | 0.48 |
| unsmoothed (h0) | 0.93 | 0.91 | 0.20 | 0.00 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.17 | 0.05 | -0.03 | 0.06 | 0.66 | -0.01 | 0.39 | 0.10 | -0.39 | -0.35 | -0.28 | -0.29 | 0.36 | 0.55 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.93 | 0.30% | 0.71% | 5.6% |
| 2 | 0.21 | 0.75 | 0.29% | 0.50% | 4.0% |
| 5 | 0.20 | 0.68 | 0.28% | 0.44% | 3.5% |
| 10 | 0.22 | 0.65 | 0.31% | 0.40% | 3.2% |
| 20 | 0.28 | 0.67 | 0.41% | 0.36% | 2.9% |
| 40 | 0.39 | 0.74 | 0.61% | 0.33% | 2.6% |
| 60 | 0.47 | 0.80 | 0.75% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.46 | 0.45 | 0.42 | 0.42 | 0.43 | 0.42 | 0.42 | 0.41 | 0.41 | 0.41 | 0.42 | 0.41 | 0.39 | 0.40 | 0.40 | 0.40 | 0.39 | 0.40 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.20 | 1.75 | 0.91 | 1.75 | 0.91 | 0.64 | 0.21 |
| 2014 | 0.29 | 0.82 | -0.42 | 0.82 | -0.42 | 1.85 | 1.28 |
| 2015 | 0.85 | 1.99 | 1.25 | 1.99 | 1.25 | 1.92 | 1.57 |
| 2016 | 0.03 | -1.37 | -2.20 | -1.37 | -2.20 | -1.69 | -2.05 |
| 2017 | 0.74 | 2.31 | 1.46 | 2.31 | 1.46 | 2.34 | 1.95 |
| 2018 | 0.69 | 1.80 | 0.98 | 1.80 | 0.98 | 1.39 | 0.99 |
| 2019 | 0.12 | -0.52 | -1.27 | -0.52 | -1.27 | -0.72 | -1.08 |
| 2020 | 0.55 | 0.78 | 0.28 | 0.78 | 0.28 | 0.88 | 0.64 |
| 2021 | 0.80 | 1.78 | 1.07 | 1.78 | 1.07 | 1.82 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: -41% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.24% against 1.22%).
- Against the market: long side 1.26% a year (Sharpe 0.67), short side -0.06% (Sharpe -0.03; positive = its names lagged the market); long share 105%. Raw: long 7.64%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.33% | 0.63 | 0.23 |
| mid | 32% | 0.39% | 0.60 | 0.27 |
| high | 41% | 0.50% | 0.67 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.137% | 11.2% | 1085 |
| ESL@2004-01-02 |  | -0.099% | -8.1% | 1225 |
| SONC@2004-01-02 |  | -0.098% | -8.0% | 1215 |
| RHAT@2004-01-02 |  | 0.092% | 7.5% | 1389 |
| PKE@2004-01-02 | PKE | -0.057% | -4.7% | 64 |
| CONN@2004-01-02 | CONN | 0.054% | 4.4% | 1153 |
| CAG@2004-01-02 | CAG | -0.044% | -3.6% | 2028 |
| IHS@2005-11-11 | INFO | -0.043% | -3.5% | 1957 |
| BBBY@2004-01-02 | BBBY | -0.038% | -3.1% | 1870 |
| GIS@2004-01-02 | GIS | 0.032% | 2.6% | 2085 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-27 | RHAT@2004-01-02 | RHT | 0.11306 | 3.6% | 0.4059% | 3.3% |  |
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.15426 | 2.5% | -0.3881% | -3.2% |  |
| 2013-07-05 | SONC@2004-01-02 | SONC | -0.09679 | 4.0% | -0.3840% | -3.1% |  |
| 2013-06-26 | BOBE@2004-01-02 | BOBE | 0.15426 | 2.0% | 0.3010% | 2.5% |  |
| 2013-06-27 | BOBE@2004-01-02 | BOBE | 0.18285 | 1.6% | 0.2949% | 2.4% |  |
| 2013-07-11 | RHAT@2004-01-02 | RHT | 0.05970 | 4.6% | 0.2767% | 2.3% |  |
| 2013-06-26 | RHAT@2004-01-02 | RHT | 0.13536 | 2.0% | 0.2745% | 2.2% |  |
| 2013-07-01 | BOBE@2004-01-02 | BOBE | 0.12279 | 1.9% | 0.2300% | 1.9% |  |
| 2013-07-02 | BOBE@2004-01-02 | BOBE | 0.11637 | 1.9% | 0.2188% | 1.8% |  |
| 2013-07-01 | SONC@2004-01-02 | SONC | -0.12279 | 1.6% | -0.2025% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.47 | 0.73 |

## Trials

Trials in this window, every evaluation counted: **41,148**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
