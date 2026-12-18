# r2_xs21_ea_insider_contra_response__ctrl_ear_h10

Control: the earnings reaction alone, -EAR2 / sigma63[a] from a+2 on every SEC release event, decayed over 10 sessions (XS18's painting).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.73 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 29% / 64% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.68 |
| IC t-stat (Newey-West, 10 lags) | -1.85 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -3.72 |
| annual return, net of 5 bps | -1.65% |
| daily turnover | 26.3% |
| cost-model cost a year | 14.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 1.22% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.40 |
| residual Sharpe after momentum and reversal | 0.67 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.37 |
| rank IC x 100 | -0.11 | -0.14 |
| IC t-stat | -1.85 | -2.25 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.21 |
| Sharpe, gross, best-net half-life | 0.55 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.49 |
| best-net half-life | 2 | 2 |
| style R² | 0.07 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.67** | -0.15 | 0.24 | 0.06 |
| unsmoothed (h0) | 0.75 | 0.67 | -0.15 | 0.24 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.11 | -0.03 | -0.01 | -0.01 | 0.06 | -0.17 | -0.09 | -0.03 | -0.11 | 0.13 | 0.13 | 0.07 | 0.09 | -0.07 | 0.07 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | 0.75 | -3.03% | 6.32% | 50.1% |
| 2 | -0.47 | 0.55 | -1.65% | 3.31% | 26.3% |
| 5 | -0.72 | 0.19 | -1.64% | 1.82% | 14.4% |
| 10 | -0.86 | -0.13 | -1.59% | 1.09% | 8.7% |
| 20 | -0.88 | -0.35 | -1.64% | 0.74% | 5.9% |
| 40 | -0.93 | -0.53 | -1.87% | 0.56% | 4.4% |
| 60 | -0.95 | -0.60 | -2.01% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.14 | -0.13 | -0.14 | -0.15 | -0.11 | -0.11 | -0.11 | -0.15 | -0.10 | -0.04 | -0.07 | -0.05 | -0.07 | -0.08 | -0.02 | -0.08 | -0.09 | -0.08 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 0.86 | -0.79 | 0.86 | -0.79 | 0.96 | -0.13 |
| 2013 | -0.11 | 0.32 | -1.68 | 0.32 | -1.68 | -0.31 | -1.94 |
| 2014 | -0.13 | 0.25 | -1.21 | 0.25 | -1.21 | -0.38 | -1.54 |
| 2015 | -0.21 | 0.51 | -1.17 | 0.51 | -1.17 | 0.42 | -0.83 |
| 2016 | -0.37 | -0.87 | -2.39 | -0.87 | -2.39 | -0.05 | -1.17 |
| 2017 | -0.10 | 1.19 | -0.53 | 1.19 | -0.53 | 1.76 | 0.54 |
| 2018 | 0.10 | 2.41 | 0.93 | 2.41 | 0.93 | 0.74 | -0.36 |
| 2019 | -0.21 | 0.66 | -0.81 | 0.66 | -0.81 | -0.25 | -1.22 |
| 2020 | -0.14 | 1.40 | 0.56 | 1.40 | 0.56 | 0.98 | 0.35 |
| 2021 | -0.20 | 0.43 | -0.95 | 0.43 | -0.95 | 1.28 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: 78% of the gross P&L (29% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 3.38% against 3.53%).
- Against the market: long side 2.28% a year (Sharpe 0.58), short side 1.25% (Sharpe 0.31; positive = its names lagged the market); long share 65%. Raw: long 9.50%, short -5.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 107% | 3.77% | 1.16 | 0.31 |
| mid | -8% | -0.29% | -0.09 | 0.31 |
| high | 1% | 0.05% | 0.02 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCS@2004-01-02 | SCS | 0.617% | 17.5% | 301 |
| AZZ@2004-01-02 | AZZ | 0.408% | 11.6% | 346 |
| RECN@2004-01-02 | RGP | 0.369% | 10.5% | 298 |
| SGH@2017-05-24 | SGH | 0.345% | 9.8% | 103 |
| RAD@2004-01-02 | RAD | -0.311% | -8.8% | 150 |
| CMTL@2004-01-02 | CMTL | 0.310% | 8.8% | 391 |
| MPAA@2007-12-03 | MPAA | 0.305% | 8.6% | 191 |
| JBL@2004-01-02 | JBL | -0.297% | -8.4% | 360 |
| ADXS@2013-10-17 | ADXS | 0.279% | 7.9% | 94 |
| RH@2012-11-02 | RH | 0.237% | 6.7% | 293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-29 | MPAA@2007-12-03 | MPAA | 0.23736 | 8.7% | 2.0585% | 5.8% |  |
| 2020-04-08 | TPNL@2018-08-10 | PAYS | -0.11394 | 17.5% | -1.9990% | -5.7% |  |
| 2020-04-01 | SCVL@2004-01-02 | SCVL | -0.07896 | -20.3% | 1.6004% | 4.5% |  |
| 2020-04-09 | TPNL@2018-08-10 | PAYS | -0.11072 | -13.6% | 1.5023% | 4.3% |  |
| 2020-06-24 | ABM@2004-01-02 | ABM | -0.23122 | -6.4% | 1.4843% | 4.2% |  |
| 2016-06-24 | KFY@2004-01-02 | KFY | 0.15040 | -9.4% | -1.4073% | -4.0% |  |
| 2012-10-08 | PRGS@2004-01-02 | PRGS | -0.09961 | -13.8% | 1.3726% | 3.9% |  |
| 2020-04-09 | MOV@2004-01-02 | MOV | -0.05265 | 25.2% | -1.3289% | -3.8% |  |
| 2020-07-15 | AZZ@2004-01-02 | AZZ | 0.16733 | 7.2% | 1.2113% | 3.4% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.05421 | 21.2% | -1.1503% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.22 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **44,312**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
