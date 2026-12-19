# r2_fq90_profit_threshold_cross__mag

Catalogue form times the rank of |trailing net income| / market cap among live events (magnitude variant), z-scored.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.34 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.03 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1365% / 42% / -73% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.81 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0049 / 1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.21 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / -0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | -0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.07 | -0.17 |
| residual Sharpe after momentum and reversal | -0.34 | -0.31 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | -0.14 |
| rank IC x 100 | -0.16 | 0.05 |
| IC t-stat | -0.81 | 0.36 |
| P&L t-stat, gross, unsmoothed | -0.21 | -0.54 |
| Sharpe, gross, best-net half-life | -0.08 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.34 |
| best-net half-life | 2 | 2 |
| style R² | 0.27 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.07 | **-0.34** | 0.42 | 0.05 | 0.25 |
| unsmoothed (h0) | -0.07 | -0.34 | 0.42 | 0.05 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.12 | -0.02 | 0.02 | 0.04 | 0.46 | -0.07 | 0.21 | 0.06 | -0.20 | -0.27 | -0.09 | -0.20 | 0.25 | 0.27 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | -0.07 | -1.22% | 0.71% | 5.6% |
| 2 | -0.29 | -0.08 | -1.08% | 0.54% | 4.3% |
| 5 | -0.30 | -0.11 | -1.13% | 0.48% | 3.8% |
| 10 | -0.32 | -0.13 | -1.18% | 0.45% | 3.6% |
| 20 | -0.35 | -0.16 | -1.24% | 0.41% | 3.3% |
| 40 | -0.34 | -0.15 | -1.14% | 0.38% | 3.0% |
| 60 | -0.33 | -0.14 | -1.05% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.14 | -0.14 | -0.13 | -0.14 | -0.15 | -0.16 | -0.15 | -0.17 | -0.20 | -0.18 | -0.17 | -0.16 | -0.19 | -0.15 | -0.16 | -0.16 | -0.15 | -0.15 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.07 | 1.52 | 1.27 | 1.52 | 1.27 | 1.69 | 1.48 |
| 2013 | 0.07 | -0.54 | -0.92 | -0.54 | -0.92 | -0.70 | -1.01 |
| 2014 | -0.79 | -0.98 | -1.31 | -0.98 | -1.31 | -1.07 | -1.33 |
| 2015 | -1.17 | 0.71 | 0.47 | 0.71 | 0.47 | 0.71 | 0.51 |
| 2016 | 0.13 | -1.85 | -2.04 | -1.85 | -2.04 | -1.84 | -2.01 |
| 2017 | -0.41 | 0.02 | -0.30 | 0.02 | -0.30 | -0.00 | -0.27 |
| 2018 | 0.45 | 0.30 | -0.02 | 0.30 | -0.02 | 0.12 | -0.14 |
| 2019 | 0.17 | 0.17 | -0.10 | 0.17 | -0.10 | 0.28 | 0.06 |
| 2020 | -0.90 | -0.86 | -1.06 | -0.86 | -1.06 | -0.84 | -1.01 |
| 2021 | 1.91 | 1.31 | 1.03 | 1.31 | 1.03 | 1.28 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.07

- Top 1% of name-days: 1365% of the gross P&L (42% of the absolute contributions); top 10 names: -73%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.13% against -0.27%).
- Against the market: long side -0.22% a year (Sharpe -0.07), short side -0.06% (Sharpe -0.01; positive = its names lagged the market); long share 78%. Raw: long 7.66%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 262% | -0.70% | -0.30 | 0.36 |
| mid | 84% | -0.22% | -0.10 | 0.33 |
| high | -247% | 0.66% | 0.36 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | 0.208% | -78.5% | 251 |
| EDMC@2009-10-02 | EDMC | 0.200% | -75.3% | 147 |
| ANR@2005-02-15 | ANR | 0.189% | -71.2% | 564 |
| SM@2004-01-02 | SM | -0.177% | 66.5% | 2307 |
| BCEI@2011-12-15 |  | 0.155% | -58.2% | 1590 |
| CVI@2007-10-23 | CVI | -0.151% | 57.0% | 2517 |
| AMD@2004-01-02 | AMD | 0.138% | -52.1% | 1532 |
| MFRM@2011-11-18 |  | -0.135% | 50.8% | 965 |
| CRS@2004-01-02 | CRS | -0.121% | 45.7% | 2517 |
| CUTR@2004-03-31 | CUTR | -0.113% | 42.6% | 1007 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.01209 | 114.4% | -1.3823% | 52.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.01097 | 83.0% | -0.9099% | 34.3% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00976 | 75.0% | -0.7317% | 27.6% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | -0.01629 | -43.3% | 0.7051% | -26.6% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.01560 | -44.4% | 0.6921% | -26.1% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.01180 | -50.5% | 0.5959% | -22.5% |  |
| 2015-05-15 | NYLD@2013-07-17 | NYLD | -0.01131 | -48.8% | 0.5522% | -20.8% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | 0.01209 | -45.4% | -0.5494% | 20.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00605 | 84.2% | -0.5097% | 19.2% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00796 | -64.1% | 0.5096% | -19.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.12 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **91,100**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
