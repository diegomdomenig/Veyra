# r2_fq2_cbop_true__cfo_aavg

(CFO + R&D) / average assets (this and a year earlier).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.40** |
| Sharpe, gross, unsmoothed | 1.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.45 / 1.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.59 / 1.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -15% / 13% / 8% |
| rank IC (1 session ahead), mean | 0.0093 |
| IC information ratio, annualised | 2.84 |
| IC t-stat (Newey-West, 10 lags) | 8.36 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0093 / 8.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.99 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.13 |
| Sharpe, net, traded one session later | 1.03 |
| Sharpe, net of the cost model ($100M) | 0.79 |
| annual return, net of 5 bps | 2.49% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.74% / 1.34% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.40 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.40 | 0.65 |
| residual Sharpe after momentum and reversal | 1.45 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 1.59 | 0.79 |
| rank IC x 100 | 0.93 | 1.06 |
| IC t-stat | 8.36 | 6.95 |
| P&L t-stat, gross, unsmoothed | 3.99 | 1.90 |
| Sharpe, gross, best-net half-life | 1.40 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.13 | 0.49 |
| best-net half-life | 0 | 0 |
| style R² | 0.35 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.40 | **1.45** | 0.19 | -0.05 | 0.17 |
| unsmoothed (h0) | 1.40 | 1.45 | 0.19 | -0.05 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.19 | -0.11 | 0.09 | 0.00 | -0.11 | 0.31 | 0.08 | 0.20 | 0.16 | -0.23 | -0.31 | 0.15 | -0.28 | 0.21 | 0.35 | 1.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.13 | 1.40 | 2.49% | 0.35% | 2.8% |
| 2 | 1.04 | 1.30 | 2.29% | 0.31% | 2.5% |
| 5 | 0.99 | 1.24 | 2.17% | 0.30% | 2.3% |
| 10 | 0.96 | 1.21 | 2.10% | 0.29% | 2.3% |
| 20 | 0.95 | 1.20 | 2.07% | 0.28% | 2.2% |
| 40 | 0.96 | 1.20 | 2.07% | 0.27% | 2.2% |
| 60 | 0.96 | 1.21 | 2.07% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.93 | 0.90 | 0.87 | 0.86 | 0.85 | 0.84 | 0.84 | 0.83 | 0.83 | 0.81 | 0.81 | 0.81 | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 | 0.79 | 0.79 | 0.79 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | -0.57 | -0.92 | -0.57 | -0.92 | -0.57 | -0.92 |
| 2013 | 0.17 | 0.39 | -0.02 | 0.39 | -0.02 | 0.39 | -0.02 |
| 2014 | 1.07 | 0.61 | 0.29 | 0.61 | 0.29 | 0.61 | 0.29 |
| 2015 | 1.06 | 2.92 | 2.59 | 2.92 | 2.59 | 2.92 | 2.59 |
| 2016 | 0.58 | 1.03 | 0.71 | 1.03 | 0.71 | 1.03 | 0.71 |
| 2017 | 1.25 | 1.20 | 0.91 | 1.20 | 0.91 | 1.20 | 0.91 |
| 2018 | 2.05 | 3.74 | 3.48 | 3.74 | 3.48 | 3.74 | 3.48 |
| 2019 | 0.10 | -1.49 | -1.80 | -1.49 | -1.80 | -1.49 | -1.80 |
| 2020 | 0.74 | 1.34 | 1.12 | 1.34 | 1.12 | 1.34 | 1.12 |
| 2021 | 2.16 | 3.38 | 3.17 | 3.38 | 3.17 | 3.38 | 3.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.40

- Top 1% of name-days: -15% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.59 (return a year 3.36% against 3.09%).
- Against the market: long side 1.74% a year (Sharpe 0.84), short side 1.34% (Sharpe 0.71; positive = its names lagged the market); long share 57%. Raw: long 9.61%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.23% | 1.19 | 0.33 |
| mid | 27% | 0.83% | 0.80 | 0.34 |
| high | 33% | 1.03% | 0.91 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.074% | 2.4% | 2424 |
| MED@2004-01-02 | MED | 0.064% | 2.1% | 2465 |
| DPZ@2004-07-13 | DPZ | 0.052% | 1.7% | 2477 |
| EXAS@2004-01-02 | EXAS | -0.051% | -1.7% | 2469 |
| TASR@2004-01-02 | AXON | 0.051% | 1.6% | 2266 |
| ALNY@2004-05-28 | ALNY | -0.050% | -1.6% | 2517 |
| TWP@2004-01-02 | TREX | 0.050% | 1.6% | 2429 |
| GME@2004-01-02 | GME | -0.049% | -1.6% | 2285 |
| EDMC@2009-10-02 | EDMC | 0.048% | 1.6% | 147 |
| ALGN@2004-01-02 | ALGN | 0.046% | 1.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00159 | 230.9% | 0.3664% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00123 | 295.4% | -0.3645% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00119 | 281.1% | -0.3346% | -1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00178 | 168.1% | -0.2997% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00195 | 130.4% | 0.2547% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00153 | 146.0% | 0.2236% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00123 | 171.6% | -0.2102% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00119 | 170.8% | -0.2024% | -0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00098 | 199.7% | 0.1963% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1898% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.96 | 0.79 | 1.07 |

## Trials

Trials in this window, every evaluation counted: **53,468**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
