# r2_ps14_liq_matched_horizon_rev__slow_z2_bot

__slow_z2 within the less liquid half.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.01** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 11% / -4% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.26 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -1.47 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 10.6% |
| cost-model cost a year | 4.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / -0.10% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.01 | 0.79 |
| residual Sharpe after momentum and reversal | 0.67 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.79 |
| rank IC x 100 | 0.02 | 0.02 |
| IC t-stat | 0.30 | 0.41 |
| P&L t-stat, gross, unsmoothed | 3.02 | 2.45 |
| Sharpe, gross, best-net half-life | 0.45 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.01 | **0.67** | 0.00 | 0.38 | 0.35 |
| unsmoothed (h0) | 1.01 | 0.67 | 0.00 | 0.38 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.22 | -0.10 | -0.09 | 0.05 | 0.11 | -0.56 | -0.33 | -0.24 | -0.20 | 0.25 | 0.34 | 0.26 | 0.27 | -0.16 | 0.51 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.26 | 1.01 | -10.20% | 12.36% | 98.1% |
| 2 | -2.09 | 0.85 | -5.26% | 7.14% | 56.6% |
| 5 | -1.37 | 0.64 | -3.42% | 4.77% | 37.9% |
| 10 | -0.86 | 0.61 | -2.13% | 3.38% | 26.8% |
| 20 | -0.48 | 0.60 | -1.14% | 2.35% | 18.6% |
| 40 | -0.27 | 0.53 | -0.63% | 1.63% | 12.9% |
| 60 | -0.22 | 0.45 | -0.52% | 1.34% | 10.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.05 | -0.04 | -0.15 | -0.04 | 0.01 | -0.09 | -0.12 | -0.10 | -0.00 | 0.03 | 0.07 | 0.01 | -0.01 | -0.02 | 0.05 | 0.01 | 0.04 | -0.03 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 2.49 | -5.51 | 2.49 | -5.51 | 1.39 | 0.49 |
| 2013 | -0.07 | 1.71 | -8.00 | 1.71 | -8.00 | 1.18 | 0.15 |
| 2014 | 0.10 | 1.30 | -6.14 | 1.30 | -6.14 | 1.69 | 0.59 |
| 2015 | 0.07 | 0.89 | -7.31 | 0.89 | -7.31 | -1.19 | -1.89 |
| 2016 | -0.10 | 0.64 | -5.79 | 0.64 | -5.79 | 1.89 | 1.00 |
| 2017 | 0.08 | 1.55 | -6.94 | 1.55 | -6.94 | 0.34 | -0.60 |
| 2018 | 0.04 | 0.52 | -6.17 | 0.52 | -6.17 | -0.59 | -1.33 |
| 2019 | -0.09 | -0.18 | -7.69 | -0.18 | -7.69 | 1.25 | 0.48 |
| 2020 | 0.21 | 2.16 | -0.17 | 2.16 | -0.17 | 0.02 | -0.31 |
| 2021 | -0.22 | -0.76 | -6.41 | -0.76 | -6.41 | 0.46 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.01

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.41% against 2.41%).
- Against the market: long side 1.38% a year (Sharpe 0.41), short side 1.04% (Sharpe 0.27; positive = its names lagged the market); long share 57%. Raw: long 9.25%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 2.18% | 1.14 | 0.73 |
| mid | 9% | 0.23% | 0.20 | 0.27 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROLL@2005-08-10 | ROLL | 0.089% | 3.7% | 2206 |
| KAMNA@2004-01-02 | KAMN | 0.085% | 3.5% | 2118 |
| BPFH@2004-01-02 |  | 0.082% | 3.4% | 1822 |
| CVI@2007-10-23 | CVI | -0.074% | -3.1% | 830 |
| COKE@2004-01-02 | COKE | -0.070% | -2.9% | 1339 |
| MORN@2005-05-03 | MORN | -0.068% | -2.8% | 2517 |
| MINI@2004-01-02 | MINI | -0.067% | -2.8% | 656 |
| AGO@2004-04-23 | AGO | -0.061% | -2.5% | 694 |
| GMED@2012-08-03 | GMED | -0.060% | -2.5% | 758 |
| CHCO@2004-01-02 | CHCO | 0.056% | 2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.01038 | 33.8% | -0.3510% | -1.5% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00669 | 47.2% | -0.3157% | -1.3% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00335 | 65.8% | 0.2203% | 0.9% |  |
| 2020-03-09 | HBHC@2004-01-02 | HWC | -0.00898 | -23.9% | 0.2142% | 0.9% |  |
| 2020-03-17 | SJW@2004-01-02 | SJW | -0.00811 | 26.3% | -0.2135% | -0.9% |  |
| 2019-10-30 | VDSI@2004-01-02 | OSPN | 0.00903 | 22.7% | 0.2054% | 0.9% |  |
| 2019-08-09 | CLAC@2015-12-07 | CISN | 0.00632 | -32.5% | -0.2052% | -0.9% |  |
| 2020-03-19 | FNB@2004-01-02 | FNB | 0.00737 | 26.4% | 0.1948% | 0.8% |  |
| 2020-11-16 | FBM@2017-02-10 | FBM | -0.00714 | 27.0% | -0.1932% | -0.8% |  |
| 2020-03-13 | MSA@2004-01-02 | MSA | 0.00922 | 20.8% | 0.1918% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.03 | -3.32 |

## Trials

Trials in this window, every evaluation counted: **11,888**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
