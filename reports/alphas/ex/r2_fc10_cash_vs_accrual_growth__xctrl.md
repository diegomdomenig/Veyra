# r2_fc10_cash_vs_accrual_growth__xctrl

The rank of the main score minus its cross-sectional fit on the ranks of the EPS SUE (held 60 sessions from the release), the cash-flow surprise (__ctrl_cfo) and the accrual level (__ctrl_acc).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -22% / 12% / -23% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.46 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 3.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.12 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -0.30% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | 0.18 |
| residual Sharpe after momentum and reversal | 0.20 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.29 |
| rank IC x 100 | 0.21 | 0.28 |
| IC t-stat | 3.46 | 4.13 |
| P&L t-stat, gross, unsmoothed | 0.75 | 0.52 |
| Sharpe, gross, best-net half-life | 0.02 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.24 | **0.20** | -0.01 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.24 | 0.20 | -0.01 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.02 | -0.15 | -0.00 | 0.04 | -0.09 | -0.08 | -0.13 | -0.09 | 0.06 | 0.10 | 0.09 | 0.14 | 0.08 | -0.11 | 0.08 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 0.24 | -1.31% | 1.34% | 10.6% |
| 2 | -1.05 | -0.08 | -1.20% | 0.86% | 6.8% |
| 5 | -0.87 | -0.05 | -0.98% | 0.67% | 5.3% |
| 10 | -0.91 | -0.26 | -1.04% | 0.49% | 3.9% |
| 20 | -0.71 | -0.14 | -0.83% | 0.42% | 3.3% |
| 40 | -0.52 | -0.01 | -0.63% | 0.37% | 3.0% |
| 60 | -0.46 | 0.02 | -0.57% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.15 | 0.13 | 0.12 | 0.11 | 0.14 | 0.12 | 0.09 | 0.12 | 0.10 | 0.10 | 0.07 | 0.09 | 0.08 | 0.08 | 0.10 | 0.06 | 0.06 | 0.04 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.14 | -1.68 | -0.14 | -1.68 | 0.95 | 0.39 |
| 2013 | 0.31 | 0.83 | -0.93 | 0.83 | -0.93 | -0.30 | -0.96 |
| 2014 | -0.04 | -0.80 | -2.34 | -0.80 | -2.34 | -0.76 | -1.36 |
| 2015 | 0.08 | -0.64 | -2.13 | -0.64 | -2.13 | -0.65 | -1.14 |
| 2016 | 0.45 | 2.03 | 0.64 | 2.03 | 0.64 | 0.20 | -0.26 |
| 2017 | 0.39 | 1.70 | 0.20 | 1.70 | 0.20 | 1.01 | 0.50 |
| 2018 | 0.10 | 0.25 | -1.24 | 0.25 | -1.24 | -0.06 | -0.61 |
| 2019 | 0.30 | 0.95 | -0.81 | 0.95 | -0.81 | 1.22 | 0.66 |
| 2020 | 0.04 | -1.11 | -1.98 | -1.11 | -1.98 | -2.62 | -2.97 |
| 2021 | 0.46 | 0.46 | -0.72 | 0.46 | -0.72 | 2.83 | 2.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.24

- Top 1% of name-days: -22% of the gross P&L (12% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.37% against 0.28%).
- Against the market: long side 0.50% a year (Sharpe 0.50), short side -0.22% (Sharpe -0.23; positive = its names lagged the market); long share 178%. Raw: long 8.37%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 0.31% | 0.46 | 0.28 |
| mid | -18% | -0.05% | -0.06 | 0.32 |
| high | 7% | 0.02% | 0.03 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSC@2004-01-02 |  | 0.052% | 18.3% | 994 |
| EDMC@2009-10-02 | EDMC | -0.040% | -14.2% | 106 |
| BMRN@2004-01-02 | BMRN | -0.038% | -13.4% | 2119 |
| MGNX@2013-10-10 | MGNX | -0.037% | -13.3% | 1397 |
| FLGT@2016-09-29 | FLGT | -0.037% | -13.0% | 403 |
| SM@2004-01-02 | SM | 0.036% | 12.8% | 1962 |
| MW@2004-01-02 | TLRD | -0.035% | -12.3% | 1780 |
| ATI@2004-01-02 | ATI | 0.032% | 11.5% | 2267 |
| ALGN@2004-01-02 | ALGN | 0.032% | 11.2% | 2129 |
| BCEI@2011-12-15 |  | -0.030% | -10.8% | 805 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-08 | CSC@2004-01-02 | CSC | 0.02109 | 18.5% | 0.3910% | 13.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00217 | 114.4% | 0.2484% | 8.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00126 | 168.1% | 0.2117% | 7.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00126 | 151.2% | 0.1900% | 6.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 230.9% | -0.1870% | -6.6% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00237 | -75.5% | -0.1790% | -6.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1751% | -6.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00100 | 172.2% | 0.1727% | 6.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00057 | 295.4% | -0.1676% | -6.0% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00316 | 51.7% | -0.1632% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.14 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **47,994**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
