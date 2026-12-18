# r2_fc1_growth_accel_sur__acc2_sur

__acc2 standardised by its own previous 8 quarterly values (the catalogue's scaling on the two-quarter change).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -45% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.87 |
| IC t-stat (Newey-West, 10 lags) | 5.67 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 5.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.39 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / 0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.49 |
| residual Sharpe after momentum and reversal | 0.73 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.53 |
| rank IC x 100 | 0.47 | 0.51 |
| IC t-stat | 5.67 | 5.19 |
| P&L t-stat, gross, unsmoothed | 2.39 | 1.54 |
| Sharpe, gross, best-net half-life | 0.72 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.15 |
| best-net half-life | 40 | 60 |
| style R² | 0.44 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.73** | 0.22 | -0.03 | 0.36 |
| unsmoothed (h0) | 0.75 | 0.73 | 0.22 | -0.03 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.13 | 0.06 | -0.02 | 0.01 | -0.06 | 0.60 | -0.00 | 0.09 | 0.18 | -0.20 | -0.22 | -0.12 | -0.07 | 0.20 | 0.44 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.75 | 0.08% | 0.93% | 7.4% |
| 2 | 0.13 | 0.64 | 0.23% | 0.62% | 4.9% |
| 5 | 0.20 | 0.63 | 0.36% | 0.49% | 3.9% |
| 10 | 0.30 | 0.67 | 0.52% | 0.41% | 3.2% |
| 20 | 0.36 | 0.70 | 0.64% | 0.37% | 2.9% |
| 40 | 0.39 | 0.72 | 0.72% | 0.35% | 2.8% |
| 60 | 0.39 | 0.70 | 0.73% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.46 | 0.46 | 0.45 | 0.46 | 0.47 | 0.47 | 0.47 | 0.46 | 0.44 | 0.45 | 0.44 | 0.43 | 0.42 | 0.43 | 0.43 | 0.41 | 0.42 | 0.43 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 1.82 | 0.94 | 1.82 | 0.94 | 2.30 | 1.87 |
| 2013 | 0.57 | 1.55 | 0.28 | 1.55 | 0.28 | 1.31 | 0.76 |
| 2014 | 0.55 | 1.72 | 0.57 | 1.72 | 0.57 | 2.24 | 1.73 |
| 2015 | 0.69 | 1.63 | 0.86 | 1.63 | 0.86 | 1.05 | 0.73 |
| 2016 | 0.31 | -1.14 | -2.11 | -1.14 | -2.11 | -0.98 | -1.36 |
| 2017 | 0.48 | 2.17 | 1.19 | 2.17 | 1.19 | 1.80 | 1.39 |
| 2018 | 0.32 | 0.58 | -0.43 | 0.58 | -0.43 | -0.68 | -1.16 |
| 2019 | 0.28 | 0.73 | -0.08 | 0.73 | -0.08 | -0.05 | -0.40 |
| 2020 | 0.24 | -0.39 | -0.76 | -0.39 | -0.76 | -0.24 | -0.44 |
| 2021 | 0.85 | 1.73 | 1.04 | 1.73 | 1.04 | 2.20 | 1.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: -45% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.29% against 1.26%).
- Against the market: long side 1.30% a year (Sharpe 1.07), short side -0.05% (Sharpe -0.05; positive = its names lagged the market); long share 104%. Raw: long 9.17%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.40% | 0.52 | 0.30 |
| mid | 48% | 0.60% | 0.72 | 0.33 |
| high | 21% | 0.26% | 0.30 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.043% | 3.4% | 882 |
| UNFI@2004-01-02 | UNFI | -0.035% | -2.8% | 2239 |
| TWOU@2014-03-28 | TWOU | 0.035% | 2.8% | 1416 |
| BBBY@2004-01-02 | BBBY | -0.035% | -2.8% | 2327 |
| SIG@2004-11-16 | SIG | 0.034% | 2.7% | 2233 |
| SGMS@2004-01-02 | SGMS | -0.031% | -2.4% | 2226 |
| HA@2004-01-02 | HA | -0.030% | -2.4% | 2115 |
| OSUR@2004-01-02 | OSUR | 0.030% | 2.3% | 1157 |
| FLGT@2016-09-29 | FLGT | 0.028% | 2.2% | 402 |
| KEM@2010-06-22 |  | 0.027% | 2.1% | 846 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00143 | 151.2% | 0.2168% | 1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00161 | 130.4% | 0.2099% | 1.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00173 | 98.0% | 0.1691% | 1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00100 | 168.1% | -0.1684% | -1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00122 | 130.0% | -0.1584% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1489% | 1.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00160 | 83.0% | -0.1327% | -1.1% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00203 | -62.8% | 0.1276% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00094 | 134.8% | -0.1264% | -1.0% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.00198 | -60.9% | -0.1203% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.57 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **12,672**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
