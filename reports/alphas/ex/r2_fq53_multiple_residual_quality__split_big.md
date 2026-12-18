# r2_fq53_multiple_residual_quality__split_big

__split in the 1,000 largest names only.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.03 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -425% / 12% / 578% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.54 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0029 / -1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.11 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / -0.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | -0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.04 | -0.02 |
| residual Sharpe after momentum and reversal | 0.22 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | -0.03 |
| rank IC x 100 | -0.15 | -0.19 |
| IC t-stat | -1.54 | -1.75 |
| P&L t-stat, gross, unsmoothed | -0.11 | -0.07 |
| Sharpe, gross, best-net half-life | -0.10 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.26 |
| best-net half-life | 2 | 2 |
| style R² | 0.63 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.04 | **0.22** | -0.42 | 0.04 | 0.43 |
| unsmoothed (h0) | -0.04 | 0.22 | -0.42 | 0.04 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.09 | -0.32 | -0.03 | 0.05 | -0.01 | -0.64 | -0.00 | -0.49 | -0.05 | 0.39 | 0.37 | 0.46 | 0.38 | -0.30 | 0.63 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | -0.04 | -1.01% | 0.65% | 5.2% |
| 2 | -0.32 | -0.10 | -0.92% | 0.38% | 3.0% |
| 5 | -0.35 | -0.16 | -1.03% | 0.31% | 2.5% |
| 10 | -0.39 | -0.21 | -1.13% | 0.28% | 2.2% |
| 20 | -0.42 | -0.25 | -1.22% | 0.25% | 2.0% |
| 40 | -0.43 | -0.26 | -1.24% | 0.24% | 1.9% |
| 60 | -0.42 | -0.25 | -1.20% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.17 | -0.17 | -0.20 | -0.20 | -0.20 | -0.21 | -0.20 | -0.20 | -0.20 | -0.20 | -0.21 | -0.23 | -0.24 | -0.23 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.37 | -0.61 | -1.00 | -0.61 | -1.00 | -0.58 | -0.86 |
| 2013 | 0.37 | 1.31 | 0.86 | 1.31 | 0.86 | 1.22 | 0.90 |
| 2014 | 0.33 | 0.60 | 0.15 | 0.60 | 0.15 | 0.55 | 0.23 |
| 2015 | -0.33 | -0.62 | -1.01 | -0.62 | -1.01 | -0.65 | -0.93 |
| 2016 | 0.43 | 2.21 | 1.80 | 2.21 | 1.80 | 2.14 | 1.86 |
| 2017 | -0.18 | -0.84 | -1.32 | -0.84 | -1.32 | -1.10 | -1.43 |
| 2018 | -0.47 | -1.43 | -1.79 | -1.43 | -1.79 | -1.46 | -1.71 |
| 2019 | -0.50 | -0.30 | -0.59 | -0.30 | -0.59 | -0.17 | -0.37 |
| 2020 | -0.84 | -1.23 | -1.45 | -1.23 | -1.45 | -1.46 | -1.62 |
| 2021 | 0.07 | 1.25 | 1.04 | 1.25 | 1.04 | 1.24 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.04

- Top 1% of name-days: -425% of the gross P&L (12% of the absolute contributions); top 10 names: 578%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.10% against -0.11%).
- Against the market: long side 0.26% a year (Sharpe 0.13), short side -0.36% (Sharpe -0.12; positive = its names lagged the market); long share -241%. Raw: long 8.14%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | -0.04% | -0.15 | 0.03 |
| mid | 129% | -0.14% | -0.11 | 0.34 |
| high | -69% | 0.08% | 0.04 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.099% | 89.9% | 2478 |
| DPZ@2004-07-13 | DPZ | -0.088% | 79.9% | 2475 |
| ISIS@2004-01-02 | IONS | -0.083% | 75.3% | 2140 |
| NFLX@2004-01-02 | NFLX | -0.080% | 73.4% | 2507 |
| CSGP@2004-01-02 | CSGP | -0.074% | 67.8% | 2442 |
| MPWR@2004-11-19 | MPWR | -0.073% | 66.4% | 1543 |
| LYV@2005-12-22 | LYV | 0.073% | -66.1% | 2323 |
| MELI@2007-08-10 | MELI | -0.072% | 65.9% | 2517 |
| CREE@2004-01-02 | WOLF | -0.071% | 64.4% | 2277 |
| TYL@2004-01-02 | TYL | -0.067% | 61.2% | 2152 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00399 | 99.8% | -0.3983% | 36.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00340 | 112.2% | -0.3812% | 34.8% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00350 | -66.0% | 0.2308% | -21.1% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00305 | -72.0% | 0.2199% | -20.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00222 | 95.2% | -0.2118% | 19.3% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00284 | 74.3% | 0.2114% | -19.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00139 | 134.8% | 0.1873% | -17.1% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00322 | 57.0% | -0.1835% | 16.8% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.00307 | -59.7% | 0.1833% | -16.7% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00275 | 66.3% | -0.1826% | 16.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.13 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **68,490**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
