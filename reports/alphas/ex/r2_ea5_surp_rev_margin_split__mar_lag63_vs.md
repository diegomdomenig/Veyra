# r2_ea5_surp_rev_margin_split__mar_lag63_vs

EA5: the EPS surprise split into a revenue part, actual EPS x (1 - consensus / actual revenue) / close[a-1], and a margin part, (actual EPS x consensus / actual revenue - consensus EPS) / close[a-1], each clipped at +-0.1 and z-scored over the releases of the trailing 252 sessions; only where actual and consensus EPS and revenue are positive; from the release's known session; score z(margin) of the release 63 sessions earlier, held 63 sessions from then, inverse-volatility sizing (__mar_lag63 in the sizing of the other forms).

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -16% / 12% / 23% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.58 |
| residual Sharpe after momentum and reversal | 0.49 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.55 |
| rank IC x 100 | 0.11 | 0.10 |
| IC t-stat | 1.90 | 1.50 |
| P&L t-stat, gross, unsmoothed | 1.55 | 2.01 |
| Sharpe, gross, best-net half-life | 0.32 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.03 |
| best-net half-life | 40 | 20 |
| style R² | 0.10 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.49** | 0.05 | -0.02 | 0.04 |
| unsmoothed (h0) | 0.49 | 0.49 | 0.05 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.03 | -0.08 | -0.03 | 0.05 | 0.04 | 0.15 | 0.00 | -0.13 | 0.11 | -0.04 | 0.02 | 0.09 | 0.07 | -0.03 | 0.10 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.49 | -0.40% | 0.78% | 6.2% |
| 2 | -0.24 | 0.42 | -0.30% | 0.59% | 4.7% |
| 5 | -0.24 | 0.36 | -0.30% | 0.52% | 4.1% |
| 10 | -0.21 | 0.34 | -0.27% | 0.47% | 3.7% |
| 20 | -0.17 | 0.34 | -0.22% | 0.43% | 3.4% |
| 40 | -0.15 | 0.32 | -0.20% | 0.39% | 3.1% |
| 60 | -0.17 | 0.28 | -0.22% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.11 | 0.11 | 0.09 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.87 | 0.53 | 0.87 | 0.53 | 0.11 | -0.09 |
| 2013 | 0.22 | 0.81 | -0.43 | 0.81 | -0.43 | 1.82 | 1.04 |
| 2014 | 0.15 | 1.22 | -0.08 | 1.22 | -0.08 | 1.33 | 0.58 |
| 2015 | 0.06 | 0.63 | -0.61 | 0.63 | -0.61 | 0.58 | -0.07 |
| 2016 | 0.17 | -0.27 | -1.28 | -0.27 | -1.28 | -0.65 | -1.30 |
| 2017 | 0.33 | 1.12 | -0.30 | 1.12 | -0.30 | 1.11 | 0.36 |
| 2018 | 0.13 | 0.12 | -1.12 | 0.12 | -1.12 | -0.24 | -0.92 |
| 2019 | -0.20 | -0.68 | -1.84 | -0.68 | -1.84 | -0.39 | -1.07 |
| 2020 | -0.21 | -0.27 | -1.01 | -0.27 | -1.01 | -0.77 | -1.25 |
| 2021 | 0.40 | 1.43 | 0.80 | 1.43 | 0.80 | 1.20 | 0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: -16% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.57% against 0.62%).
- Against the market: long side 0.25% a year (Sharpe 0.14), short side 0.36% (Sharpe 0.22; positive = its names lagged the market); long share 41%. Raw: long 7.41%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.51% | 0.63 | 0.30 |
| mid | 33% | 0.21% | 0.25 | 0.31 |
| high | -16% | -0.10% | -0.16 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TITN@2007-12-06 | TITN | 0.071% | 11.4% | 538 |
| ALOG@2004-01-02 |  | 0.071% | 11.4% | 1352 |
| MIND@2004-01-02 | MIND | 0.052% | 8.4% | 104 |
| VRNT@2004-01-02 | VRNT | -0.045% | -7.3% | 2044 |
| CMTL@2004-01-02 | CMTL | 0.044% | 7.0% | 1338 |
| FDS@2004-01-02 | FDS | -0.043% | -6.9% | 2234 |
| COO@2004-01-02 | COO | -0.037% | -6.0% | 2191 |
| SNX@2004-01-02 | SNX | 0.033% | 5.2% | 2170 |
| MWD@2004-01-02 | MS | 0.030% | 4.8% | 2302 |
| CBSH@2004-01-02 | CBSH | -0.030% | -4.8% | 2210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-10 | TITN@2007-12-06 | TITN | -0.04138 | -23.5% | 0.9709% | 15.7% |  |
| 2012-09-14 | ALOG@2004-01-02 | ALOG | 0.05847 | 16.3% | 0.9504% | 15.3% |  |
| 2012-09-14 | FNSR@2004-01-02 | FNSR | 0.08446 | 5.5% | 0.4677% | 7.5% |  |
| 2012-09-20 | FNSR@2004-01-02 | FNSR | 0.07439 | -5.6% | -0.4192% | -6.8% |  |
| 2012-09-10 | MIND@2004-01-02 | MIND | -0.11409 | 3.6% | -0.4129% | -6.7% |  |
| 2012-09-11 | COO@2004-01-02 | COO | -0.21207 | 1.7% | -0.3625% | -5.8% |  |
| 2012-09-10 | VRNT@2004-01-02 | VRNT | 0.12785 | -2.6% | -0.3361% | -5.4% |  |
| 2012-09-24 | FNSR@2004-01-02 | FNSR | 0.04849 | -6.2% | -0.2992% | -4.8% |  |
| 2012-10-10 | HRB@2004-01-02 | HRB | -0.05427 | -5.4% | 0.2926% | 4.7% |  |
| 2012-09-13 | FNSR@2004-01-02 | FNSR | 0.07137 | 3.5% | 0.2511% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.22 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **40,980**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
