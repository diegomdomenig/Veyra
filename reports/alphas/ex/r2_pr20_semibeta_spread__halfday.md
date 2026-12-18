# r2_pr20_semibeta_spread__halfday

As the main one on two observations a day (overnight and open-to-close).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.19 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 216% / 13% / -0% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -2.10 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0031 / -2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.26% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.07 |
| residual Sharpe after momentum and reversal | 0.19 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.03 |
| rank IC x 100 | -0.31 | -0.44 |
| IC t-stat | -2.10 | -2.64 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.20 |
| Sharpe, gross, best-net half-life | 0.22 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.23 |
| best-net half-life | 2 | 2 |
| style R² | 0.63 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.19** | -0.40 | 0.41 | 0.53 |
| unsmoothed (h0) | 0.29 | 0.19 | -0.40 | 0.41 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.31 | 0.08 | -0.02 | 0.02 | 0.30 | -0.55 | -0.37 | 0.01 | -0.31 | 0.13 | 0.22 | 0.15 | 0.16 | 0.05 | 0.63 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.29 | -0.34% | 1.03% | 8.2% |
| 2 | -0.04 | 0.22 | -0.13% | 0.56% | 4.4% |
| 5 | -0.09 | 0.14 | -0.26% | 0.44% | 3.5% |
| 10 | -0.15 | 0.06 | -0.44% | 0.37% | 3.0% |
| 20 | -0.24 | -0.03 | -0.66% | 0.33% | 2.7% |
| 40 | -0.33 | -0.13 | -0.90% | 0.31% | 2.5% |
| 60 | -0.40 | -0.20 | -1.09% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.32 | -0.32 | -0.35 | -0.37 | -0.36 | -0.37 | -0.37 | -0.37 | -0.39 | -0.38 | -0.40 | -0.40 | -0.41 | -0.41 | -0.42 | -0.43 | -0.44 | -0.43 | -0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.56 | -0.17 | -0.69 | -0.17 | -0.69 | -0.29 | -0.62 |
| 2013 | -0.02 | 0.50 | -0.22 | 0.50 | -0.22 | 0.41 | -0.03 |
| 2014 | -0.22 | 0.07 | -0.57 | 0.07 | -0.57 | 0.18 | -0.23 |
| 2015 | -1.24 | -0.88 | -1.33 | -0.88 | -1.33 | -0.98 | -1.26 |
| 2016 | 0.05 | 0.56 | 0.14 | 0.56 | 0.14 | 0.56 | 0.29 |
| 2017 | 0.13 | -0.07 | -0.69 | -0.07 | -0.69 | 0.18 | -0.20 |
| 2018 | -0.95 | -1.01 | -1.53 | -1.01 | -1.53 | -1.11 | -1.43 |
| 2019 | 0.18 | 1.26 | 0.81 | 1.26 | 0.81 | 1.34 | 1.06 |
| 2020 | -0.16 | 1.39 | 1.20 | 1.39 | 1.20 | 1.13 | 0.99 |
| 2021 | -0.32 | -0.17 | -0.58 | -0.17 | -0.58 | -0.15 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: 216% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.84% against 0.93%).
- Against the market: long side 0.49% a year (Sharpe 0.25), short side 0.44% (Sharpe 0.26; positive = its names lagged the market); long share 52%. Raw: long 8.35%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.12% | 0.10 | 0.36 |
| mid | 64% | 0.60% | 0.47 | 0.34 |
| high | 23% | 0.21% | 0.14 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.045% | -4.8% | 1491 |
| MED@2004-01-02 | MED | -0.044% | -4.7% | 2517 |
| SIG@2004-11-16 | SIG | 0.043% | 4.6% | 2517 |
| AVII@2004-01-02 | SRPT | 0.042% | 4.5% | 2328 |
| SM@2004-01-02 | SM | 0.039% | 4.2% | 2307 |
| TGI@2004-01-02 | TGI | 0.039% | 4.2% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.038% | 4.0% | 1742 |
| AEGR@2010-10-22 | AEGR | -0.038% | -4.0% | 817 |
| TDSC@2004-01-02 | DDD | -0.038% | -4.0% | 2434 |
| NVAX@2004-01-02 | NVAX | -0.038% | -4.0% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00118 | 230.9% | 0.2730% | 2.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00178 | 140.1% | -0.2493% | -2.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00252 | 95.2% | -0.2404% | -2.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00103 | 172.2% | -0.1780% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00092 | 193.5% | 0.1779% | 1.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00119 | 130.0% | 0.1551% | 1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1538% | 1.6% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00140 | -91.8% | 0.1283% | 1.4% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00110 | 112.2% | -0.1233% | -1.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00119 | 101.1% | -0.1198% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.22 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **5,070**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
