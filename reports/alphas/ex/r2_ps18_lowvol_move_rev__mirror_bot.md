# r2_ps18_lowvol_move_rev__mirror_bot

Mirror within the less liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.93 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.36 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.09 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -2.03 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 17.2% |
| cost-model cost a year | 8.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 0.33% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 0.84 |
| residual Sharpe after momentum and reversal | 0.54 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.88 |
| rank IC x 100 | 0.09 | 0.14 |
| IC t-stat | 0.93 | 1.26 |
| P&L t-stat, gross, unsmoothed | 2.36 | 2.35 |
| Sharpe, gross, best-net half-life | 0.41 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.11 |
| best-net half-life | 20 | 20 |
| style R² | 0.55 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **0.54** | 0.00 | 0.70 | 0.68 |
| unsmoothed (h0) | 0.95 | 0.54 | 0.00 | 0.70 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | 0.02 | -0.11 | 0.06 | 0.23 | -0.38 | -0.53 | -0.11 | -0.30 | 0.19 | 0.29 | 0.18 | 0.20 | -0.05 | 0.55 | -1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.09 | 0.95 | -6.61% | 9.36% | 74.3% |
| 2 | -0.93 | 0.77 | -3.26% | 5.69% | 45.2% |
| 5 | -0.56 | 0.64 | -2.00% | 4.00% | 31.7% |
| 10 | -0.33 | 0.58 | -1.16% | 2.96% | 23.5% |
| 20 | -0.26 | 0.41 | -0.94% | 2.17% | 17.2% |
| 40 | -0.34 | 0.15 | -1.29% | 1.61% | 12.8% |
| 60 | -0.41 | 0.01 | -1.60% | 1.38% | 10.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | -0.04 | -0.14 | -0.21 | -0.19 | -0.05 | -0.18 | -0.19 | -0.16 | 0.02 | 0.20 | 0.15 | 0.04 | -0.04 | -0.05 | -0.01 | 0.03 | 0.06 | -0.10 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 4.51 | -1.33 | 4.51 | -1.33 | 1.63 | 0.63 |
| 2013 | 0.07 | 1.25 | -5.10 | 1.25 | -5.10 | -1.53 | -2.75 |
| 2014 | 0.10 | -0.14 | -4.70 | -0.14 | -4.70 | -0.69 | -1.49 |
| 2015 | 0.12 | 0.68 | -3.50 | 0.68 | -3.50 | -0.70 | -1.41 |
| 2016 | -0.41 | -0.39 | -4.85 | -0.39 | -4.85 | 0.50 | -0.40 |
| 2017 | 0.21 | 0.64 | -3.87 | 0.64 | -3.87 | 0.65 | -0.28 |
| 2018 | 0.25 | 2.01 | -2.75 | 2.01 | -2.75 | -0.19 | -1.10 |
| 2019 | -0.53 | -1.02 | -5.62 | -1.02 | -5.62 | 1.48 | 0.58 |
| 2020 | 0.48 | 2.15 | 0.81 | 2.15 | 0.81 | 1.03 | 0.71 |
| 2021 | -0.02 | 0.36 | -2.33 | 0.36 | -2.33 | 1.03 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 3.01% against 3.01%).
- Against the market: long side 1.72% a year (Sharpe 0.73), short side 1.29% (Sharpe 0.57; positive = its names lagged the market); long share 57%. Raw: long 9.60%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.83% | 0.86 | 0.66 |
| mid | 39% | 1.17% | 0.74 | 0.34 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.065% | -2.2% | 297 |
| COKE@2004-01-02 | COKE | -0.048% | -1.6% | 2517 |
| INSM@2004-01-02 | INSM | 0.047% | 1.6% | 1991 |
| XONE@2013-02-07 |  | -0.047% | -1.6% | 1114 |
| KOP@2006-02-01 | KOP | 0.047% | 1.6% | 2517 |
| GCO@2004-01-02 | GCO | 0.046% | 1.5% | 2249 |
| QSII@2004-01-02 | NXGN | 0.044% | 1.4% | 2322 |
| HYH@2014-11-03 | AVNS | 0.041% | 1.4% | 1551 |
| MXWL@2004-01-02 | MXWL | -0.041% | -1.4% | 901 |
| GTHX@2017-05-17 | GTHX | -0.041% | -1.4% | 860 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00149 | 281.1% | -0.4199% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00189 | 193.5% | 0.3658% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00140 | 230.9% | -0.3242% | -1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00168 | 172.2% | 0.2887% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00184 | 145.0% | 0.2663% | 0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00152 | 171.6% | 0.2607% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00202 | 121.7% | 0.2454% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00201 | 119.6% | 0.2406% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00123 | 168.1% | 0.2064% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00217 | 95.1% | -0.2061% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.13 | -1.10 |

## Trials

Trials in this window, every evaluation counted: **18,006**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
