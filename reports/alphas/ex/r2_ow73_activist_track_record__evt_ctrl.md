# r2_ow73_activist_track_record__evt_ctrl

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; control: every OW67 event, v, DECAY 126.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.24** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.20 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.43 / -0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -600% / 42% / -155% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0129 / 3.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.68 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.75% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.57% / -0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.24 | -0.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.24 | -0.09 |
| residual Sharpe after momentum and reversal | -0.20 | -0.18 |
| Sharpe, gross, returns clipped at ±30% | -0.43 | -0.29 |
| rank IC x 100 | 0.37 | -0.11 |
| IC t-stat | 2.17 | -0.80 |
| P&L t-stat, gross, unsmoothed | -0.68 | -0.26 |
| Sharpe, gross, best-net half-life | -0.26 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.25 |
| best-net half-life | 2 | 2 |
| style R² | 0.06 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.24 | **-0.20** | -0.12 | 0.03 | 0.02 |
| unsmoothed (h0) | -0.24 | -0.20 | -0.12 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.00 | 0.07 | 0.00 | 0.00 | 0.15 | -0.13 | -0.02 | -0.09 | -0.02 | 0.08 | 0.06 | -0.03 | 0.05 | -0.05 | 0.06 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | -0.24 | -1.80% | 0.66% | 5.2% |
| 2 | -0.47 | -0.26 | -1.75% | 0.51% | 4.1% |
| 5 | -0.47 | -0.28 | -1.77% | 0.47% | 3.7% |
| 10 | -0.50 | -0.32 | -1.88% | 0.44% | 3.5% |
| 20 | -0.57 | -0.39 | -2.09% | 0.41% | 3.3% |
| 40 | -0.67 | -0.49 | -2.36% | 0.38% | 3.0% |
| 60 | -0.72 | -0.53 | -2.42% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.36 | 0.36 | 0.35 | 0.33 | 0.34 | 0.33 | 0.33 | 0.35 | 0.38 | 0.39 | 0.41 | 0.42 | 0.41 | 0.44 | 0.43 | 0.43 | 0.46 | 0.42 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | -0.34 | -0.64 | -0.34 | -0.64 | -0.24 | -0.49 |
| 2013 | 0.46 | -0.44 | -0.73 | -0.44 | -0.73 | -0.44 | -0.69 |
| 2014 | 0.86 | -0.25 | -0.61 | -0.25 | -0.61 | -0.34 | -0.63 |
| 2015 | -0.40 | -1.30 | -1.62 | -1.30 | -1.62 | -1.51 | -1.78 |
| 2016 | -0.21 | 1.96 | 1.73 | 1.96 | 1.73 | 1.91 | 1.72 |
| 2017 | 0.30 | 0.28 | 0.03 | 0.28 | 0.03 | 0.17 | -0.03 |
| 2018 | -0.34 | -0.27 | -0.57 | -0.27 | -0.57 | -0.17 | -0.43 |
| 2019 | 0.97 | -0.69 | -0.98 | -0.69 | -0.98 | -0.56 | -0.80 |
| 2020 | -0.10 | -1.40 | -1.58 | -1.40 | -1.58 | -1.41 | -1.57 |
| 2021 | 1.53 | -0.22 | -0.40 | -0.22 | -0.40 | -0.30 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.24

- Top 1% of name-days: -600% of the gross P&L (42% of the absolute contributions); top 10 names: -155%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -1.45% against -0.89%).
- Against the market: long side -0.51% a year (Sharpe -0.12), short side -0.32% (Sharpe -0.18; positive = its names lagged the market); long share 61%. Raw: long 7.30%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | -0.38% | -0.15 | 0.36 |
| mid | 96% | -0.85% | -0.33 | 0.36 |
| high | -39% | 0.34% | 0.18 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.521% | -58.5% | 2285 |
| CWEI@2004-01-02 |  | 0.365% | -41.0% | 1340 |
| IPOA@2017-09-29 | SPCE | 0.295% | -33.1% | 545 |
| LXU@2004-01-02 | LXU | 0.198% | -22.3% | 1592 |
| RCAP@2013-06-05 | RCAP | -0.190% | 21.4% | 252 |
| MARA@2014-07-28 | MARA | 0.173% | -19.4% | 251 |
| VVI@2004-01-02 | VVI | 0.170% | -19.1% | 2517 |
| AXON@2015-06-11 | AXON | -0.154% | 17.3% | 191 |
| DNJR@2018-03-20 | BTBT | 0.153% | -17.2% | 190 |
| VRM@2020-06-09 | VRM | -0.152% | 17.0% | 149 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.01099 | 168.1% | 1.8467% | -20.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.01357 | 109.7% | 1.4884% | -16.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.01268 | 114.4% | 1.4500% | -16.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01509 | 92.8% | 1.3994% | -15.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01025 | 134.8% | 1.3825% | -15.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.01054 | 103.9% | 1.0954% | -12.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.01047 | 92.7% | 0.9704% | -10.9% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.01291 | -71.0% | -0.9170% | 10.3% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.01132 | 76.6% | 0.8668% | -9.8% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | 0.01160 | 65.4% | 0.7587% | -8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.15 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **64,794**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
