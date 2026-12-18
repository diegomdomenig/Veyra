# r2_fq49_owner_earnings_yield__cfo_xebit

Rank of TTM operating cash flow / EV less its fit on the rank of EBIT / EV: the accrual part alone (no stock pay, capex or interest terms).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 12% / -25% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.43 |
| residual Sharpe after momentum and reversal | 0.76 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.46 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 0.95 | 0.94 |
| P&L t-stat, gross, unsmoothed | 1.16 | 1.30 |
| Sharpe, gross, best-net half-life | 0.40 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.24 |
| best-net half-life | 0 | 0 |
| style R² | 0.68 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.76** | -0.39 | 0.01 | 0.36 |
| unsmoothed (h0) | 0.40 | 0.76 | -0.39 | 0.01 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.07 | -0.36 | -0.01 | 0.07 | -0.13 | -0.58 | -0.02 | -0.55 | 0.06 | 0.38 | 0.44 | 0.55 | 0.39 | -0.36 | 0.68 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.40 | 0.41% | 0.52% | 4.1% |
| 2 | 0.07 | 0.28 | 0.21% | 0.36% | 2.9% |
| 5 | 0.01 | 0.21 | 0.04% | 0.33% | 2.6% |
| 10 | -0.02 | 0.16 | -0.07% | 0.31% | 2.4% |
| 20 | -0.05 | 0.13 | -0.16% | 0.29% | 2.3% |
| 40 | -0.09 | 0.09 | -0.26% | 0.28% | 2.2% |
| 60 | -0.11 | 0.07 | -0.33% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.10 | 0.07 | 0.05 | 0.05 | 0.03 | 0.02 | 0.01 | -0.00 | 0.00 | 0.00 | -0.00 | -0.01 | -0.01 | -0.00 | -0.01 | -0.02 | -0.03 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.29 | -0.16 | 0.29 | -0.16 | 0.29 | -0.16 |
| 2013 | 0.58 | 1.60 | 1.16 | 1.60 | 1.16 | 1.60 | 1.16 |
| 2014 | 1.15 | 1.84 | 1.43 | 1.84 | 1.43 | 1.84 | 1.43 |
| 2015 | -0.38 | -0.33 | -0.60 | -0.33 | -0.60 | -0.33 | -0.60 |
| 2016 | 1.22 | 3.02 | 2.75 | 3.02 | 2.75 | 3.02 | 2.75 |
| 2017 | -0.17 | -1.29 | -1.62 | -1.29 | -1.62 | -1.29 | -1.62 |
| 2018 | 0.12 | 0.43 | 0.09 | 0.43 | 0.09 | 0.43 | 0.09 |
| 2019 | -0.80 | -1.14 | -1.44 | -1.14 | -1.44 | -1.14 | -1.44 |
| 2020 | -1.27 | -1.17 | -1.34 | -1.17 | -1.34 | -1.17 | -1.34 |
| 2021 | 1.02 | 2.04 | 1.84 | 2.04 | 1.84 | 2.04 | 1.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: -0% of the gross P&L (12% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.25% against 1.18%).
- Against the market: long side 0.91% a year (Sharpe 0.60), short side 0.27% (Sharpe 0.13; positive = its names lagged the market); long share 77%. Raw: long 8.80%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.85% | 0.68 | 0.36 |
| mid | 0% | 0.00% | 0.00 | 0.33 |
| high | 27% | 0.32% | 0.26 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | -0.065% | -5.5% | 1532 |
| MU@2004-01-02 | MU | 0.057% | 4.8% | 2517 |
| STRP@2013-08-01 |  | -0.055% | -4.6% | 565 |
| MNK@2013-07-01 | MNK | -0.052% | -4.4% | 1302 |
| AVII@2004-01-02 | SRPT | -0.050% | -4.3% | 2327 |
| MOV@2004-01-02 | MOV | 0.049% | 4.2% | 2454 |
| CWEI@2004-01-02 |  | -0.048% | -4.0% | 1293 |
| NFLX@2004-01-02 | NFLX | -0.046% | -3.9% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.045% | -3.8% | 2477 |
| TDG@2006-03-15 | TDG | -0.044% | -3.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00156 | 168.1% | -0.2618% | -2.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00217 | 87.7% | 0.1905% | 1.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00218 | 86.9% | -0.1892% | -1.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00222 | 83.0% | 0.1843% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00105 | 171.6% | -0.1807% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 230.9% | -0.1781% | -1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00109 | 151.2% | -0.1653% | -1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00082 | 199.7% | -0.1630% | -1.4% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00243 | 60.2% | -0.1462% | -1.2% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00208 | 66.3% | 0.1382% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.07 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **59,754**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
