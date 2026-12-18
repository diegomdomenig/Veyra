# r2_ea5_surp_rev_margin_split__rev_h63vs

EA5: the EPS surprise split into a revenue part, actual EPS x (1 - consensus / actual revenue) / close[a-1], and a margin part, (actual EPS x consensus / actual revenue - consensus EPS) / close[a-1], each clipped at +-0.1 and z-scored over the releases of the trailing 252 sessions; only where actual and consensus EPS and revenue are positive; from the release's known session; score z(rev) alone, held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -76% / 11% / 18% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 3.56 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.57 |
| residual Sharpe after momentum and reversal | 0.33 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.59 |
| rank IC x 100 | 0.26 | 0.28 |
| IC t-stat | 3.56 | 3.54 |
| P&L t-stat, gross, unsmoothed | 1.36 | 1.63 |
| Sharpe, gross, best-net half-life | 0.32 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.33** | 0.13 | 0.00 | 0.25 |
| unsmoothed (h0) | 0.49 | 0.33 | 0.13 | 0.00 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.08 | -0.00 | -0.01 | 0.08 | 0.48 | -0.02 | 0.18 | 0.14 | -0.22 | -0.22 | -0.13 | -0.18 | 0.26 | 0.29 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.49 | -0.44% | 0.79% | 6.3% |
| 2 | -0.42 | 0.24 | -0.52% | 0.57% | 4.6% |
| 5 | -0.43 | 0.15 | -0.55% | 0.50% | 4.0% |
| 10 | -0.39 | 0.13 | -0.52% | 0.46% | 3.6% |
| 20 | -0.30 | 0.18 | -0.41% | 0.41% | 3.3% |
| 40 | -0.17 | 0.26 | -0.24% | 0.37% | 3.0% |
| 60 | -0.10 | 0.32 | -0.14% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.23 | 0.21 | 0.19 | 0.19 | 0.18 | 0.19 | 0.18 | 0.18 | 0.18 | 0.19 | 0.19 | 0.18 | 0.18 | 0.17 | 0.16 | 0.17 | 0.18 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | 0.45 | -0.09 | 0.45 | -0.09 | -0.10 | -0.36 |
| 2013 | 0.29 | 1.29 | -0.11 | 1.29 | -0.11 | 1.20 | 0.47 |
| 2014 | 0.20 | 1.15 | -0.34 | 1.15 | -0.34 | 1.48 | 0.77 |
| 2015 | 0.83 | 2.16 | 1.37 | 2.16 | 1.37 | 1.84 | 1.43 |
| 2016 | -0.02 | -2.18 | -3.08 | -2.18 | -3.08 | -2.39 | -2.78 |
| 2017 | 0.60 | 2.06 | 0.99 | 2.06 | 0.99 | 2.45 | 1.94 |
| 2018 | 0.09 | 0.69 | -0.46 | 0.69 | -0.46 | -0.35 | -0.92 |
| 2019 | -0.06 | -0.80 | -1.69 | -0.80 | -1.69 | -0.90 | -1.38 |
| 2020 | 0.19 | -0.45 | -1.14 | -0.45 | -1.14 | -0.23 | -0.56 |
| 2021 | 0.58 | 1.63 | 0.83 | 1.63 | 0.83 | 1.97 | 1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: -76% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.61% against 0.59%).
- Against the market: long side 0.71% a year (Sharpe 0.38), short side -0.13% (Sharpe -0.07; positive = its names lagged the market); long share 123%. Raw: long 8.36%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.24% | 0.34 | 0.29 |
| mid | 68% | 0.40% | 0.57 | 0.31 |
| high | -9% | -0.06% | -0.09 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.131% | 22.2% | 2041 |
| WOR@2004-01-02 | WOR | 0.060% | 10.2% | 2157 |
| SVU@2004-01-02 | SVU | -0.042% | -7.1% | 932 |
| ALOG@2004-01-02 |  | -0.040% | -6.8% | 1415 |
| APOL@2004-01-02 |  | -0.040% | -6.8% | 906 |
| TITN@2007-12-06 | TITN | 0.039% | 6.7% | 538 |
| HRB@2004-01-02 | HRB | -0.037% | -6.2% | 626 |
| ABM@2004-01-02 | ABM | 0.036% | 6.0% | 1987 |
| MFC@2004-01-02 | MFC | 0.034% | 5.7% | 1106 |
| AZZ@2004-01-02 | AZZ | -0.032% | -5.5% | 2011 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.14320 | 5.6% | 0.7982% | 13.5% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.07523 | -6.4% | -0.4804% | -8.1% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05725 | 7.3% | 0.4186% | 7.1% |  |
| 2012-06-19 | VRNT@2004-01-02 | VRNT | 0.11269 | 3.5% | 0.3918% | 6.6% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | 0.02716 | -13.8% | -0.3736% | -6.3% |  |
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.10618 | -3.5% | -0.3715% | -6.3% |  |
| 2012-06-15 | ALOG@2004-01-02 | ALOG | -0.12778 | 2.7% | -0.3456% | -5.9% |  |
| 2012-06-19 | TITN@2007-12-06 | TITN | 0.07127 | 4.8% | 0.3455% | 5.9% |  |
| 2012-06-21 | ALOG@2004-01-02 | ALOG | -0.08009 | -4.2% | 0.3367% | 5.7% |  |
| 2012-06-29 | WOR@2004-01-02 | WOR | 0.04950 | 6.7% | 0.3301% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.31 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **39,216**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
