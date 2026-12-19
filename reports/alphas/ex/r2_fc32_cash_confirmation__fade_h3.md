# r2_fc32_cash_confirmation__fade_h3

__fade (e x conf = |e| c) held 3 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.47** |
| Sharpe, gross, unsmoothed | 1.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.47 / 1.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.50 / 1.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 16% / -2% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 5.07 |
| IC t-stat (Newey-West, 10 lags) | 6.45 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0228 / 5.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 26% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.47 | 1.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.47 | 1.38 |
| residual Sharpe after momentum and reversal | 1.47 | 1.39 |
| Sharpe, gross, returns clipped at ±30% | 1.50 | 1.40 |
| rank IC x 100 | 0.71 | 0.72 |
| IC t-stat | 6.45 | 6.84 |
| P&L t-stat, gross, unsmoothed | 3.89 | 3.75 |
| Sharpe, gross, best-net half-life | 0.58 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.47 | **1.47** | 0.06 | -0.02 | 0.03 |
| unsmoothed (h0) | 1.47 | 1.47 | 0.06 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.14 | 0.04 | 0.01 | -0.00 | -0.06 | 0.44 | 0.02 | 0.23 | 0.08 | -0.20 | -0.23 | -0.03 | -0.15 | 0.29 | 0.28 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 1.47 | -0.96% | 3.47% | 27.5% |
| 2 | -0.28 | 1.09 | -0.43% | 2.04% | 16.2% |
| 5 | -0.55 | 0.68 | -0.82% | 1.72% | 13.6% |
| 10 | -0.71 | 0.50 | -1.02% | 1.59% | 12.6% |
| 20 | -0.62 | 0.36 | -0.91% | 1.22% | 9.6% |
| 40 | 0.07 | 0.49 | 0.12% | 0.44% | 3.5% |
| 60 | 0.19 | 0.58 | 0.32% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.39 | 0.31 | 0.25 | 0.24 | 0.08 | 0.06 | 0.02 | 0.10 | 0.23 | 0.11 | 0.08 | 0.01 | 0.10 | 0.11 | 0.17 | 0.08 | 0.07 | 0.02 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.75 | -1.66 | 0.75 | -1.66 | 1.24 | 0.81 |
| 2013 | 0.63 | 2.64 | -0.34 | 2.64 | -0.34 | 0.94 | 0.39 |
| 2014 | 0.11 | 1.72 | -0.94 | 1.72 | -0.94 | 0.95 | 0.40 |
| 2015 | 1.29 | 3.97 | 2.30 | 3.97 | 2.30 | 2.13 | 1.73 |
| 2016 | 0.98 | 1.93 | 0.22 | 1.93 | 0.22 | -1.31 | -1.68 |
| 2017 | 1.75 | 4.33 | 2.02 | 4.33 | 2.02 | 0.89 | 0.53 |
| 2018 | 1.31 | 1.78 | -0.46 | 1.78 | -0.46 | 2.31 | 1.92 |
| 2019 | 0.28 | -0.72 | -3.24 | -0.72 | -3.24 | -0.64 | -1.03 |
| 2020 | 0.47 | -0.57 | -1.91 | -0.57 | -1.91 | -1.40 | -1.72 |
| 2021 | -0.01 | 0.19 | -1.67 | 0.19 | -1.67 | 2.03 | 1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.47

- Top 1% of name-days: 28% of the gross P&L (16% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.50 (return a year 2.59% against 2.58%).
- Against the market: long side 2.11% a year (Sharpe 1.43), short side 0.47% (Sharpe 0.30; positive = its names lagged the market); long share 82%. Raw: long 2.79%, short -0.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.78% | 1.62 | 0.08 |
| mid | 10% | 0.25% | 0.25 | 0.08 |
| high | 21% | 0.54% | 0.51 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLB@2004-01-02 | CLB | -0.165% | -6.4% | 90 |
| HAL@2004-01-02 | HAL | 0.113% | 4.4% | 92 |
| CREE@2004-01-02 | WOLF | -0.084% | -3.3% | 49 |
| ENTA@2013-03-21 | ENTA | 0.070% | 2.7% | 60 |
| ACXM@2004-01-02 | RAMP | -0.064% | -2.5% | 87 |
| KNDI@2008-03-18 | KNDI | 0.063% | 2.4% | 37 |
| SLAB@2004-01-02 | SLAB | 0.063% | 2.4% | 104 |
| VSAT@2004-01-02 | VSAT | 0.062% | 2.4% | 81 |
| GEVA@2011-11-04 | GEVA | -0.062% | -2.4% | 24 |
| HAYN@2007-03-20 | HAYN | -0.061% | -2.4% | 61 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-29 | HAL@2004-01-02 | HAL | 0.06408 | 15.8% | 1.0096% | 3.9% |  |
| 2020-04-29 | CLB@2004-01-02 | CLB | -0.04122 | 16.4% | -0.6768% | -2.6% |  |
| 2020-04-29 | TCBI@2004-01-02 | TCBI | 0.06039 | 11.0% | 0.6615% | 2.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00576 | 112.2% | -0.6457% | -2.5% |  |
| 2020-04-28 | CLB@2004-01-02 | CLB | -0.06109 | 9.2% | -0.5593% | -2.2% |  |
| 2020-04-29 | HRIw@2016-06-20 | HRI | -0.02897 | 18.9% | -0.5462% | -2.1% |  |
| 2015-10-28 | CAB@2004-06-25 | CAB | 0.03092 | 17.5% | 0.5404% | 2.1% |  |
| 2014-03-19 | KNDI@2008-03-18 | KNDI | -0.04572 | -10.0% | 0.4581% | 1.8% |  |
| 2016-03-17 | AEGR@2010-10-22 | AEGR | -0.05520 | -7.7% | 0.4276% | 1.7% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00524 | -75.5% | 0.3956% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.19 | 0.42 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **79,459**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
