# r2_fl73_surprisal_warning_score__only_301

FL73 single component 301: minus the sum over the firm's 8-K item 3.01 events (known by 15:30, member on the known day, within 5 sessions counted once) of 0.5^((t - t0)/126), kernel cut at 1,003 sessions; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -273% / 24% / -92% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.56 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.34% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.51 |
| residual Sharpe after momentum and reversal | 0.59 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.48 |
| rank IC x 100 | 0.20 | 0.39 |
| IC t-stat | 1.56 | 3.38 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.50 |
| Sharpe, gross, best-net half-life | 0.59 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.20 |
| best-net half-life | 0 | 0 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.59** | 0.06 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.59 | 0.59 | 0.06 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.05 | 0.06 | 0.02 | 0.00 | -0.10 | 0.18 | 0.07 | 0.15 | -0.03 | -0.07 | -0.10 | -0.16 | -0.09 | 0.03 | 0.08 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.59 | 0.39% | 0.37% | 2.9% |
| 2 | 0.21 | 0.54 | 0.35% | 0.33% | 2.6% |
| 5 | 0.18 | 0.50 | 0.31% | 0.30% | 2.4% |
| 10 | 0.16 | 0.47 | 0.28% | 0.29% | 2.3% |
| 20 | 0.12 | 0.43 | 0.21% | 0.27% | 2.1% |
| 40 | 0.04 | 0.34 | 0.07% | 0.26% | 2.0% |
| 60 | -0.01 | 0.28 | -0.02% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.18 | 0.19 | 0.18 | 0.18 | 0.18 | 0.17 | 0.19 | 0.19 | 0.18 | 0.18 | 0.16 | 0.17 | 0.17 | 0.17 | 0.19 | 0.18 | 0.17 | 0.18 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.98 | 0.53 | 0.98 | 0.53 | 0.98 | 0.53 |
| 2013 | 0.34 | -0.87 | -1.31 | -0.87 | -1.31 | -0.87 | -1.31 |
| 2014 | -0.63 | -0.46 | -0.84 | -0.46 | -0.84 | -0.46 | -0.84 |
| 2015 | 0.13 | 1.00 | 0.63 | 1.00 | 0.63 | 1.00 | 0.63 |
| 2016 | 0.17 | 1.15 | 0.80 | 1.15 | 0.80 | 1.15 | 0.80 |
| 2017 | 0.52 | 1.41 | 1.04 | 1.41 | 1.04 | 1.41 | 1.04 |
| 2018 | 1.38 | 2.58 | 2.20 | 2.58 | 2.20 | 2.58 | 2.20 |
| 2019 | 0.35 | 0.81 | 0.43 | 0.81 | 0.43 | 0.81 | 0.43 |
| 2020 | -0.10 | 0.39 | 0.10 | 0.39 | 0.10 | 0.39 | 0.10 |
| 2021 | -0.04 | -0.97 | -1.29 | -0.97 | -1.29 | -0.97 | -1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: -273% of the gross P&L (24% of the absolute contributions); top 10 names: -92%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.91% against 1.01%).
- Against the market: long side 0.40% a year (Sharpe 0.52), short side 0.34% (Sharpe 0.20; positive = its names lagged the market); long share 54%. Raw: long 8.29%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.25% | 0.22 | 0.34 |
| mid | 18% | 0.18% | 0.17 | 0.33 |
| high | 57% | 0.58% | 0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.112% | -11.1% | 2517 |
| UBNT@2011-10-14 | UI | -0.108% | -10.7% | 2307 |
| IMMU@2004-01-02 |  | -0.107% | -10.6% | 926 |
| CD@2004-01-02 | CAR | -0.097% | -9.5% | 2517 |
| PI@2016-07-21 | PI | -0.094% | -9.3% | 1113 |
| BIO@2004-01-02 | BIO | -0.088% | -8.7% | 2517 |
| CIR@2004-01-02 | CIR | -0.083% | -8.2% | 2454 |
| TDG@2006-03-15 | TDG | -0.082% | -8.1% | 2517 |
| AVGO@2009-08-06 | AVGO | -0.079% | -7.8% | 2517 |
| MRVL@2004-01-02 | MRVL | -0.077% | -7.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00357 | 114.4% | -0.4087% | -4.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00407 | 98.0% | -0.3987% | -3.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00399 | 99.8% | -0.3985% | -3.9% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00353 | 108.3% | -0.3828% | -3.8% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00405 | -73.9% | 0.2993% | 3.0% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00453 | -55.0% | 0.2494% | 2.5% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00422 | 59.0% | -0.2490% | -2.5% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00366 | 65.8% | -0.2409% | -2.4% |  |
| 2018-01-08 | AXON@2015-06-11 | AXON | -0.00411 | -57.0% | 0.2344% | 2.3% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.00446 | -49.9% | 0.2227% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.09 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **63,072**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
