# r2_fc22_profit_crossing__fcf_h10

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 10 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.04** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.00 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.03 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 48% / -18% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0327 / 5.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.75 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -1.51 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 6.1% |
| cost-model cost a year | 4.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 1.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.04 | 0.89 |
| residual Sharpe after momentum and reversal | 1.00 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.88 |
| rank IC x 100 | 0.46 | -0.02 |
| IC t-stat | 1.37 | -0.07 |
| P&L t-stat, gross, unsmoothed | 2.75 | 2.47 |
| Sharpe, gross, best-net half-life | 0.90 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.32 |
| best-net half-life | 2 | 5 |
| style R² | 0.14 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.04 | **1.00** | 0.05 | -0.00 | 0.03 |
| unsmoothed (h0) | 1.04 | 1.00 | 0.05 | -0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.12 | 0.10 | -0.12 | 0.03 | -0.02 | 0.17 | -0.20 | 0.00 | 0.04 | -0.03 | -0.06 | 0.03 | -0.05 | 0.13 | 0.14 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.32 | 1.04 | 0.46% | 0.98% | 7.8% |
| 2 | 0.42 | 0.90 | 0.74% | 0.77% | 6.1% |
| 5 | 0.38 | 0.81 | 0.74% | 0.74% | 5.9% |
| 10 | 0.34 | 0.74 | 0.75% | 0.76% | 6.0% |
| 20 | 0.33 | 0.69 | 0.86% | 0.74% | 5.8% |
| 40 | 0.19 | 0.46 | 0.49% | 0.44% | 3.5% |
| 60 | 0.20 | 0.46 | 0.54% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.19 | 0.23 | 0.30 | 0.39 | 0.20 | -0.10 | -0.32 | -0.45 | -0.43 | -0.52 | -0.12 | 0.04 | 0.33 | 0.20 | 0.18 | -0.24 | -0.20 | -0.32 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 3.89 | 2.72 | 3.89 | 2.72 | 2.77 | 1.95 |
| 2013 | -0.69 | 1.91 | 0.84 | 1.91 | 0.84 | 1.52 | 0.69 |
| 2014 | -0.38 | 0.96 | 0.02 | 0.96 | 0.02 | 1.71 | 1.01 |
| 2015 | 0.52 | 2.76 | 2.06 | 2.76 | 2.06 | 1.17 | 0.64 |
| 2016 | 0.49 | 0.94 | 0.11 | 0.94 | 0.11 | 0.51 | -0.03 |
| 2017 | 0.41 | 3.94 | 3.05 | 3.94 | 3.05 | 3.73 | 3.12 |
| 2018 | 2.03 | 1.09 | 0.34 | 1.09 | 0.34 | 1.11 | 0.52 |
| 2019 | 2.11 | 2.79 | 1.93 | 2.79 | 1.93 | 1.99 | 1.38 |
| 2020 | -0.50 | -1.77 | -2.12 | -1.77 | -2.12 | -0.69 | -0.91 |
| 2021 | 0.48 | 0.09 | -0.56 | 0.09 | -0.56 | 0.50 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.04

- Top 1% of name-days: 56% of the gross P&L (48% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.47% against 1.49%).
- Against the market: long side 0.28% a year (Sharpe 0.25), short side 1.20% (Sharpe 0.96; positive = its names lagged the market); long share 19%. Raw: long 0.79%, short 0.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 1.34% | 1.29 | 0.08 |
| mid | -2% | -0.03% | -0.03 | 0.06 |
| high | 12% | 0.18% | 0.25 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OII@2004-01-02 | OII | -0.153% | -10.3% | 407 |
| RUBI@2014-04-02 | MGNI | -0.115% | -7.7% | 187 |
| REGI@2012-01-19 | REGI | 0.112% | 7.5% | 400 |
| FTI@2004-01-02 | FTI | -0.084% | -5.7% | 486 |
| FOXF@2013-08-08 | FOXF | -0.076% | -5.1% | 211 |
| ELY@2004-01-02 | ELY | -0.072% | -4.8% | 486 |
| CATS@2017-04-26 | OTRK | 0.062% | 4.2% | 57 |
| CVI@2007-10-23 | CVI | -0.060% | -4.1% | 486 |
| ASIXw@2016-09-15 | ASIX | 0.060% | 4.0% | 200 |
| ESV@2004-01-02 | ESV | 0.059% | 4.0% | 330 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-03-01 | GRPN@2011-11-04 | GRPN | -0.01792 | 32.6% | -0.5833% | -3.9% |  |
| 2020-03-09 | OII@2004-01-02 | OII | 0.01294 | -41.1% | -0.5320% | -3.6% |  |
| 2020-03-13 | SSP@2004-01-02 | SSP | -0.01952 | 24.7% | -0.4812% | -3.2% |  |
| 2020-03-13 | BXC@2004-12-14 | BXC | -0.01935 | 22.9% | -0.4437% | -3.0% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.00956 | -44.5% | 0.4256% | 2.9% |  |
| 2015-03-03 | OREX@2007-04-26 | OREX | 0.01220 | 32.0% | 0.3897% | 2.6% |  |
| 2020-03-12 | ELY@2004-01-02 | ELY | 0.01592 | -22.2% | -0.3539% | -2.4% |  |
| 2015-03-09 | RTI@2004-01-02 | RTI | 0.00900 | 39.3% | 0.3535% | 2.4% |  |
| 2020-03-09 | FTI@2004-01-02 | FTI | 0.01335 | -26.3% | -0.3508% | -2.4% |  |
| 2020-11-09 | CHGO@2004-01-02 | BJRI | 0.01613 | 21.7% | 0.3500% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.44 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **68,910**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
