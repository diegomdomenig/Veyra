# r2_an1_rc_quiet_signed__muted_all_dn

Down leg of muted_all: unconfirmed downgrades only, every other universe name at 0 (ungated rank).

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.22 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.40 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -272% / 29% / 33% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.59 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / 0.60% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.42 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.36 | 0.28 |
| residual Sharpe after momentum and reversal | 0.22 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.42 |
| rank IC x 100 | -0.10 | -0.29 |
| IC t-stat | -0.59 | -2.10 |
| P&L t-stat, gross, unsmoothed | 1.19 | 0.97 |
| Sharpe, gross, best-net half-life | 0.31 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.40 | **0.22** | 0.10 | 0.08 | 0.07 |
| unsmoothed (h0) | 0.36 | 0.19 | 0.10 | 0.11 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.14 | 0.23 | -0.09 | 0.10 | -0.10 | 0.36 | -0.18 | 0.29 | -0.19 | -0.25 | -0.22 | -0.23 | -0.17 | 0.18 | 0.34 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 0.36 | -2.26% | 3.04% | 24.2% |
| 2 | -0.47 | 0.40 | -1.19% | 1.94% | 15.4% |
| 5 | -0.35 | 0.40 | -0.78% | 1.42% | 11.2% |
| 10 | -0.33 | 0.30 | -0.65% | 0.99% | 7.8% |
| 20 | -0.28 | 0.24 | -0.50% | 0.69% | 5.5% |
| 40 | -0.18 | 0.27 | -0.31% | 0.51% | 4.0% |
| 60 | -0.11 | 0.31 | -0.19% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.17 | -0.11 | 0.01 | -0.05 | -0.05 | 0.05 | 0.01 | 0.08 | 0.06 | 0.24 | 0.04 | 0.11 | 0.11 | 0.13 | 0.11 | 0.08 | 0.06 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.66 | 0.44 | -0.44 | 0.67 | -0.74 | -0.50 | -0.97 |
| 2013 | -0.29 | 0.72 | -0.41 | 1.59 | -0.05 | 0.45 | -0.16 |
| 2014 | 0.36 | -0.48 | -1.38 | -0.45 | -1.75 | 0.77 | 0.26 |
| 2015 | -1.03 | 1.16 | 0.40 | 1.20 | -0.09 | 1.24 | 0.81 |
| 2016 | -0.28 | -0.48 | -1.21 | 0.11 | -1.07 | -1.38 | -1.74 |
| 2017 | 0.83 | 1.10 | 0.16 | 2.45 | 0.92 | 1.27 | 0.76 |
| 2018 | -0.04 | 0.02 | -0.73 | -0.38 | -1.60 | -1.26 | -1.69 |
| 2019 | -0.18 | -0.22 | -1.14 | -0.33 | -1.56 | 0.24 | -0.30 |
| 2020 | 0.32 | 0.96 | 0.40 | 0.39 | -0.42 | 0.42 | 0.09 |
| 2021 | 0.04 | 0.62 | 0.05 | -0.29 | -1.16 | 2.07 | 1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.40

- Top 1% of name-days: -272% of the gross P&L (29% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.85% against 0.89%).
- Against the market: long side -0.28% a year (Sharpe -0.21), short side 1.17% (Sharpe 0.47; positive = its names lagged the market); long share -32%. Raw: long 7.54%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.48% | 0.44 | 0.18 |
| mid | 72% | 0.64% | 0.46 | 0.30 |
| high | -26% | -0.23% | -0.13 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBF@2012-12-13 | PBF | -0.091% | -10.3% | 1965 |
| RCL@2004-01-02 | RCL | 0.086% | 9.7% | 2508 |
| JWN@2004-01-02 | JWN | 0.084% | 9.5% | 2508 |
| IPOA@2017-09-29 | SPCE | 0.076% | 8.6% | 543 |
| X@2004-01-02 | X | -0.075% | -8.4% | 2508 |
| Z@2011-07-20 | Z | 0.073% | 8.2% | 2382 |
| GME@2004-01-02 | GME | 0.072% | 8.1% | 2278 |
| CXO@2007-08-03 |  | -0.071% | -8.0% | 2276 |
| RUN@2015-08-05 | RUN | 0.070% | 8.0% | 1293 |
| CLVS@2011-11-16 | CLVS | 0.068% | 7.6% | 1904 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00661 | 95.2% | -0.6290% | -7.1% |  |
| 2018-01-08 | AXON@2015-06-11 | AXON | -0.01084 | -57.0% | 0.6175% | 7.0% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.01001 | 48.9% | -0.4897% | -5.5% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.00710 | 57.4% | -0.4075% | -4.6% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.01040 | 35.4% | -0.3682% | -4.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00335 | 108.3% | -0.3629% | -4.1% |  |
| 2021-08-05 | VNE@2018-07-02 | VNE | -0.01263 | 28.5% | -0.3596% | -4.1% |  |
| 2020-11-09 | MCS@2004-01-02 | MCS | -0.01157 | 30.9% | -0.3581% | -4.0% |  |
| 2017-08-08 | FGEN@2014-11-14 | FGEN | -0.00740 | 48.2% | -0.3569% | -4.0% |  |
| 2021-06-02 | DPHC@2019-04-17 | RIDE | -0.01796 | 19.7% | -0.3547% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -333% of the gross P&L (37% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.31% against 1.02%).
- Against the market: long side -0.32% a year (Sharpe -0.20), short side 1.36% (Sharpe 0.42; positive = its names lagged the market); long share -31%. Raw: long 6.27%, short -5.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.54% | 0.40 | 0.18 |
| mid | 104% | 1.06% | 0.63 | 0.28 |
| high | -56% | -0.57% | -0.25 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.283% | -27.8% | 1389 |
| MGNX@2013-10-10 | MGNX | -0.114% | -11.2% | 1623 |
| CLVS@2011-11-16 | CLVS | 0.108% | 10.6% | 1804 |
| GBX@2004-01-02 | GBX | 0.107% | 10.5% | 2384 |
| IPOA@2017-09-29 | SPCE | 0.101% | 9.9% | 494 |
| CLR@2007-05-15 | CLR | 0.100% | 9.8% | 2384 |
| PBF@2012-12-13 | PBF | -0.089% | -8.8% | 1848 |
| CD@2004-01-02 | CAR | -0.088% | -8.6% | 2384 |
| OKE@2004-01-02 | OKE | -0.088% | -8.6% | 2384 |
| JWN@2004-01-02 | JWN | 0.082% | 8.0% | 2384 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01977 | 95.2% | -1.8823% | -18.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00849 | 130.4% | -1.1067% | -10.9% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.01001 | 108.3% | -1.0845% | -10.6% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.02280 | 35.4% | -0.8072% | -7.9% |  |
| 2018-01-08 | AXON@2015-06-11 | AXON | -0.01295 | -57.0% | 0.7380% | 7.2% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.01491 | 48.9% | -0.7295% | -7.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00528 | 134.8% | -0.7113% | -7.0% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.01217 | -52.5% | 0.6394% | 6.3% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00818 | 76.6% | -0.6264% | -6.1% |  |
| 2021-05-27 | AMC@2013-12-18 | AMC | -0.01728 | 35.6% | -0.6148% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.29 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **88,391**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
