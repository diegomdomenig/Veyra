# r2_ea5_surp_rev_margin_split__mar_lag63

EA5: the EPS surprise split into a revenue part, actual EPS x (1 - consensus / actual revenue) / close[a-1], and a margin part, (actual EPS x consensus / actual revenue - consensus EPS) / close[a-1], each clipped at +-0.1 and z-scored over the releases of the trailing 252 sessions; only where actual and consensus EPS and revenue are positive; from the release's known session; score z(margin) of the release 63 sessions earlier, held 63 sessions from then (months 4-6; the catalogue predicts a reversal, a negative Sharpe).

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 13% / 33% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.59 |
| residual Sharpe after momentum and reversal | 0.48 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.54 |
| rank IC x 100 | 0.11 | 0.10 |
| IC t-stat | 1.90 | 1.50 |
| P&L t-stat, gross, unsmoothed | 1.56 | 2.13 |
| Sharpe, gross, best-net half-life | 0.27 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.08 |
| best-net half-life | 40 | 2 |
| style R² | 0.11 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.48** | 0.06 | -0.03 | 0.05 |
| unsmoothed (h0) | 0.48 | 0.48 | 0.06 | -0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | -0.09 | -0.02 | 0.05 | 0.04 | 0.18 | 0.02 | -0.10 | 0.12 | -0.07 | 0.00 | 0.08 | 0.06 | -0.03 | 0.11 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.48 | -0.31% | 0.76% | 6.0% |
| 2 | -0.16 | 0.40 | -0.23% | 0.56% | 4.4% |
| 5 | -0.18 | 0.33 | -0.25% | 0.48% | 3.8% |
| 10 | -0.16 | 0.29 | -0.24% | 0.43% | 3.4% |
| 20 | -0.12 | 0.30 | -0.18% | 0.38% | 3.0% |
| 40 | -0.11 | 0.27 | -0.17% | 0.34% | 2.7% |
| 60 | -0.14 | 0.23 | -0.21% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.11 | 0.11 | 0.09 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.54 | 0.20 | 0.54 | 0.20 | -0.15 | -0.34 |
| 2013 | 0.22 | 0.31 | -0.72 | 0.31 | -0.72 | 1.12 | 0.50 |
| 2014 | 0.15 | 1.39 | 0.33 | 1.39 | 0.33 | 1.33 | 0.74 |
| 2015 | 0.06 | 1.08 | 0.12 | 1.08 | 0.12 | 0.78 | 0.30 |
| 2016 | 0.17 | 0.07 | -0.72 | 0.07 | -0.72 | -0.63 | -1.09 |
| 2017 | 0.33 | 0.67 | -0.38 | 0.67 | -0.38 | 0.97 | 0.44 |
| 2018 | 0.13 | 0.16 | -0.88 | 0.16 | -0.88 | -0.60 | -1.12 |
| 2019 | -0.20 | -0.64 | -1.55 | -0.64 | -1.55 | -0.49 | -1.02 |
| 2020 | -0.21 | 0.17 | -0.49 | 0.17 | -0.49 | -0.29 | -0.70 |
| 2021 | 0.40 | 1.18 | 0.66 | 1.18 | 0.66 | 1.18 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: -20% of the gross P&L (13% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.60% against 0.68%).
- Against the market: long side 0.23% a year (Sharpe 0.15), short side 0.44% (Sharpe 0.31; positive = its names lagged the market); long share 34%. Raw: long 7.39%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 0.54% | 0.60 | 0.31 |
| mid | 42% | 0.29% | 0.30 | 0.31 |
| high | -22% | -0.15% | -0.21 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MIND@2004-01-02 | MIND | 0.065% | 9.6% | 104 |
| TITN@2007-12-06 | TITN | 0.064% | 9.5% | 538 |
| ALOG@2004-01-02 |  | 0.059% | 8.6% | 1352 |
| VRNT@2004-01-02 | VRNT | -0.045% | -6.7% | 2044 |
| STMP@2004-01-02 |  | 0.045% | 6.6% | 2032 |
| COO@2004-01-02 | COO | -0.039% | -5.8% | 2191 |
| CMTL@2004-01-02 | CMTL | 0.039% | 5.8% | 1338 |
| OFG@2004-01-02 | OFG | 0.039% | 5.7% | 2087 |
| SVU@2004-01-02 |  | -0.038% | -5.7% | 979 |
| ABFS@2004-01-02 | ARCB | 0.034% | 5.0% | 1770 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-10 | TITN@2007-12-06 | TITN | -0.04188 | -23.5% | 0.9827% | 14.5% |  |
| 2012-09-14 | ALOG@2004-01-02 | ALOG | 0.05185 | 16.3% | 0.8429% | 12.4% |  |
| 2012-09-14 | FNSR@2004-01-02 | FNSR | 0.08733 | 5.5% | 0.4836% | 7.1% |  |
| 2012-09-10 | MIND@2004-01-02 | MIND | -0.12098 | 3.6% | -0.4378% | -6.5% |  |
| 2012-09-20 | FNSR@2004-01-02 | FNSR | 0.07421 | -5.6% | -0.4182% | -6.2% |  |
| 2012-09-11 | COO@2004-01-02 | COO | -0.22434 | 1.7% | -0.3835% | -5.7% |  |
| 2012-09-10 | VRNT@2004-01-02 | VRNT | 0.13158 | -2.6% | -0.3459% | -5.1% |  |
| 2012-09-24 | FNSR@2004-01-02 | FNSR | 0.05135 | -6.2% | -0.3168% | -4.7% |  |
| 2012-09-13 | FNSR@2004-01-02 | FNSR | 0.07040 | 3.5% | 0.2477% | 3.7% |  |
| 2012-10-17 | APOL@2004-01-02 | APOL | 0.01053 | -22.2% | -0.2334% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.22 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **39,538**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
