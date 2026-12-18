# r2_fc1_growth_accel_sur__acc2_sur

__acc2 standardised by its own previous 8 quarterly values (the catalogue's scaling on the two-quarter change).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.73 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -48% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.81 |
| IC t-stat (Newey-West, 10 lags) | 5.49 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 5.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.45 |
| residual Sharpe after momentum and reversal | 0.68 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.49 |
| rank IC x 100 | 0.46 | 0.50 |
| IC t-stat | 5.49 | 5.06 |
| P&L t-stat, gross, unsmoothed | 2.23 | 1.42 |
| Sharpe, gross, best-net half-life | 0.67 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.10 |
| best-net half-life | 40 | 40 |
| style R² | 0.43 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.68** | 0.22 | -0.04 | 0.36 |
| unsmoothed (h0) | 0.70 | 0.68 | 0.22 | -0.04 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.13 | 0.05 | -0.01 | 0.01 | -0.06 | 0.60 | 0.01 | 0.10 | 0.18 | -0.20 | -0.22 | -0.13 | -0.07 | 0.19 | 0.43 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.70 | 0.00% | 0.93% | 7.4% |
| 2 | 0.09 | 0.60 | 0.16% | 0.62% | 4.9% |
| 5 | 0.17 | 0.60 | 0.30% | 0.49% | 3.9% |
| 10 | 0.27 | 0.64 | 0.47% | 0.41% | 3.2% |
| 20 | 0.32 | 0.67 | 0.58% | 0.37% | 2.9% |
| 40 | 0.35 | 0.67 | 0.64% | 0.35% | 2.8% |
| 60 | 0.33 | 0.64 | 0.61% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.45 | 0.44 | 0.44 | 0.45 | 0.45 | 0.45 | 0.46 | 0.44 | 0.43 | 0.43 | 0.43 | 0.42 | 0.41 | 0.42 | 0.42 | 0.40 | 0.41 | 0.42 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 1.59 | 0.70 | 1.59 | 0.70 | 1.92 | 1.50 |
| 2013 | 0.53 | 1.48 | 0.20 | 1.48 | 0.20 | 1.15 | 0.60 |
| 2014 | 0.55 | 1.86 | 0.69 | 1.86 | 0.69 | 2.51 | 1.99 |
| 2015 | 0.66 | 1.38 | 0.62 | 1.38 | 0.62 | 0.83 | 0.52 |
| 2016 | 0.30 | -1.17 | -2.15 | -1.17 | -2.15 | -1.01 | -1.39 |
| 2017 | 0.47 | 2.27 | 1.30 | 2.27 | 1.30 | 1.98 | 1.58 |
| 2018 | 0.31 | 0.46 | -0.55 | 0.46 | -0.55 | -0.84 | -1.32 |
| 2019 | 0.30 | 0.73 | -0.07 | 0.73 | -0.07 | -0.08 | -0.43 |
| 2020 | 0.25 | -0.42 | -0.78 | -0.42 | -0.78 | -0.24 | -0.44 |
| 2021 | 0.84 | 1.76 | 1.06 | 1.76 | 1.06 | 2.24 | 1.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: -48% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.21% against 1.19%).
- Against the market: long side 1.25% a year (Sharpe 1.02), short side -0.07% (Sharpe -0.07; positive = its names lagged the market); long share 106%. Raw: long 9.12%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.38% | 0.49 | 0.30 |
| mid | 48% | 0.57% | 0.68 | 0.33 |
| high | 20% | 0.24% | 0.27 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.043% | 3.6% | 882 |
| BBBY@2004-01-02 | BBBY | -0.035% | -3.0% | 2327 |
| TWOU@2014-03-28 | TWOU | 0.035% | 2.9% | 1416 |
| UNFI@2004-01-02 | UNFI | -0.035% | -2.9% | 2239 |
| SIG@2004-11-16 | SIG | 0.034% | 2.9% | 2233 |
| SGMS@2004-01-02 | SGMS | -0.031% | -2.6% | 2226 |
| HA@2004-01-02 | HA | -0.030% | -2.5% | 2115 |
| OSUR@2004-01-02 | OSUR | 0.030% | 2.5% | 1157 |
| MNK@2013-07-01 | MNK | -0.029% | -2.4% | 1101 |
| FLGT@2016-09-29 | FLGT | 0.028% | 2.3% | 402 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00144 | 151.2% | 0.2174% | 1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00164 | 130.4% | 0.2140% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00101 | 168.1% | -0.1704% | -1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00172 | 98.0% | 0.1685% | 1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00122 | 130.0% | -0.1584% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1472% | 1.2% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00724 | 18.8% | -0.1361% | -1.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00163 | 83.0% | -0.1349% | -1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00095 | 134.8% | -0.1283% | -1.1% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00198 | -62.8% | 0.1244% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.56 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **56,058**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
