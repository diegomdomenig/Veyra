# r2_ps18_lowvol_move_rev__thin5

Only the below-median-volume days of the last 5 (weight 2, the others 0): -sum / sqrt 5.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.08 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 106% / 11% / 2% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.56 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 15% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.56 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 9.4% |
| cost-model cost a year | 3.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.36% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.61 |
| residual Sharpe after momentum and reversal | -0.08 | -0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.60 |
| rank IC x 100 | -0.15 | -0.07 |
| IC t-stat | -1.56 | -0.50 |
| P&L t-stat, gross, unsmoothed | 1.65 | 1.58 |
| Sharpe, gross, best-net half-life | 0.31 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.06 |
| best-net half-life | 40 | 40 |
| style R² | 0.63 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **-0.08** | -0.01 | 0.55 | 0.83 |
| unsmoothed (h0) | 0.68 | -0.08 | -0.01 | 0.55 | 0.83 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.32 | 0.03 | -0.12 | 0.07 | 0.16 | -0.60 | -0.35 | -0.26 | -0.33 | 0.26 | 0.36 | 0.21 | 0.26 | -0.18 | 0.63 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.56 | 0.68 | -5.75% | 7.01% | 55.7% |
| 2 | -1.28 | 0.61 | -2.97% | 4.14% | 32.8% |
| 5 | -0.76 | 0.61 | -1.78% | 2.96% | 23.5% |
| 10 | -0.40 | 0.63 | -0.96% | 2.20% | 17.5% |
| 20 | -0.23 | 0.51 | -0.58% | 1.61% | 12.8% |
| 40 | -0.22 | 0.31 | -0.59% | 1.19% | 9.4% |
| 60 | -0.23 | 0.21 | -0.66% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.12 | -0.14 | -0.20 | -0.22 | -0.18 | -0.15 | -0.11 | -0.09 | -0.01 | -0.06 | -0.08 | -0.09 | -0.11 | -0.00 | 0.02 | -0.04 | -0.07 | -0.08 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 1.15 | -4.94 | 1.15 | -4.94 | 0.74 | -0.01 |
| 2013 | -0.14 | 0.97 | -5.84 | 0.97 | -5.84 | 0.10 | -0.81 |
| 2014 | -0.35 | -0.64 | -5.65 | -0.64 | -5.65 | 0.04 | -0.61 |
| 2015 | -0.25 | 0.31 | -3.80 | 0.31 | -3.80 | -1.86 | -2.32 |
| 2016 | -0.43 | -0.43 | -4.75 | -0.43 | -4.75 | 1.42 | 0.71 |
| 2017 | -0.10 | 0.87 | -4.70 | 0.87 | -4.70 | 1.19 | 0.31 |
| 2018 | -0.06 | 0.28 | -4.61 | 0.28 | -4.61 | 0.47 | -0.19 |
| 2019 | -0.54 | -0.98 | -5.66 | -0.98 | -5.66 | 1.49 | 0.86 |
| 2020 | 0.51 | 2.30 | 0.87 | 2.30 | 0.87 | 0.38 | 0.10 |
| 2021 | -0.11 | 0.78 | -2.00 | 0.78 | -2.00 | 0.46 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 106% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.43% against 1.51%).
- Against the market: long side 0.81% a year (Sharpe 0.57), short side 0.71% (Sharpe 0.70; positive = its names lagged the market); long share 53%. Raw: long 8.69%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.04% | 0.03 | 0.34 |
| mid | 59% | 0.89% | 0.85 | 0.33 |
| high | 39% | 0.59% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.037% | -2.4% | 1338 |
| GCO@2004-01-02 | GCO | 0.029% | 1.9% | 2517 |
| AVII@2004-01-02 | SRPT | -0.027% | -1.8% | 2327 |
| DDS@2004-01-02 | DDS | 0.026% | 1.7% | 2517 |
| LE@2014-04-07 | LE | -0.026% | -1.7% | 1701 |
| MTZ@2004-01-02 | MTZ | 0.024% | 1.6% | 2517 |
| PETD@2004-01-02 | PDCE | 0.024% | 1.6% | 2517 |
| DXPE@2004-01-02 | DXPE | -0.024% | -1.6% | 2161 |
| NBR@2004-01-02 | NBR | 0.023% | 1.5% | 2078 |
| HOLI@2008-08-01 | HOLI | 0.023% | 1.5% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00065 | 281.1% | -0.1828% | -1.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00133 | 109.7% | 0.1456% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1441% | 1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00067 | 199.7% | -0.1345% | -0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00076 | 168.1% | -0.1273% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1253% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00094 | 130.0% | 0.1221% | 0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00109 | 99.8% | -0.1088% | -0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00073 | 146.0% | 0.1059% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00035 | 295.4% | 0.1048% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.05 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **17,362**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
