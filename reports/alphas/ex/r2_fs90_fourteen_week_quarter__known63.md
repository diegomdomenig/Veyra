# r2_fs90_fourteen_week_quarter__known63

As __known21, +1 for 63 sessions from the filing.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.50 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.44 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 336% / 52% / 52% |
| rank IC (1 session ahead), mean | -0.0043 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -2.33 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 1.43% |
| daily turnover | 5.3% |
| cost-model cost a year | 2.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.44% / -1.10% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.42 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.35 | 0.35 |
| residual Sharpe after momentum and reversal | 0.50 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.43 |
| rank IC x 100 | -0.43 | -0.16 |
| IC t-stat | -2.33 | -1.06 |
| P&L t-stat, gross, unsmoothed | 1.11 | 1.12 |
| Sharpe, gross, best-net half-life | 0.43 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.30 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.43 | **0.50** | -0.05 | -0.10 | 0.01 |
| unsmoothed (h0) | 0.35 | 0.43 | -0.05 | -0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.05 | -0.04 | 0.04 | -0.01 | -0.06 | -0.05 | 0.05 | -0.00 | 0.02 | 0.02 | -0.02 | -0.03 | -0.04 | -0.05 | 0.02 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.35 | 0.57% | 1.07% | 8.5% |
| 2 | 0.16 | 0.36 | 0.89% | 0.80% | 6.3% |
| 5 | 0.26 | 0.43 | 1.43% | 0.67% | 5.3% |
| 10 | 0.20 | 0.36 | 1.00% | 0.57% | 4.5% |
| 20 | 0.10 | 0.27 | 0.42% | 0.47% | 3.7% |
| 40 | 0.13 | 0.31 | 0.45% | 0.39% | 3.1% |
| 60 | 0.13 | 0.33 | 0.42% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.43 | -0.40 | -0.40 | -0.31 | -0.30 | -0.27 | -0.34 | -0.36 | -0.33 | -0.33 | -0.24 | -0.21 | -0.16 | -0.13 | -0.07 | -0.14 | -0.07 | -0.14 | -0.23 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 2.13 | 1.90 | 2.53 | 2.18 | 2.13 | 1.90 |
| 2013 | -0.27 | -0.72 | -0.98 | -0.47 | -0.86 | -0.72 | -0.98 |
| 2014 | 0.21 | 0.93 | 0.74 | 0.97 | 0.69 | 0.93 | 0.74 |
| 2015 | -0.71 | -1.16 | -1.38 | -0.61 | -0.97 | -1.16 | -1.38 |
| 2016 | -0.01 | 0.80 | 0.58 | 1.05 | 0.76 | 0.80 | 0.58 |
| 2017 | -0.53 | 0.44 | 0.34 | -0.02 | -0.20 | 0.44 | 0.34 |
| 2018 | -0.49 | 1.83 | 1.65 | 1.02 | 0.80 | 1.83 | 1.65 |
| 2019 | -1.35 | 0.40 | 0.27 | 0.11 | -0.05 | 0.40 | 0.27 |
| 2020 | -0.64 | -0.04 | -0.22 | -0.28 | -0.54 | -0.04 | -0.22 |
| 2021 | -0.50 | -0.41 | -0.62 | -0.22 | -0.50 | -0.41 | -0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.43

- Top 1% of name-days: 336% of the gross P&L (52% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 2.40% against 2.34%).
- Against the market: long side 3.44% a year (Sharpe 0.58), short side -1.10% (Sharpe -0.43; positive = its names lagged the market); long share 147%. Raw: long 11.35%, short -9.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.50% | 0.12 | 0.32 |
| mid | 40% | 0.94% | 0.30 | 0.31 |
| high | 38% | 0.90% | 0.31 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | 0.989% | 42.2% | 1470 |
| CREE@2004-01-02 | WOLF | 0.662% | 28.2% | 2516 |
| FNSR@2004-01-02 |  | -0.515% | -21.9% | 1948 |
| DLTH@2015-11-20 | DLTH | -0.474% | -20.2% | 815 |
| CBRL@2004-01-02 | CBRL | 0.432% | 18.4% | 2516 |
| COHR@2004-01-02 | COHR | -0.299% | -12.8% | 2516 |
| EAT@2004-01-02 | EAT | -0.272% | -11.6% | 2516 |
| TTPH@2013-03-20 | TTPH | 0.248% | 10.6% | 332 |
| VSAT@2004-01-02 | VSAT | 0.224% | 9.6% | 2516 |
| AVGO@2009-08-06 | AVGO | 0.222% | 9.5% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-03 | BOOT@2014-10-30 | BOOT | 0.29913 | 17.9% | 5.3415% | 22.8% |  |
| 2019-01-09 | SGH@2017-05-24 | SGH | 0.16000 | -25.0% | -4.0062% | -17.1% |  |
| 2017-08-02 | BOOT@2014-10-30 | BOOT | 0.16090 | 17.0% | 2.7366% | 11.7% |  |
| 2017-09-25 | BOOT@2014-10-30 | BOOT | 0.29532 | 8.9% | 2.6198% | 11.2% |  |
| 2014-08-12 | LIZ@2004-01-02 | KATE | 0.09420 | -25.4% | -2.3919% | -10.2% |  |
| 2019-03-15 | CREE@2004-01-02 | CREE | 0.36608 | 6.2% | 2.2551% | 9.6% |  |
| 2015-09-11 | FNSR@2004-01-02 | FNSR | 0.12093 | -18.4% | -2.2303% | -9.5% |  |
| 2017-10-20 | BOOT@2014-10-30 | BOOT | 0.28187 | 7.8% | 2.1964% | 9.4% |  |
| 2017-09-01 | BOOT@2014-10-30 | BOOT | 0.28482 | 7.2% | 2.0395% | 8.7% |  |
| 2017-09-05 | BOOT@2014-10-30 | BOOT | 0.30213 | -5.8% | -1.7404% | -7.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: 403% of the gross P&L (53% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.91% against 1.88%).
- Against the market: long side 3.34% a year (Sharpe 0.58), short side -1.46% (Sharpe -0.58; positive = its names lagged the market); long share 178%. Raw: long 11.27%, short -9.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.72% | 0.19 | 0.31 |
| mid | 26% | 0.48% | 0.15 | 0.30 |
| high | 36% | 0.67% | 0.21 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CREE@2004-01-02 | WOLF | 0.736% | 39.2% | 2454 |
| FNSR@2004-01-02 |  | -0.516% | -27.5% | 1886 |
| BOOT@2014-10-30 | BOOT | 0.338% | 18.0% | 1411 |
| DLTH@2015-11-20 | DLTH | -0.328% | -17.5% | 756 |
| EAT@2004-01-02 | EAT | -0.319% | -17.0% | 2454 |
| CBRL@2004-01-02 | CBRL | 0.300% | 16.0% | 2454 |
| SFIX@2017-11-17 | SFIX | 0.295% | 15.7% | 788 |
| COHR@2004-01-02 | COHR | -0.281% | -15.0% | 2454 |
| SYMC@2004-01-02 | NLOK | 0.281% | 15.0% | 2454 |
| PGTI@2006-06-28 | PGTI | 0.264% | 14.1% | 811 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-09 | SGH@2017-05-24 | SGH | 0.18701 | -25.0% | -4.6827% | -25.0% |  |
| 2017-08-02 | BOOT@2014-10-30 | BOOT | 0.20375 | 17.0% | 3.4654% | 18.5% |  |
| 2019-03-15 | CREE@2004-01-02 | CREE | 0.38347 | 6.2% | 2.3622% | 12.6% |  |
| 2017-09-01 | BOOT@2014-10-30 | BOOT | 0.30429 | 7.2% | 2.1788% | 11.6% |  |
| 2014-08-12 | LIZ@2004-01-02 | KATE | 0.07821 | -25.4% | -1.9859% | -10.6% |  |
| 2019-08-13 | SYMC@2004-01-02 | SYMC | 0.28815 | 6.7% | 1.9281% | 10.3% |  |
| 2017-08-29 | BOOT@2014-10-30 | BOOT | 0.30435 | -6.0% | -1.8268% | -9.7% |  |
| 2017-09-05 | BOOT@2014-10-30 | BOOT | 0.31712 | -5.8% | -1.8267% | -9.7% |  |
| 2014-02-14 | VSAT@2004-01-02 | VSAT | 0.21170 | 8.1% | 1.7229% | 9.2% |  |
| 2018-09-07 | AVGO@2009-08-06 | AVGO | 0.21481 | 7.7% | 1.6520% | 8.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.56 | -0.50 |

## Trials

Trials in this window, every evaluation counted: **62,050**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
