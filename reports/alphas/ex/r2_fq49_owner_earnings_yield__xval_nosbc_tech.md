# r2_fq49_owner_earnings_yield__xval_nosbc_tech

__xval_nosbc within technology and drugs (2-digit SIC 28, 35, 36, 38, 73; names outside at 0).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 12% / -29% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.51 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 2.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.94% / -0.74% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.23 |
| residual Sharpe after momentum and reversal | 0.59 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.35 |
| rank IC x 100 | 0.16 | 0.28 |
| IC t-stat | 1.51 | 2.33 |
| P&L t-stat, gross, unsmoothed | 1.16 | 0.70 |
| Sharpe, gross, best-net half-life | 0.40 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.05 |
| best-net half-life | 0 | 0 |
| style R² | 0.42 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.59** | -0.28 | 0.02 | 0.17 |
| unsmoothed (h0) | 0.40 | 0.59 | -0.28 | 0.02 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.32 | 0.02 | 0.05 | -0.07 | -0.40 | -0.02 | -0.40 | 0.07 | 0.28 | 0.27 | 0.51 | 0.31 | -0.27 | 0.42 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.40 | 0.42% | 0.54% | 4.3% |
| 2 | 0.04 | 0.24 | 0.11% | 0.37% | 2.9% |
| 5 | -0.03 | 0.16 | -0.10% | 0.34% | 2.7% |
| 10 | -0.07 | 0.12 | -0.22% | 0.32% | 2.5% |
| 20 | -0.10 | 0.08 | -0.31% | 0.30% | 2.4% |
| 40 | -0.14 | 0.04 | -0.42% | 0.29% | 2.3% |
| 60 | -0.16 | 0.03 | -0.46% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.13 | 0.11 | 0.10 | 0.09 | 0.08 | 0.08 | 0.07 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 | 0.03 | 0.04 | 0.03 | 0.03 | 0.03 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.61 | 0.25 | 0.61 | 0.25 | 0.61 | 0.25 |
| 2013 | 0.40 | 1.54 | 1.17 | 1.54 | 1.17 | 1.54 | 1.17 |
| 2014 | 0.78 | 2.36 | 2.01 | 2.36 | 2.01 | 2.36 | 2.01 |
| 2015 | -0.06 | 0.23 | -0.08 | 0.23 | -0.08 | 0.23 | -0.08 |
| 2016 | 0.88 | 2.28 | 2.00 | 2.28 | 2.00 | 2.28 | 2.00 |
| 2017 | 0.05 | -1.22 | -1.53 | -1.22 | -1.53 | -1.22 | -1.53 |
| 2018 | -0.07 | 0.35 | 0.07 | 0.35 | 0.07 | 0.35 | 0.07 |
| 2019 | -0.43 | -0.79 | -1.05 | -0.79 | -1.05 | -0.79 | -1.05 |
| 2020 | -0.83 | -1.39 | -1.56 | -1.39 | -1.56 | -1.39 | -1.56 |
| 2021 | 0.71 | 1.87 | 1.65 | 1.87 | 1.65 | 1.87 | 1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: -39% of the gross P&L (12% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.43% against 1.20%).
- Against the market: long side 1.94% a year (Sharpe 0.79), short side -0.74% (Sharpe -0.20; positive = its names lagged the market); long share 161%. Raw: long 9.82%, short -8.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.59% | 0.33 | 0.39 |
| mid | -1% | -0.01% | -0.00 | 0.33 |
| high | 52% | 0.62% | 0.51 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.114% | 9.5% | 2100 |
| AVII@2004-01-02 | SRPT | -0.108% | -9.0% | 2327 |
| MNK@2013-07-01 | MNK | -0.106% | -8.8% | 1302 |
| AMD@2004-01-02 | AMD | -0.094% | -7.8% | 1532 |
| MOV@2004-01-02 | MOV | 0.093% | 7.8% | 2454 |
| WHR@2004-01-02 | WHR | -0.087% | -7.2% | 2517 |
| AEGR@2010-10-22 | AEGR | -0.085% | -7.1% | 817 |
| FTNT@2009-11-18 | FTNT | 0.084% | 7.0% | 2456 |
| RUBI@2014-04-02 | MGNI | -0.079% | -6.6% | 944 |
| ITCI@2014-01-31 | ITCI | -0.078% | -6.5% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00196 | 230.9% | -0.4519% | -3.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00497 | 87.7% | 0.4358% | 3.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00222 | 168.1% | -0.3738% | -3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00204 | 171.6% | -0.3495% | -2.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00174 | 193.5% | -0.3374% | -2.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00401 | 83.0% | 0.3326% | 2.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00162 | 199.7% | -0.3242% | -2.7% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00395 | 66.3% | 0.2623% | 2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00141 | 172.2% | -0.2432% | -2.0% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00374 | 60.6% | 0.2267% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.10 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **60,300**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
