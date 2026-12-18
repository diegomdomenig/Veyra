# r2_fq49_owner_earnings_yield__xval_nosbc_all

__xval_nosbc with the owner earnings and EBIT yields over EV_all (plus operating leases and pensions).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -16% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.35 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 3.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.49% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.55 |
| residual Sharpe after momentum and reversal | 0.86 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.64 |
| rank IC x 100 | 0.38 | 0.48 |
| IC t-stat | 3.35 | 3.77 |
| P&L t-stat, gross, unsmoothed | 1.84 | 1.58 |
| Sharpe, gross, best-net half-life | 0.64 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.27 |
| best-net half-life | 0 | 0 |
| style R² | 0.51 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.86** | -0.18 | -0.01 | 0.14 |
| unsmoothed (h0) | 0.64 | 0.86 | -0.18 | -0.01 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.36 | -0.00 | 0.06 | -0.11 | -0.38 | 0.02 | -0.48 | 0.13 | 0.31 | 0.29 | 0.54 | 0.35 | -0.28 | 0.51 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.64 | 0.61% | 0.51% | 4.1% |
| 2 | 0.19 | 0.48 | 0.42% | 0.36% | 2.9% |
| 5 | 0.12 | 0.40 | 0.26% | 0.33% | 2.6% |
| 10 | 0.08 | 0.34 | 0.17% | 0.31% | 2.5% |
| 20 | 0.05 | 0.30 | 0.10% | 0.29% | 2.3% |
| 40 | -0.01 | 0.24 | -0.02% | 0.28% | 2.2% |
| 60 | -0.03 | 0.22 | -0.06% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.32 | 0.29 | 0.27 | 0.26 | 0.25 | 0.23 | 0.23 | 0.22 | 0.21 | 0.22 | 0.21 | 0.21 | 0.21 | 0.22 | 0.21 | 0.20 | 0.20 | 0.19 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 0.82 | 0.25 | 0.82 | 0.25 | 0.82 | 0.25 |
| 2013 | 0.81 | 2.80 | 2.22 | 2.80 | 2.22 | 2.80 | 2.22 |
| 2014 | 1.12 | 2.01 | 1.51 | 2.01 | 1.51 | 2.01 | 1.51 |
| 2015 | 0.16 | 0.36 | -0.04 | 0.36 | -0.04 | 0.36 | -0.04 |
| 2016 | 1.07 | 3.20 | 2.81 | 3.20 | 2.81 | 3.20 | 2.81 |
| 2017 | 0.30 | -0.77 | -1.22 | -0.77 | -1.22 | -0.77 | -1.22 |
| 2018 | 0.43 | 0.74 | 0.36 | 0.74 | 0.36 | 0.74 | 0.36 |
| 2019 | -0.62 | -1.72 | -2.11 | -1.72 | -2.11 | -1.72 | -2.11 |
| 2020 | -0.87 | -1.48 | -1.74 | -1.48 | -1.74 | -1.48 | -1.74 |
| 2021 | 1.07 | 2.32 | 2.07 | 2.32 | 2.07 | 2.32 | 2.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: -16% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.49% against 1.37%).
- Against the market: long side 0.88% a year (Sharpe 0.64), short side 0.49% (Sharpe 0.32; positive = its names lagged the market); long share 64%. Raw: long 8.76%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.52% | 0.48 | 0.36 |
| mid | 25% | 0.34% | 0.31 | 0.32 |
| high | 37% | 0.51% | 0.59 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.060% | -4.4% | 1471 |
| MNK@2013-07-01 | MNK | -0.052% | -3.8% | 1302 |
| AVII@2004-01-02 | SRPT | -0.049% | -3.6% | 2327 |
| AMD@2004-01-02 | AMD | -0.046% | -3.3% | 1532 |
| MOV@2004-01-02 | MOV | 0.045% | 3.3% | 2454 |
| SGMS@2004-01-02 | SGMS | 0.044% | 3.2% | 2100 |
| ESV@2004-01-02 |  | 0.043% | 3.2% | 1658 |
| EXAS@2004-01-02 | EXAS | -0.043% | -3.1% | 2468 |
| ABFS@2004-01-02 | ARCB | 0.042% | 3.1% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.042% | 3.1% | 2456 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2263% | -1.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00179 | 112.4% | -0.2017% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00116 | 168.1% | -0.1956% | -1.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00222 | 87.7% | 0.1946% | 1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00098 | 171.6% | -0.1686% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00082 | 199.7% | -0.1645% | -1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00131 | 124.5% | -0.1631% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00078 | 193.5% | -0.1500% | -1.1% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00162 | 86.9% | -0.1403% | -1.0% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00199 | 66.3% | 0.1322% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.32 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **60,006**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
