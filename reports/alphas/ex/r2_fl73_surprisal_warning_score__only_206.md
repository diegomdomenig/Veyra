# r2_fl73_surprisal_warning_score__only_206

FL73 single component 206: minus the sum over the firm's 8-K item 2.06 events (known by 15:30, member on the known day, within 5 sessions counted once) of 0.5^((t - t0)/126), kernel cut at 1,003 sessions; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.12 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.10 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2366% / 22% / -838% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0023 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.10 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / 0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.09 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.03 | -0.11 |
| residual Sharpe after momentum and reversal | -0.12 | -0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | -0.09 |
| rank IC x 100 | 0.24 | -0.09 |
| IC t-stat | 1.99 | -0.93 |
| P&L t-stat, gross, unsmoothed | 0.10 | -0.35 |
| Sharpe, gross, best-net half-life | 0.07 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.33 |
| best-net half-life | 10 | 10 |
| style R² | 0.35 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.07 | **-0.12** | 0.15 | 0.02 | 0.17 |
| unsmoothed (h0) | 0.03 | -0.16 | 0.16 | 0.01 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.06 | 0.23 | 0.04 | -0.07 | 0.08 | 0.37 | -0.03 | 0.37 | 0.02 | -0.31 | -0.34 | -0.29 | -0.37 | 0.28 | 0.35 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.03 | -0.46% | 0.26% | 2.1% |
| 2 | -0.23 | 0.05 | -0.41% | 0.25% | 2.0% |
| 5 | -0.22 | 0.07 | -0.38% | 0.24% | 1.9% |
| 10 | -0.22 | 0.07 | -0.37% | 0.24% | 1.9% |
| 20 | -0.22 | 0.06 | -0.38% | 0.24% | 1.9% |
| 40 | -0.23 | 0.06 | -0.38% | 0.23% | 1.9% |
| 60 | -0.23 | 0.06 | -0.38% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.25 | 0.25 | 0.25 | 0.24 | 0.24 | 0.25 | 0.25 | 0.25 | 0.25 | 0.26 | 0.25 | 0.26 | 0.26 | 0.25 | 0.25 | 0.26 | 0.26 | 0.26 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 0.33 | -0.06 | 0.31 | -0.09 | 0.33 | -0.06 |
| 2013 | 0.27 | -0.25 | -0.63 | -0.29 | -0.69 | -0.25 | -0.63 |
| 2014 | 1.01 | 0.89 | 0.56 | 0.93 | 0.59 | 0.89 | 0.56 |
| 2015 | 0.44 | 0.26 | -0.10 | 0.07 | -0.31 | 0.26 | -0.10 |
| 2016 | -0.11 | 0.18 | -0.15 | 0.05 | -0.29 | 0.18 | -0.15 |
| 2017 | 0.32 | 0.81 | 0.49 | 0.82 | 0.49 | 0.81 | 0.49 |
| 2018 | -0.58 | -0.16 | -0.46 | -0.13 | -0.44 | -0.16 | -0.46 |
| 2019 | -0.21 | -0.35 | -0.62 | -0.32 | -0.60 | -0.35 | -0.62 |
| 2020 | -0.01 | 0.97 | 0.74 | 0.94 | 0.70 | 0.97 | 0.74 |
| 2021 | 0.86 | -1.59 | -1.82 | -1.69 | -1.92 | -1.59 | -1.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.07

- Top 1% of name-days: -2366% of the gross P&L (22% of the absolute contributions); top 10 names: -838%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.16% against 0.12%).
- Against the market: long side -0.04% a year (Sharpe -0.04), short side 0.16% (Sharpe 0.07; positive = its names lagged the market); long share -36%. Raw: long 7.83%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.06% | 0.06 | 0.28 |
| mid | 102% | 0.12% | 0.12 | 0.30 |
| high | -51% | -0.06% | -0.06 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.133% | -114.7% | 2285 |
| SPWRA@2008-09-30 | SPWR | -0.126% | -108.6% | 2331 |
| LSCC@2004-01-02 | LSCC | -0.125% | -107.5% | 1933 |
| CWH@2016-10-07 | CWH | -0.096% | -82.7% | 1070 |
| LOW@2004-01-02 | LOW | -0.092% | -79.0% | 2517 |
| OLN@2004-01-02 | OLN | -0.087% | -75.0% | 2517 |
| MOH@2004-01-02 | MOH | -0.080% | -69.4% | 2517 |
| MELI@2007-08-10 | MELI | -0.080% | -68.6% | 2517 |
| MTSI@2012-03-15 | MTSI | -0.079% | -67.7% | 1723 |
| FSLR@2006-11-17 | FSLR | -0.075% | -64.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00334 | 134.8% | -0.4501% | -38.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00431 | 92.6% | -0.3991% | -34.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00331 | 103.9% | -0.3442% | -29.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00334 | 92.7% | -0.3096% | -26.7% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | -0.00417 | -60.4% | 0.2515% | 21.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00271 | 87.0% | -0.2355% | -20.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00332 | 67.9% | -0.2255% | -19.5% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00351 | 60.2% | -0.2113% | -18.2% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.00361 | 57.4% | -0.2075% | -17.9% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00338 | -60.0% | 0.2027% | 17.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: -4935% of the gross P&L (22% of the absolute contributions); top 10 names: -1711%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.10% against 0.06%).
- Against the market: long side -0.07% a year (Sharpe -0.07), short side 0.12% (Sharpe 0.06; positive = its names lagged the market); long share -117%. Raw: long 7.80%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.03% | 0.03 | 0.28 |
| mid | 118% | 0.07% | 0.07 | 0.30 |
| high | -70% | -0.04% | -0.04 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.132% | -232.7% | 2285 |
| LSCC@2004-01-02 | LSCC | -0.125% | -219.9% | 1933 |
| SPWRA@2008-09-30 | SPWR | -0.116% | -204.1% | 2331 |
| CWH@2016-10-07 | CWH | -0.098% | -172.6% | 1070 |
| OLN@2004-01-02 | OLN | -0.091% | -160.0% | 2517 |
| LOW@2004-01-02 | LOW | -0.090% | -158.9% | 2517 |
| MTSI@2012-03-15 | MTSI | -0.084% | -148.3% | 1723 |
| MELI@2007-08-10 | MELI | -0.080% | -141.3% | 2517 |
| MOH@2004-01-02 | MOH | -0.079% | -138.9% | 2517 |
| FAF@2004-01-02 |  | -0.076% | -134.0% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00331 | 134.8% | -0.4458% | -78.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00419 | 92.6% | -0.3882% | -68.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00332 | 103.9% | -0.3448% | -60.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00330 | 92.7% | -0.3056% | -53.7% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | -0.00419 | -60.4% | 0.2529% | 44.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00269 | 87.0% | -0.2343% | -41.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00330 | 67.9% | -0.2242% | -39.4% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00347 | 60.2% | -0.2091% | -36.8% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.00363 | 57.4% | -0.2083% | -36.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00337 | -60.0% | 0.2023% | 35.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.12 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **63,030**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
