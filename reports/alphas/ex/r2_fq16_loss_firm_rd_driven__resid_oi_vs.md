# r2_fq16_loss_firm_rd_driven__resid_oi_vs

__resid_oi sized by inverse volatility.

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.02** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.97 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.16 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 4.23 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0084 / 4.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.79 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.84 |
| Sharpe, net, traded one session later | 0.85 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 3.89% |
| daily turnover | 4.7% |
| cost-model cost a year | 3.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.48% / 1.17% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.88 |
| best-gross half-life | 2 | 40 |
| Sharpe, gross, unsmoothed | 1.00 | 0.85 |
| residual Sharpe after momentum and reversal | 0.97 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 1.02 |
| rank IC x 100 | 0.76 | 0.99 |
| IC t-stat | 4.23 | 4.95 |
| P&L t-stat, gross, unsmoothed | 2.79 | 2.42 |
| Sharpe, gross, best-net half-life | 1.02 | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 | 0.74 |
| best-net half-life | 2 | 40 |
| style R² | 0.19 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.02 | **0.97** | 0.32 | -0.04 | 0.10 |
| unsmoothed (h0) | 1.00 | 0.96 | 0.32 | -0.04 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | 0.08 | 0.02 | -0.01 | -0.04 | 0.27 | 0.03 | 0.27 | 0.04 | -0.23 | -0.28 | -0.14 | -0.22 | 0.25 | 0.19 | 0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.81 | 1.00 | 3.76% | 0.67% | 5.3% |
| 2 | 0.84 | 1.02 | 3.89% | 0.59% | 4.7% |
| 5 | 0.81 | 0.99 | 3.78% | 0.57% | 4.5% |
| 10 | 0.79 | 0.96 | 3.66% | 0.55% | 4.4% |
| 20 | 0.77 | 0.95 | 3.54% | 0.54% | 4.3% |
| 40 | 0.82 | 0.99 | 3.72% | 0.53% | 4.2% |
| 60 | 0.77 | 0.94 | 3.46% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.75 | 0.78 | 0.76 | 0.76 | 0.74 | 0.72 | 0.71 | 0.69 | 0.67 | 0.66 | 0.66 | 0.66 | 0.63 | 0.64 | 0.63 | 0.64 | 0.63 | 0.65 | 0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 1.48 | 1.30 | 1.37 | 1.18 | 1.48 | 1.30 |
| 2013 | 0.14 | 0.69 | 0.49 | 0.72 | 0.49 | 0.69 | 0.49 |
| 2014 | 0.99 | 1.03 | 0.84 | 0.87 | 0.65 | 1.03 | 0.84 |
| 2015 | 0.55 | 1.96 | 1.77 | 1.95 | 1.74 | 1.96 | 1.77 |
| 2016 | -0.38 | -1.73 | -1.90 | -1.65 | -1.83 | -1.73 | -1.90 |
| 2017 | 0.28 | -0.18 | -0.38 | -0.17 | -0.39 | -0.18 | -0.38 |
| 2018 | 2.09 | 2.78 | 2.61 | 2.81 | 2.62 | 2.78 | 2.61 |
| 2019 | 0.68 | 0.10 | -0.08 | 0.14 | -0.06 | 0.10 | -0.08 |
| 2020 | 1.25 | 2.40 | 2.25 | 2.34 | 2.17 | 2.40 | 2.25 |
| 2021 | 1.58 | 1.11 | 0.94 | 1.14 | 0.95 | 1.11 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.02

- Top 1% of name-days: 12% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 5.05% against 4.73%).
- Against the market: long side 3.48% a year (Sharpe 0.55), short side 1.17% (Sharpe 0.21; positive = its names lagged the market); long share 75%. Raw: long 11.34%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.65% | 0.57 | 0.41 |
| mid | 25% | 1.18% | 0.44 | 0.35 |
| high | 40% | 1.90% | 0.82 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.350% | 7.4% | 145 |
| SGEN@2004-01-02 | SGEN | 0.269% | 5.7% | 2416 |
| BSX@2004-01-02 | BSX | -0.264% | -5.6% | 804 |
| VRTX@2004-01-02 | VRTX | 0.254% | 5.4% | 1121 |
| CRM@2004-06-23 | CRM | 0.212% | 4.5% | 1051 |
| PCRX@2011-02-03 | PCRX | -0.200% | -4.2% | 1164 |
| HTI@2004-11-01 | HALO | 0.190% | 4.0% | 1764 |
| ONCE@2015-01-30 |  | -0.181% | -3.8% | 951 |
| HGSI@2004-01-02 |  | -0.180% | -3.8% | 130 |
| AMLN@2004-01-02 |  | -0.176% | -3.7% | 134 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01970 | 97.6% | -1.9232% | -4.1% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03417 | 54.5% | -1.8607% | -3.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00626 | 230.9% | 1.4453% | 3.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.01092 | 120.1% | -1.3110% | -2.8% |  |
| 2012-02-08 | IMA@2004-01-02 | ALR | -0.13724 | 8.6% | -1.1866% | -2.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00624 | 170.8% | -1.0648% | -2.3% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01849 | 55.4% | 1.0238% | 2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00764 | 130.4% | 0.9969% | 2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00579 | 171.6% | -0.9929% | -2.1% |  |
| 2013-01-23 | MAPP@2007-10-05 | MAPP | -0.01609 | 58.6% | -0.9430% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: 11% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 4.98% against 4.68%).
- Against the market: long side 3.53% a year (Sharpe 0.55), short side 1.07% (Sharpe 0.19; positive = its names lagged the market); long share 77%. Raw: long 11.39%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.62% | 0.55 | 0.41 |
| mid | 26% | 1.23% | 0.45 | 0.35 |
| high | 39% | 1.83% | 0.80 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.373% | 8.0% | 137 |
| SGEN@2004-01-02 | SGEN | 0.270% | 5.8% | 2412 |
| BSX@2004-01-02 | BSX | -0.264% | -5.6% | 792 |
| VRTX@2004-01-02 | VRTX | 0.242% | 5.2% | 1109 |
| CRM@2004-06-23 | CRM | 0.206% | 4.4% | 1043 |
| PCRX@2011-02-03 | PCRX | -0.195% | -4.2% | 1152 |
| HTI@2004-11-01 | HALO | 0.190% | 4.1% | 1748 |
| ONCE@2015-01-30 |  | -0.185% | -4.0% | 947 |
| HGSI@2004-01-02 |  | -0.180% | -3.8% | 130 |
| AMLN@2004-01-02 |  | -0.177% | -3.8% | 134 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01991 | 97.6% | -1.9440% | -4.2% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03411 | 54.5% | -1.8573% | -4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00624 | 230.9% | 1.4408% | 3.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.01106 | 120.1% | -1.3287% | -2.8% |  |
| 2012-02-15 | ALNY@2004-05-28 | ALNY | 0.08204 | 14.3% | 1.1730% | 2.5% |  |
| 2012-02-08 | IMA@2004-01-02 | ALR | -0.13553 | 8.6% | -1.1718% | -2.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00637 | 170.8% | -1.0874% | -2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00768 | 130.4% | 1.0019% | 2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00575 | 171.6% | -0.9866% | -2.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.01055 | 89.7% | 0.9467% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.58 | 1.63 |

## Trials

Trials in this window, every evaluation counted: **50,962**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
