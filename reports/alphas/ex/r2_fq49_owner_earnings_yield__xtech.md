# r2_fq49_owner_earnings_yield__xtech

The main score outside technology and drugs (names inside at 0).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 13% / -49% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.58 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 2.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.32 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.28% / 1.47% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.54 |
| residual Sharpe after momentum and reversal | 0.60 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.57 |
| rank IC x 100 | 0.23 | 0.27 |
| IC t-stat | 2.58 | 2.88 |
| P&L t-stat, gross, unsmoothed | 1.32 | 1.64 |
| Sharpe, gross, best-net half-life | 0.45 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.31 |
| best-net half-life | 0 | 0 |
| style R² | 0.51 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.60** | -0.23 | 0.03 | 0.15 |
| unsmoothed (h0) | 0.45 | 0.60 | -0.23 | 0.03 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.07 | -0.36 | -0.05 | 0.06 | -0.09 | -0.40 | -0.05 | -0.41 | 0.10 | 0.33 | 0.31 | 0.57 | 0.34 | -0.24 | 0.51 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.45 | 0.44% | 0.50% | 4.0% |
| 2 | 0.08 | 0.31 | 0.22% | 0.36% | 2.8% |
| 5 | 0.01 | 0.23 | 0.02% | 0.32% | 2.6% |
| 10 | -0.04 | 0.16 | -0.12% | 0.30% | 2.4% |
| 20 | -0.08 | 0.12 | -0.22% | 0.29% | 2.3% |
| 40 | -0.10 | 0.09 | -0.28% | 0.28% | 2.2% |
| 60 | -0.11 | 0.08 | -0.30% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.19 | 0.18 | 0.16 | 0.15 | 0.14 | 0.14 | 0.13 | 0.11 | 0.12 | 0.11 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.09 | 0.08 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 1.94 | 1.45 | 1.94 | 1.45 | 1.94 | 1.45 |
| 2013 | 0.59 | 1.07 | 0.61 | 1.07 | 0.61 | 1.07 | 0.61 |
| 2014 | 0.67 | 0.61 | 0.22 | 0.61 | 0.22 | 0.61 | 0.22 |
| 2015 | 0.23 | 0.69 | 0.35 | 0.69 | 0.35 | 0.69 | 0.35 |
| 2016 | 0.74 | 3.00 | 2.61 | 3.00 | 2.61 | 3.00 | 2.61 |
| 2017 | 0.11 | -1.04 | -1.40 | -1.04 | -1.40 | -1.04 | -1.40 |
| 2018 | -0.04 | -0.13 | -0.43 | -0.13 | -0.43 | -0.13 | -0.43 |
| 2019 | -0.51 | -1.20 | -1.49 | -1.20 | -1.49 | -1.20 | -1.49 |
| 2020 | -0.78 | -1.64 | -1.86 | -1.64 | -1.86 | -1.64 | -1.86 |
| 2021 | 1.05 | 2.62 | 2.44 | 2.62 | 2.44 | 2.62 | 2.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: -50% of the gross P&L (13% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.24% against 1.19%).
- Against the market: long side -0.28% a year (Sharpe -0.09), short side 1.47% (Sharpe 0.73; positive = its names lagged the market); long share -24%. Raw: long 7.60%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.59% | 0.48 | 0.33 |
| mid | 42% | 0.50% | 0.36 | 0.33 |
| high | 8% | 0.10% | 0.07 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.116% | 9.7% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.101% | -8.5% | 2478 |
| W@2014-10-02 | W | -0.087% | -7.3% | 1574 |
| BOOT@2014-10-30 | BOOT | -0.081% | -6.8% | 1471 |
| CVNA@2017-04-28 | CVNA | -0.080% | -6.7% | 903 |
| STRP@2013-08-01 |  | -0.078% | -6.5% | 565 |
| RUN@2015-08-05 | RUN | -0.072% | -6.1% | 1300 |
| AMRC@2010-07-22 | AMRC | -0.068% | -5.7% | 442 |
| EXAS@2004-01-02 | EXAS | -0.068% | -5.7% | 2468 |
| X@2004-01-02 | X | -0.068% | -5.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.00296 | 124.5% | -0.3689% | -3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00201 | 151.2% | -0.3036% | -2.6% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00450 | 60.2% | -0.2712% | -2.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00301 | 86.9% | -0.2614% | -2.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00226 | 112.4% | -0.2536% | -2.1% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | -0.00456 | -51.0% | 0.2328% | 2.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00204 | 108.3% | 0.2211% | 1.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00240 | 81.1% | -0.1948% | -1.6% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00250 | 70.5% | -0.1764% | -1.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00230 | 76.2% | 0.1754% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.15 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **58,312**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
