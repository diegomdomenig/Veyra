# r2_pr20_semibeta_spread__corr

Semicorrelations: (ρN − ρM⁻) ⟂ ρ over 252 sessions (no volatility scale).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.07 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 143% / 12% / -14% |
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.61 |
| IC t-stat (Newey-West, 10 lags) | -1.75 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0029 / -1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.43% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.23 |
| residual Sharpe after momentum and reversal | 0.07 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.23 |
| rank IC x 100 | -0.29 | -0.39 |
| IC t-stat | -1.75 | -1.98 |
| P&L t-stat, gross, unsmoothed | 0.73 | 0.64 |
| Sharpe, gross, best-net half-life | 0.20 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.01 |
| best-net half-life | 2 | 2 |
| style R² | 0.59 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.07** | -0.37 | 0.49 | 0.51 |
| unsmoothed (h0) | 0.28 | 0.07 | -0.37 | 0.49 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.27 | -0.01 | -0.02 | 0.01 | 0.26 | -0.52 | -0.45 | -0.02 | -0.19 | 0.11 | 0.26 | 0.20 | 0.22 | 0.05 | 0.59 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.28 | -0.30% | 1.01% | 8.0% |
| 2 | -0.04 | 0.20 | -0.13% | 0.55% | 4.4% |
| 5 | -0.07 | 0.16 | -0.20% | 0.43% | 3.4% |
| 10 | -0.12 | 0.09 | -0.35% | 0.37% | 2.9% |
| 20 | -0.19 | 0.02 | -0.52% | 0.32% | 2.6% |
| 40 | -0.25 | -0.05 | -0.68% | 0.30% | 2.4% |
| 60 | -0.31 | -0.11 | -0.84% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.30 | -0.31 | -0.34 | -0.34 | -0.35 | -0.34 | -0.36 | -0.35 | -0.35 | -0.34 | -0.36 | -0.37 | -0.37 | -0.37 | -0.38 | -0.37 | -0.39 | -0.38 | -0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 0.54 | -0.00 | 0.54 | -0.00 | 0.45 | 0.11 |
| 2013 | 0.00 | 0.00 | -0.62 | 0.00 | -0.62 | -0.05 | -0.44 |
| 2014 | -0.41 | -0.40 | -0.93 | -0.40 | -0.93 | -0.37 | -0.70 |
| 2015 | -1.73 | -1.22 | -1.58 | -1.22 | -1.58 | -1.32 | -1.54 |
| 2016 | 0.20 | 0.66 | 0.23 | 0.66 | 0.23 | 0.69 | 0.41 |
| 2017 | -0.06 | -0.28 | -0.85 | -0.28 | -0.85 | -0.03 | -0.38 |
| 2018 | -1.08 | -0.88 | -1.34 | -0.88 | -1.34 | -0.99 | -1.28 |
| 2019 | 0.05 | 0.99 | 0.57 | 0.99 | 0.57 | 1.10 | 0.83 |
| 2020 | 0.32 | 1.64 | 1.46 | 1.64 | 1.46 | 1.42 | 1.29 |
| 2021 | -0.03 | -0.19 | -0.73 | -0.19 | -0.73 | -0.23 | -0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: 143% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.94% against 0.96%).
- Against the market: long side 0.40% a year (Sharpe 0.24), short side 0.56% (Sharpe 0.30; positive = its names lagged the market); long share 42%. Raw: long 8.26%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.07% | 0.06 | 0.34 |
| mid | 44% | 0.42% | 0.32 | 0.34 |
| high | 48% | 0.47% | 0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | -0.038% | -3.9% | 2517 |
| CCw@2015-06-19 | CC | -0.033% | -3.5% | 1385 |
| SSYS@2004-01-02 | SSYS | -0.031% | -3.2% | 2517 |
| FIZ@2004-01-02 | FIZZ | -0.031% | -3.2% | 1471 |
| RRGB@2004-01-02 | RRGB | 0.030% | 3.1% | 2517 |
| TDSC@2004-01-02 | DDD | -0.029% | -3.0% | 2434 |
| OSUR@2004-01-02 | OSUR | -0.029% | -3.0% | 1363 |
| RH@2012-11-02 | RH | -0.028% | -3.0% | 2055 |
| PI@2016-07-21 | PI | 0.028% | 2.9% | 1113 |
| SAGE@2014-07-18 | SAGE | 0.028% | 2.9% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00061 | 295.4% | 0.1812% | 1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1442% | 1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00049 | 281.1% | -0.1375% | -1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00135 | 98.0% | -0.1321% | -1.4% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00138 | -91.8% | 0.1264% | 1.3% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00071 | 170.8% | 0.1218% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1188% | 1.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00138 | 85.8% | 0.1186% | 1.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00114 | 103.9% | -0.1184% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 130.4% | 0.1081% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.25 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **5,182**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
