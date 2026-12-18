# r2_ps18_lowvol_move_rev__slow_thick5

Only the above-median-volume days of the last 5, slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.23 / 1.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 10% / 7% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.06 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 12% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.05 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.93 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 9.0% |
| cost-model cost a year | 2.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 1.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.22 | 1.00 |
| residual Sharpe after momentum and reversal | 0.97 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.23 | 1.01 |
| rank IC x 100 | 0.06 | 0.08 |
| IC t-stat | 1.06 | 1.22 |
| P&L t-stat, gross, unsmoothed | 3.05 | 2.44 |
| Sharpe, gross, best-net half-life | 0.53 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.06 |
| best-net half-life | 40 | 40 |
| style R² | 0.52 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.22 | **0.97** | -0.00 | 0.37 | 0.59 |
| unsmoothed (h0) | 1.22 | 0.97 | -0.00 | 0.37 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.25 | -0.11 | -0.11 | 0.06 | 0.17 | -0.55 | -0.31 | -0.21 | -0.23 | 0.27 | 0.32 | 0.25 | 0.25 | -0.16 | 0.52 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.93 | 1.22 | -5.30% | 7.26% | 57.6% |
| 2 | -1.45 | 1.05 | -2.59% | 4.22% | 33.5% |
| 5 | -0.88 | 0.96 | -1.55% | 2.99% | 23.8% |
| 10 | -0.51 | 0.89 | -0.89% | 2.21% | 17.5% |
| 20 | -0.29 | 0.75 | -0.50% | 1.58% | 12.6% |
| 40 | -0.23 | 0.53 | -0.42% | 1.13% | 9.0% |
| 60 | -0.26 | 0.38 | -0.48% | 0.94% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.04 | -0.01 | 0.01 | 0.04 | 0.03 | 0.03 | 0.00 | 0.03 | 0.05 | 0.06 | 0.05 | 0.03 | -0.00 | -0.00 | -0.03 | -0.05 | -0.07 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 2.60 | -4.30 | 2.60 | -4.30 | 2.25 | 1.16 |
| 2013 | 0.19 | 2.91 | -5.15 | 2.91 | -5.15 | 1.16 | -0.03 |
| 2014 | 0.17 | 0.42 | -6.20 | 0.42 | -6.20 | 0.01 | -1.16 |
| 2015 | -0.02 | 1.47 | -5.23 | 1.47 | -5.23 | -1.04 | -1.86 |
| 2016 | -0.01 | 0.53 | -4.79 | 0.53 | -4.79 | 0.87 | -0.24 |
| 2017 | -0.05 | 1.26 | -5.64 | 1.26 | -5.64 | -0.25 | -1.33 |
| 2018 | 0.08 | 1.25 | -4.32 | 1.25 | -4.32 | -0.56 | -1.52 |
| 2019 | -0.02 | 1.43 | -4.63 | 1.43 | -4.63 | 2.42 | 1.52 |
| 2020 | 0.12 | 1.79 | 0.02 | 1.79 | 0.02 | 0.61 | 0.24 |
| 2021 | -0.05 | 0.67 | -3.93 | 0.67 | -3.93 | 0.59 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.22

- Top 1% of name-days: 53% of the gross P&L (10% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 2.23% against 2.20%).
- Against the market: long side 1.35% a year (Sharpe 0.46), short side 0.86% (Sharpe 0.24; positive = its names lagged the market); long share 61%. Raw: long 9.23%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.90% | 0.93 | 0.40 |
| mid | 25% | 0.55% | 0.64 | 0.28 |
| high | 34% | 0.76% | 0.89 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASBC@2004-01-02 | ASB | 0.045% | 2.0% | 2285 |
| FULT@2004-01-02 | FULT | 0.044% | 2.0% | 2454 |
| CME@2004-01-02 | CME | -0.038% | -1.7% | 2185 |
| PNC@2004-01-02 | PNC | -0.037% | -1.7% | 2504 |
| BKU@2011-01-28 | BKU | 0.037% | 1.7% | 1937 |
| PFS@2004-01-02 | PFS | -0.036% | -1.6% | 2509 |
| ODFL@2004-01-02 | ODFL | 0.035% | 1.6% | 2226 |
| MA@2006-05-25 | MA | 0.035% | 1.6% | 2323 |
| SHEN@2004-01-02 | SHEN | 0.034% | 1.6% | 801 |
| ASTE@2004-01-02 | ASTE | 0.034% | 1.6% | 1254 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00236 | 92.6% | -0.2181% | -1.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00237 | 62.9% | -0.1491% | -0.7% |  |
| 2021-03-15 | SJR@2004-01-02 | SJR | -0.00307 | 41.4% | -0.1271% | -0.6% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00353 | 33.8% | -0.1192% | -0.5% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | -0.00344 | -32.8% | 0.1131% | 0.5% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.00330 | -32.9% | 0.1083% | 0.5% |  |
| 2020-08-13 | AZPN@2004-01-02 | AZPN | 0.00368 | 29.1% | 0.1069% | 0.5% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00216 | 47.2% | -0.1021% | -0.5% |  |
| 2020-03-13 | KLIC@2004-01-02 | KLIC | -0.00396 | 24.1% | -0.0952% | -0.4% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00132 | 71.5% | 0.0944% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.02 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **20,246**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
