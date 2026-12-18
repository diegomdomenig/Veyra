# r2_ps18_lowvol_move_rev__mirror

Mirror (registered diagnostic): weights clip(1 + av, 0, 2), the heavy-volume part of the move weighs more, k = 3.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.00** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.04 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.35 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.50 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.00 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 17.5% |
| cost-model cost a year | 5.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / 0.87% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.00 | 0.79 |
| residual Sharpe after momentum and reversal | 0.65 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.82 |
| rank IC x 100 | 0.19 | 0.32 |
| IC t-stat | 1.35 | 1.78 |
| P&L t-stat, gross, unsmoothed | 2.50 | 2.29 |
| Sharpe, gross, best-net half-life | 0.57 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.63 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.00 | **0.65** | -0.01 | 0.74 | 0.76 |
| unsmoothed (h0) | 1.00 | 0.65 | -0.01 | 0.74 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.36 | -0.01 | -0.10 | 0.07 | 0.24 | -0.44 | -0.53 | -0.13 | -0.32 | 0.22 | 0.32 | 0.24 | 0.23 | -0.08 | 0.63 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.00 | 1.00 | -6.33% | 9.24% | 73.3% |
| 2 | -0.73 | 0.95 | -2.58% | 5.68% | 45.0% |
| 5 | -0.30 | 0.85 | -1.11% | 4.01% | 31.8% |
| 10 | -0.08 | 0.78 | -0.30% | 2.98% | 23.7% |
| 20 | -0.05 | 0.57 | -0.19% | 2.21% | 17.5% |
| 40 | -0.16 | 0.29 | -0.66% | 1.65% | 13.1% |
| 60 | -0.24 | 0.13 | -1.08% | 1.41% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.12 | -0.00 | -0.08 | -0.02 | 0.06 | -0.10 | -0.16 | -0.10 | 0.07 | 0.23 | 0.08 | -0.02 | -0.06 | -0.03 | 0.05 | 0.03 | 0.06 | -0.11 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.85 | 4.14 | -2.18 | 4.14 | -2.18 | 2.17 | 1.24 |
| 2013 | 0.38 | 2.31 | -5.20 | 2.31 | -5.20 | 0.02 | -1.18 |
| 2014 | -0.02 | -0.23 | -4.98 | -0.23 | -4.98 | -0.79 | -1.55 |
| 2015 | 0.27 | 1.02 | -3.27 | 1.02 | -3.27 | -0.90 | -1.54 |
| 2016 | -0.39 | 0.01 | -4.42 | 0.01 | -4.42 | 1.07 | 0.16 |
| 2017 | 0.28 | 1.02 | -4.26 | 1.02 | -4.26 | 0.56 | -0.39 |
| 2018 | 0.39 | 1.86 | -3.14 | 1.86 | -3.14 | -0.10 | -1.00 |
| 2019 | -0.52 | -0.69 | -5.35 | -0.69 | -5.35 | 1.95 | 1.06 |
| 2020 | 0.73 | 2.16 | 0.84 | 2.16 | 0.84 | 0.94 | 0.65 |
| 2021 | -0.05 | 0.20 | -2.15 | 0.20 | -2.15 | 1.17 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.00

- Top 1% of name-days: 49% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 3.17% against 3.16%).
- Against the market: long side 1.67% a year (Sharpe 1.03), short side 1.50% (Sharpe 0.91; positive = its names lagged the market); long share 53%. Raw: long 9.55%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.09% | 0.93 | 0.33 |
| mid | 40% | 1.26% | 0.93 | 0.34 |
| high | 26% | 0.82% | 0.62 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.057% | -1.8% | 2285 |
| AVII@2004-01-02 | SRPT | -0.033% | -1.0% | 2327 |
| SLCA@2012-02-01 | SLCA | 0.032% | 1.0% | 1740 |
| GCO@2004-01-02 | GCO | 0.028% | 0.9% | 2517 |
| VRX@2004-01-02 | BHC | 0.027% | 0.8% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.027% | 0.8% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.026% | 0.8% | 1951 |
| INSM@2004-01-02 | INSM | 0.025% | 0.8% | 2054 |
| XONE@2013-02-07 |  | -0.025% | -0.8% | 1185 |
| COKE@2004-01-02 | COKE | -0.025% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00076 | 295.4% | 0.2233% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2226% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00107 | 193.5% | 0.2073% | 0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00107 | 172.2% | 0.1841% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1801% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00115 | 140.1% | 0.1612% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1490% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00108 | 134.8% | -0.1458% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00147 | 95.2% | -0.1396% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00072 | 171.6% | 0.1242% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.24 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **17,040**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
