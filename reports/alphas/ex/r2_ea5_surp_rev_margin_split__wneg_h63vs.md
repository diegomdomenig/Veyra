# r2_ea5_surp_rev_margin_split__wneg_h63vs

EA5: the EPS surprise split into a revenue part, actual EPS x (1 - consensus / actual revenue) / close[a-1], and a margin part, (actual EPS x consensus / actual revenue - consensus EPS) / close[a-1], each clipped at +-0.1 and z-scored over the releases of the trailing 252 sessions; only where actual and consensus EPS and revenue are positive; from the release's known session; score z(rev) - 0.5 z(margin), held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.17 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 11% / 26% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.90 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 3.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / -0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.27 |
| residual Sharpe after momentum and reversal | 0.17 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.30 |
| rank IC x 100 | 0.14 | 0.17 |
| IC t-stat | 2.90 | 3.12 |
| P&L t-stat, gross, unsmoothed | 1.04 | 0.80 |
| Sharpe, gross, best-net half-life | 0.14 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.34 | **0.17** | 0.08 | 0.02 | 0.12 |
| unsmoothed (h0) | 0.34 | 0.17 | 0.08 | 0.02 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | 0.12 | 0.02 | -0.05 | 0.01 | 0.31 | -0.06 | 0.23 | 0.06 | -0.17 | -0.18 | -0.14 | -0.19 | 0.27 | 0.17 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.34 | -0.69% | 0.80% | 6.4% |
| 2 | -0.56 | 0.22 | -0.59% | 0.58% | 4.6% |
| 5 | -0.53 | 0.16 | -0.57% | 0.51% | 4.0% |
| 10 | -0.50 | 0.14 | -0.55% | 0.46% | 3.7% |
| 20 | -0.47 | 0.12 | -0.53% | 0.42% | 3.3% |
| 40 | -0.41 | 0.13 | -0.47% | 0.38% | 3.0% |
| 60 | -0.38 | 0.14 | -0.44% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.14 | 0.11 | 0.13 | 0.13 | 0.12 | 0.12 | 0.13 | 0.14 | 0.14 | 0.13 | 0.14 | 0.15 | 0.15 | 0.14 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 0.93 | 0.36 | 0.93 | 0.36 | 0.49 | 0.22 |
| 2013 | 0.07 | -0.73 | -2.28 | -0.73 | -2.28 | -0.42 | -1.31 |
| 2014 | 0.14 | 0.83 | -0.71 | 0.83 | -0.71 | 0.15 | -0.70 |
| 2015 | 0.21 | 0.82 | -0.63 | 0.82 | -0.63 | 1.42 | 0.66 |
| 2016 | -0.12 | -1.92 | -3.13 | -1.92 | -3.13 | -1.95 | -2.55 |
| 2017 | 0.18 | 0.45 | -1.01 | 0.45 | -1.01 | 1.76 | 0.95 |
| 2018 | 0.14 | 1.42 | 0.11 | 1.42 | 0.11 | 0.32 | -0.36 |
| 2019 | 0.41 | 0.55 | -0.54 | 0.55 | -0.54 | -0.63 | -1.22 |
| 2020 | 0.10 | 0.01 | -0.73 | 0.01 | -0.73 | -0.04 | -0.45 |
| 2021 | 0.25 | 0.99 | -0.11 | 0.99 | -0.11 | 0.61 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.34

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.38% against 0.35%).
- Against the market: long side 0.58% a year (Sharpe 0.33), short side -0.23% (Sharpe -0.13; positive = its names lagged the market); long share 164%. Raw: long 8.23%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | 0.36% | 0.49 | 0.30 |
| mid | 46% | 0.16% | 0.23 | 0.31 |
| high | -47% | -0.17% | -0.28 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.116% | 32.8% | 2041 |
| WOR@2004-01-02 | WOR | 0.065% | 18.5% | 2157 |
| SVU@2004-01-02 | SVU | -0.056% | -15.8% | 932 |
| ALOG@2004-01-02 |  | -0.047% | -13.3% | 1415 |
| TITN@2007-12-06 | TITN | 0.039% | 11.0% | 538 |
| LNN@2004-01-02 | LNN | 0.038% | 10.8% | 2190 |
| ABM@2004-01-02 | ABM | 0.038% | 10.6% | 1987 |
| HRB@2004-01-02 | HRB | -0.034% | -9.7% | 626 |
| MIND@2004-01-02 | MIND | -0.034% | -9.5% | 104 |
| ADBE@2004-01-02 | ADBE | -0.034% | -9.5% | 2368 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.12986 | 5.6% | 0.7238% | 20.5% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.08544 | -6.4% | -0.5456% | -15.5% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | 0.03368 | -13.8% | -0.4633% | -13.1% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.06039 | 7.3% | 0.4416% | 12.5% |  |
| 2012-06-19 | TITN@2007-12-06 | TITN | 0.08082 | 4.8% | 0.3918% | 11.1% |  |
| 2012-06-15 | ALOG@2004-01-02 | ALOG | -0.13676 | 2.7% | -0.3699% | -10.5% |  |
| 2012-06-22 | TITN@2007-12-06 | TITN | 0.07019 | 5.0% | 0.3511% | 10.0% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.07649 | 4.6% | -0.3499% | -9.9% |  |
| 2012-06-13 | TITN@2007-12-06 | TITN | 0.09970 | -3.5% | -0.3479% | -9.9% |  |
| 2012-06-29 | WOR@2004-01-02 | WOR | 0.05193 | 6.7% | 0.3463% | 9.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.09 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **39,314**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
