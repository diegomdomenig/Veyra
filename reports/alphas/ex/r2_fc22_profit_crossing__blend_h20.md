# r2_fc22_profit_crossing__blend_h20

The main's events plus the FCF crossing's (FC22 d), scores added where a name has both; each held 20 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.00 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.10 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 38% / 22% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0158 / 4.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.24 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -1.51 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 8.7% |
| cost-model cost a year | 5.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 1.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 1.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 1.10 |
| residual Sharpe after momentum and reversal | 1.00 | 1.12 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 1.09 |
| rank IC x 100 | 0.35 | 0.39 |
| IC t-stat | 1.63 | 2.16 |
| P&L t-stat, gross, unsmoothed | 3.24 | 3.29 |
| Sharpe, gross, best-net half-life | 1.02 | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.44 |
| best-net half-life | 2 | 2 |
| style R² | 0.15 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **1.00** | 0.15 | 0.03 | 0.11 |
| unsmoothed (h0) | 1.11 | 1.00 | 0.15 | 0.03 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.11 | -0.00 | -0.00 | -0.01 | 0.33 | -0.05 | 0.10 | 0.07 | -0.14 | -0.19 | -0.15 | -0.13 | 0.19 | 0.15 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 1.11 | 0.60% | 1.55% | 12.3% |
| 2 | 0.41 | 1.02 | 0.84% | 1.10% | 8.7% |
| 5 | 0.33 | 0.87 | 0.68% | 0.97% | 7.7% |
| 10 | 0.33 | 0.83 | 0.71% | 0.90% | 7.1% |
| 20 | 0.20 | 0.53 | 0.48% | 0.52% | 4.1% |
| 40 | 0.00 | 0.31 | 0.01% | 0.43% | 3.4% |
| 60 | -0.07 | 0.22 | -0.16% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.31 | 0.29 | 0.36 | 0.37 | 0.33 | 0.15 | 0.17 | 0.21 | -0.06 | 0.02 | -0.03 | -0.19 | -0.10 | -0.14 | -0.33 | -0.21 | -0.21 | -0.12 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.46 | 0.54 | 1.46 | 0.54 | 1.07 | 0.38 |
| 2013 | -0.14 | 1.35 | 0.15 | 1.35 | 0.15 | 0.74 | -0.05 |
| 2014 | 0.04 | 2.22 | 1.16 | 2.22 | 1.16 | 1.55 | 0.77 |
| 2015 | 0.57 | 1.54 | 0.61 | 1.54 | 0.61 | 1.95 | 1.27 |
| 2016 | 1.07 | 1.19 | 0.30 | 1.19 | 0.30 | 0.40 | -0.27 |
| 2017 | 0.78 | 2.05 | 1.21 | 2.05 | 1.21 | 1.57 | 0.91 |
| 2018 | 1.35 | 1.43 | 0.47 | 1.43 | 0.47 | 1.69 | 0.97 |
| 2019 | -0.13 | 2.38 | 1.50 | 2.38 | 1.50 | 1.01 | 0.40 |
| 2020 | -0.68 | -0.04 | -0.58 | -0.04 | -0.58 | 0.71 | 0.28 |
| 2021 | 0.79 | -0.48 | -1.23 | -0.48 | -1.23 | 0.39 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 46% of the gross P&L (38% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.23% against 2.26%).
- Against the market: long side 0.69% a year (Sharpe 0.42), short side 1.57% (Sharpe 0.74; positive = its names lagged the market); long share 31%. Raw: long 4.53%, short -2.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.56% | 1.18 | 0.18 |
| mid | -3% | -0.06% | -0.05 | 0.16 |
| high | 34% | 0.77% | 0.72 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GTT@2013-06-17 | GTT | 0.095% | 4.2% | 412 |
| FANG@2012-10-12 | FANG | 0.089% | 3.9% | 1010 |
| MWK@2019-06-12 | ATER | -0.089% | -3.9% | 74 |
| AMHC@2004-01-02 | TVTY | 0.084% | 3.7% | 1231 |
| REGI@2012-01-19 | REGI | 0.083% | 3.7% | 1014 |
| CCw@2015-06-19 | CC | 0.081% | 3.6% | 665 |
| GT@2004-01-02 | GT | 0.080% | 3.5% | 1231 |
| MRNA@2018-12-07 | MRNA | 0.079% | 3.5% | 261 |
| CENX@2004-01-02 | CENX | 0.078% | 3.5% | 970 |
| SGR@2004-01-02 |  | -0.073% | -3.2% | 139 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.01412 | 55.5% | -0.7831% | -3.5% |  |
| 2020-09-08 | CODX@2017-07-12 | CODX | 0.01358 | 42.0% | 0.5701% | 2.5% |  |
| 2021-09-08 | MWK@2019-06-12 | ATER | -0.01787 | 29.4% | -0.5246% | -2.3% |  |
| 2016-09-07 | AGIO@2013-07-24 | AGIO | 0.01483 | 25.9% | 0.3837% | 1.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00570 | 62.9% | -0.3588% | -1.6% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00564 | -60.5% | 0.3412% | 1.5% |  |
| 2019-11-01 | MMSI@2004-01-02 | MMSI | -0.02004 | 16.9% | -0.3391% | -1.5% |  |
| 2021-03-26 | MX@2011-03-11 | MX | -0.01218 | 27.4% | -0.3341% | -1.5% |  |
| 2020-03-25 | CMN@2004-01-02 | CMD | 0.00934 | 35.5% | 0.3313% | 1.5% |  |
| 2020-03-24 | OII@2004-01-02 | OII | 0.00788 | 41.7% | 0.3287% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.36 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **68,700**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
