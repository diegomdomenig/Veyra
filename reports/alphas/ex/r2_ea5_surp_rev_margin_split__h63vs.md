# r2_ea5_surp_rev_margin_split__h63vs

EA5: the EPS surprise split into a revenue part, actual EPS x (1 - consensus / actual revenue) / close[a-1], and a margin part, (actual EPS x consensus / actual revenue - consensus EPS) / close[a-1], each clipped at +-0.1 and z-scored over the releases of the trailing 252 sessions; only where actual and consensus EPS and revenue are positive; from the release's known session; score z(rev) + 0.25 z(margin), held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -101% / 11% / 18% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 3.08 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.61 |
| residual Sharpe after momentum and reversal | 0.34 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.61 |
| rank IC x 100 | 0.24 | 0.26 |
| IC t-stat | 3.08 | 3.23 |
| P&L t-stat, gross, unsmoothed | 1.34 | 1.77 |
| Sharpe, gross, best-net half-life | 0.31 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.34** | 0.13 | 0.00 | 0.21 |
| unsmoothed (h0) | 0.48 | 0.34 | 0.13 | 0.00 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.03 | -0.02 | 0.02 | 0.08 | 0.45 | -0.01 | 0.11 | 0.14 | -0.19 | -0.18 | -0.08 | -0.13 | 0.20 | 0.26 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.48 | -0.43% | 0.80% | 6.4% |
| 2 | -0.41 | 0.22 | -0.53% | 0.58% | 4.6% |
| 5 | -0.43 | 0.13 | -0.57% | 0.51% | 4.0% |
| 10 | -0.39 | 0.12 | -0.54% | 0.46% | 3.7% |
| 20 | -0.29 | 0.17 | -0.41% | 0.42% | 3.3% |
| 40 | -0.16 | 0.26 | -0.23% | 0.38% | 3.0% |
| 60 | -0.08 | 0.31 | -0.13% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.21 | 0.19 | 0.17 | 0.16 | 0.17 | 0.17 | 0.16 | 0.16 | 0.16 | 0.17 | 0.17 | 0.16 | 0.16 | 0.15 | 0.15 | 0.16 | 0.16 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | 0.42 | -0.11 | 0.42 | -0.11 | -0.06 | -0.32 |
| 2013 | 0.36 | 2.14 | 0.84 | 2.14 | 0.84 | 1.60 | 0.93 |
| 2014 | 0.24 | 1.18 | -0.20 | 1.18 | -0.20 | 1.86 | 1.22 |
| 2015 | 0.85 | 2.00 | 1.25 | 2.00 | 1.25 | 1.59 | 1.22 |
| 2016 | 0.06 | -1.72 | -2.60 | -1.72 | -2.60 | -2.10 | -2.47 |
| 2017 | 0.61 | 2.37 | 1.30 | 2.37 | 1.30 | 2.31 | 1.81 |
| 2018 | 0.00 | -0.03 | -1.11 | -0.03 | -1.11 | -0.74 | -1.30 |
| 2019 | -0.38 | -1.57 | -2.51 | -1.57 | -2.51 | -1.26 | -1.77 |
| 2020 | 0.11 | -0.66 | -1.33 | -0.66 | -1.33 | -0.41 | -0.75 |
| 2021 | 0.56 | 1.69 | 1.01 | 1.69 | 1.01 | 1.74 | 1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: -101% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.60% against 0.61%).
- Against the market: long side 0.70% a year (Sharpe 0.39), short side -0.11% (Sharpe -0.06; positive = its names lagged the market); long share 118%. Raw: long 8.35%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.23% | 0.31 | 0.29 |
| mid | 69% | 0.42% | 0.58 | 0.32 |
| high | -6% | -0.04% | -0.06 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.131% | 21.6% | 2041 |
| WOR@2004-01-02 | WOR | 0.064% | 10.5% | 2157 |
| APOL@2004-01-02 |  | -0.045% | -7.5% | 906 |
| ALOG@2004-01-02 |  | -0.038% | -6.3% | 1415 |
| SVU@2004-01-02 | SVU | -0.038% | -6.2% | 932 |
| TITN@2007-12-06 | TITN | 0.037% | 6.1% | 538 |
| ABM@2004-01-02 | ABM | 0.037% | 6.0% | 1987 |
| HRB@2004-01-02 | HRB | -0.036% | -5.9% | 626 |
| SPR@2006-11-21 | SPR | 0.035% | 5.9% | 1783 |
| VRNT@2004-01-02 | VRNT | -0.035% | -5.8% | 2107 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.14170 | 5.6% | 0.7898% | 13.0% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.07231 | -6.4% | -0.4617% | -7.6% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05521 | 7.3% | 0.4037% | 6.7% |  |
| 2012-06-19 | VRNT@2004-01-02 | VRNT | 0.11296 | 3.5% | 0.3927% | 6.5% |  |
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.10860 | -3.5% | -0.3800% | -6.3% |  |
| 2012-06-15 | ALOG@2004-01-02 | ALOG | -0.12977 | 2.7% | -0.3510% | -5.8% |  |
| 2012-06-21 | ALOG@2004-01-02 | ALOG | -0.08218 | -4.2% | 0.3455% | 5.7% |  |
| 2012-06-19 | TITN@2007-12-06 | TITN | 0.07022 | 4.8% | 0.3404% | 5.6% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | 0.02328 | -13.8% | -0.3203% | -5.3% |  |
| 2012-06-29 | WOR@2004-01-02 | WOR | 0.04779 | 6.7% | 0.3188% | 5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.32 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **39,174**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
