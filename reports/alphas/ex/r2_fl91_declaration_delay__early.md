# r2_fl91_declaration_delay__early

FL91 dividend declaration delay: for regular payers (>= 6 dated regular declarations in the last 630 sessions, SD of year-over-year date shifts under 6 days), E = the same quarter's declaration date last year + 364 days; with no new dividend record known, -1 from the first session after E + 7 days and -2 after E + 30, ending when a record is known or 63 sessions after the flag starts; members only, others 0, sessions with no live name NaN; plus +1 on the 21 sessions from a regular declaration known at least 7 days before E.

Family FL, catalogue idea FL91; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.70 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.81 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 33% / 45% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0066 / 1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.58 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.31 |
| annual return, net of 5 bps | 1.33% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.59 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.48 | 0.33 |
| residual Sharpe after momentum and reversal | 0.70 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.58 |
| rank IC x 100 | -0.02 | 0.02 |
| IC t-stat | -0.10 | 0.09 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.16 |
| Sharpe, gross, best-net half-life | 0.83 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.83 | **0.70** | 0.18 | 0.03 | 0.12 |
| unsmoothed (h0) | 0.48 | 0.45 | 0.06 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.08 | 0.01 | -0.06 | 0.06 | -0.07 | 0.32 | -0.07 | 0.14 | 0.05 | -0.12 | -0.14 | -0.06 | -0.07 | 0.12 | 0.13 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.48 | -0.80% | 2.16% | 17.1% |
| 2 | 0.00 | 0.49 | 0.01% | 1.28% | 10.2% |
| 5 | 0.05 | 0.45 | 0.13% | 0.95% | 7.6% |
| 10 | 0.15 | 0.50 | 0.38% | 0.73% | 5.8% |
| 20 | 0.29 | 0.59 | 0.69% | 0.54% | 4.3% |
| 40 | 0.49 | 0.76 | 1.15% | 0.41% | 3.3% |
| 60 | 0.58 | 0.83 | 1.33% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.02 | -0.02 | 0.08 | 0.02 | -0.11 | -0.05 | -0.03 | 0.09 | 0.10 | 0.10 | 0.05 | 0.23 | 0.27 | 0.30 | 0.26 | 0.33 | 0.26 | 0.26 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.78 | 1.93 | 1.81 | 1.17 | 0.98 | 1.93 | 1.81 |
| 2014 | -0.83 | 3.37 | 3.08 | 2.29 | 1.41 | 3.37 | 3.08 |
| 2015 | 0.18 | 0.19 | -0.13 | 1.02 | 0.02 | 0.19 | -0.13 |
| 2016 | 0.55 | 0.11 | -0.27 | 0.58 | -0.42 | 0.11 | -0.27 |
| 2017 | 0.38 | 1.27 | 0.99 | 0.20 | -0.62 | 1.27 | 0.99 |
| 2018 | 0.66 | 0.20 | -0.15 | 0.37 | -0.55 | 0.20 | -0.15 |
| 2019 | -1.61 | 0.33 | -0.02 | 0.25 | -0.56 | 0.33 | -0.02 |
| 2020 | 0.58 | 0.22 | 0.03 | 0.72 | 0.13 | 0.22 | 0.03 |
| 2021 | -0.45 | 0.26 | -0.12 | -0.41 | -1.26 | 0.26 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.83

- Top 1% of name-days: -14% of the gross P&L (33% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.80% against 1.90%).
- Against the market: long side 1.55% a year (Sharpe 0.67), short side 0.34% (Sharpe 0.12; positive = its names lagged the market); long share 82%. Raw: long 7.80%, short -5.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.67% | 0.50 | 0.24 |
| mid | 65% | 1.23% | 0.80 | 0.27 |
| high | 0% | 0.00% | 0.00 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WCN@2004-01-02 | WCN | 0.711% | 37.3% | 2066 |
| NTLS@2006-02-09 | NTLS | 0.244% | 12.8% | 304 |
| RLGY@2012-10-11 | RLGY | 0.180% | 9.4% | 1569 |
| CHGO@2004-01-02 | BJRI | -0.105% | -5.5% | 2066 |
| GMRK@2004-01-02 | GLF | 0.099% | 5.2% | 556 |
| TSN@2004-01-02 | TSN | -0.099% | -5.2% | 2066 |
| BYD@2004-01-02 | BYD | -0.095% | -5.0% | 2066 |
| BWS@2004-01-02 | CAL | 0.087% | 4.6% | 2066 |
| TPB@2016-05-11 | TPB | -0.086% | -4.5% | 610 |
| FCX@2004-01-02 | FCX | -0.085% | -4.5% | 2046 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-04-25 | WCN@2004-01-02 | WCN | 0.27391 | 4.1% | 1.1135% | 5.9% |  |
| 2014-12-02 | NTLS@2006-02-09 | NTLS | -0.02431 | -45.1% | 1.0957% | 5.8% |  |
| 2013-02-21 | WCN@2004-01-02 | WCN | 0.26286 | -2.8% | -0.7416% | -3.9% |  |
| 2013-04-17 | WCN@2004-01-02 | WCN | 0.27105 | -2.7% | -0.7336% | -3.9% |  |
| 2013-02-19 | WCN@2004-01-02 | WCN | 0.25649 | -2.7% | -0.6998% | -3.7% |  |
| 2013-07-31 | WCN@2004-01-02 | WCN | 0.27286 | 2.3% | 0.6391% | 3.4% |  |
| 2013-07-30 | WCN@2004-01-02 | WCN | 0.27254 | 2.2% | 0.6064% | 3.2% |  |
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.02356 | 24.7% | -0.5825% | -3.1% |  |
| 2013-05-30 | WCN@2004-01-02 | WCN | 0.27895 | 2.1% | 0.5819% | 3.1% |  |
| 2020-03-18 | RLGY@2012-10-11 | RLGY | -0.01647 | -35.3% | 0.5816% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 35% of the gross P&L (50% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.47% against 1.55%).
- Against the market: long side 0.55% a year (Sharpe 0.19), short side 0.86% (Sharpe 0.26; positive = its names lagged the market); long share 39%. Raw: long 6.08%, short -4.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.86% | 0.41 | 0.23 |
| mid | 26% | 0.40% | 0.19 | 0.24 |
| high | 19% | 0.29% | 0.16 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WGO@2004-01-02 | WGO | 0.271% | 17.5% | 1925 |
| LNC@2004-01-02 | LNC | -0.256% | -16.5% | 1946 |
| RYAM@2014-06-30 | RYAM | -0.166% | -10.7% | 881 |
| TRN@2004-01-02 | TRN | -0.155% | -10.0% | 1946 |
| DK@2006-05-04 | DK | -0.154% | -10.0% | 1946 |
| LEG@2004-01-02 | LEG | -0.148% | -9.6% | 1946 |
| KFY@2004-01-02 | KFY | 0.146% | 9.4% | 1946 |
| CVI@2007-10-23 | CVI | -0.140% | -9.1% | 1946 |
| SLW@2005-07-06 | WPM | 0.140% | 9.0% | 1946 |
| WCN@2004-01-02 | WCN | 0.132% | 8.5% | 1946 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.05264 | 24.7% | -1.3015% | -8.4% |  |
| 2016-08-05 | CPSI@2004-01-02 | CPSI | -0.03602 | -29.7% | 1.0713% | 6.9% |  |
| 2019-06-21 | KFY@2004-01-02 | KFY | -0.06063 | -17.5% | 1.0584% | 6.8% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.02914 | 35.3% | -1.0280% | -6.6% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.02328 | 43.0% | -1.0008% | -6.5% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.02475 | -36.5% | 0.9038% | 5.8% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.02318 | -38.2% | 0.8852% | 5.7% |  |
| 2019-01-10 | BBBY@2004-01-02 | BBBY | -0.05295 | 16.6% | -0.8767% | -5.7% |  |
| 2020-03-19 | BWS@2004-01-02 | CAL | 0.02107 | 40.6% | 0.8564% | 5.5% |  |
| 2017-06-21 | WGO@2004-01-02 | WGO | 0.05606 | 14.2% | 0.7941% | 5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.06 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **75,518**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
