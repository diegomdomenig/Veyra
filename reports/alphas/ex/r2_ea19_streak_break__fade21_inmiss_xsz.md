# r2_ea19_streak_break__fade21_inmiss_xsz

EA19 reversed among misses only: a miss after K >= 4 beats scores +min(K, 8)/8, other misses 0, less the cross-sectional fit on the misses' SZ (clipped at +-3), ranked among the names with a live miss: the break beyond a same-sized miss; held 21 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.18** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.25 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.27 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 235% / 27% / -62% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.68 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 11% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.69 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.31 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.22 | -0.33 |
| residual Sharpe after momentum and reversal | 0.25 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.37 |
| rank IC x 100 | -0.04 | -0.03 |
| IC t-stat | -0.68 | -0.59 |
| P&L t-stat, gross, unsmoothed | -0.69 | -1.05 |
| Sharpe, gross, best-net half-life | 0.13 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.11 |
| best-net half-life | 20 | 10 |
| style R² | 0.07 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.18 | **0.25** | -0.09 | 0.01 | 0.03 |
| unsmoothed (h0) | -0.22 | -0.22 | -0.04 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.03 | -0.12 | -0.01 | 0.02 | 0.01 | -0.18 | 0.03 | -0.13 | 0.03 | 0.13 | 0.12 | 0.16 | 0.07 | -0.03 | 0.07 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | -0.22 | -5.24% | 3.91% | 31.1% |
| 2 | -0.88 | -0.20 | -3.30% | 2.35% | 18.7% |
| 5 | -0.67 | -0.07 | -1.72% | 1.35% | 10.7% |
| 10 | -0.30 | 0.18 | -0.68% | 0.87% | 6.9% |
| 20 | -0.27 | 0.13 | -0.55% | 0.60% | 4.7% |
| 40 | -0.30 | 0.06 | -0.56% | 0.46% | 3.7% |
| 60 | -0.28 | 0.06 | -0.51% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.05 | 0.01 | 0.02 | -0.05 | 0.03 | -0.00 | -0.08 | -0.02 | -0.05 | -0.00 | 0.00 | -0.02 | 0.03 | -0.02 | -0.07 | -0.09 | -0.08 | -0.12 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.25 | -0.09 | -0.62 | 1.24 | 0.07 | -0.17 | -0.61 |
| 2014 | 0.08 | 0.81 | 0.12 | 0.69 | -0.41 | 1.21 | 0.65 |
| 2015 | -0.44 | -0.13 | -0.67 | -2.20 | -3.54 | 0.15 | -0.28 |
| 2016 | -0.02 | 0.24 | -0.32 | -0.50 | -1.30 | 0.49 | 0.02 |
| 2017 | -0.03 | -0.22 | -0.78 | -0.75 | -1.28 | -0.20 | -0.65 |
| 2018 | -0.11 | -0.52 | -1.07 | -0.38 | -1.40 | -0.43 | -0.87 |
| 2019 | -0.29 | -0.82 | -1.48 | 1.08 | -0.08 | -0.67 | -1.22 |
| 2020 | 0.32 | 0.66 | 0.26 | 0.75 | 0.08 | -0.22 | -0.58 |
| 2021 | 0.10 | 1.07 | 0.61 | -1.02 | -1.70 | 0.95 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.18

- Top 1% of name-days: 235% of the gross P&L (27% of the absolute contributions); top 10 names: -62%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.57% against 0.41%).
- Against the market: long side 0.50% a year (Sharpe 0.21), short side -0.08% (Sharpe -0.03; positive = its names lagged the market); long share 118%. Raw: long 6.79%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.28% | 0.17 | 0.31 |
| mid | 11% | 0.05% | 0.03 | 0.30 |
| high | 20% | 0.08% | 0.07 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | -0.111% | -27.1% | 405 |
| XRX@2004-01-02 | XRX | -0.109% | -26.4% | 738 |
| PACB@2010-10-27 | PACB | -0.096% | -23.4% | 434 |
| PTC@2004-01-02 | PAR | -0.094% | -23.0% | 325 |
| REGI@2012-01-19 | REGI | -0.090% | -22.0% | 1815 |
| HA@2004-01-02 | HA | 0.083% | 20.3% | 1495 |
| HXL@2004-01-02 | HXL | 0.083% | 20.3% | 1318 |
| TGTX@2013-05-30 | TGTX | 0.080% | 19.4% | 1233 |
| CNST@2018-07-19 |  | -0.078% | -19.1% | 211 |
| OSUR@2004-01-02 | OSUR | 0.078% | 19.1% | 1071 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00497 | 168.1% | -0.8362% | -20.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00467 | 172.2% | -0.8047% | -19.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00975 | 74.1% | 0.7227% | 17.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00752 | 95.1% | -0.7145% | -17.4% |  |
| 2021-02-01 | XRX@2004-01-02 | XRX | -0.07908 | 7.4% | -0.5866% | -14.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00659 | 87.3% | -0.5750% | -14.0% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00874 | 65.4% | 0.5716% | 13.9% |  |
| 2021-01-29 | DALw@2007-04-26 | DAL | -0.09723 | -5.3% | 0.5143% | 12.5% |  |
| 2020-11-09 | AXP@2004-01-02 | AXP | 0.02393 | 21.4% | 0.5118% | 12.5% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00782 | -63.6% | 0.4976% | 12.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 85% of the gross P&L (22% of the absolute contributions); top 10 names: 147%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.48% against -1.14%).
- Against the market: long side 0.48% a year (Sharpe 0.12), short side -1.65% (Sharpe -0.34; positive = its names lagged the market); long share -40%. Raw: long 4.45%, short -5.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | -1.12% | -0.27 | 0.26 |
| mid | 3% | -0.04% | -0.01 | 0.25 |
| high | -1% | 0.01% | 0.00 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | -0.687% | 60.1% | 39 |
| DTIL@2019-03-28 | DTIL | -0.354% | 30.9% | 42 |
| PTC@2004-01-02 | PAR | -0.308% | 26.9% | 71 |
| TPNL@2018-08-10 | PAYS | -0.298% | 26.1% | 42 |
| RAD@2004-01-02 | RAD | -0.281% | 24.6% | 87 |
| GEVO@2011-02-09 | GEVO | 0.275% | -24.0% | 63 |
| TECD@2004-01-02 | TECD | -0.242% | 21.2% | 119 |
| KMRT@2004-01-02 | SHLD | -0.237% | 20.7% | 136 |
| TIBX@2004-01-02 | TIBX | 0.235% | -20.6% | 15 |
| NVTL@2004-01-02 | INSG | 0.220% | -19.2% | 42 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.04546 | 151.2% | -6.8744% | 60.2% |  |
| 2021-04-19 | DTIL@2019-03-28 | DTIL | 0.34633 | -7.3% | -2.5274% | 22.1% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.02980 | 81.1% | -2.4159% | 21.1% |  |
| 2016-09-19 | TECD@2004-01-02 | TECD | -0.09549 | 22.3% | -2.1291% | 18.6% |  |
| 2016-06-29 | RH@2012-11-02 | RH | 0.21888 | 8.6% | 1.8904% | -16.5% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | 0.08695 | 21.2% | 1.8451% | -16.1% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | 0.05379 | 32.9% | 1.7690% | -15.5% |  |
| 2016-07-06 | VRX@2004-01-02 | VRX | -0.10176 | 15.6% | -1.5864% | 13.9% |  |
| 2021-04-08 | PTC@2004-01-02 | PAR | -0.05730 | 25.5% | -1.4609% | 12.8% |  |
| 2021-04-15 | GEVO@2011-02-09 | GEVO | -0.11584 | -12.0% | 1.3920% | -12.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.04 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **51,228**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
