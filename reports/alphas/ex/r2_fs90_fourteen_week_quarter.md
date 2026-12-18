# r2_fs90_fourteen_week_quarter

Anticipation +1: a fiscal Q4 predicted 14 weeks long (next fiscal year 371 days by the firm's 52/53-week rule, inferred from its last three fiscal-year ends), from 10 sessions before its expected release (F0's Q4 release + 371 days) through the release; anniversary -1: the quarter four quarters after a quarter of 96-100 days (the other quarters of 89-93 days), from 10 sessions before its expected release (the long quarter's release + 364 days) through the release; other names 0; no event: no position.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.55 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.59 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 91% / 59% / -19% |
| rank IC (1 session ahead), mean | -0.0044 |
| IC information ratio, annualised | -0.58 |
| IC t-stat (Newey-West, 10 lags) | -1.67 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 3.52% |
| daily turnover | 11.2% |
| cost-model cost a year | 8.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.29% / 1.86% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.50 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.44 | 0.46 |
| residual Sharpe after momentum and reversal | 0.55 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.56 |
| rank IC x 100 | -0.44 | 0.01 |
| IC t-stat | -1.67 | 0.04 |
| P&L t-stat, gross, unsmoothed | 1.37 | 1.46 |
| Sharpe, gross, best-net half-life | 0.52 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.38 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.52 | **0.55** | -0.04 | -0.09 | 0.00 |
| unsmoothed (h0) | 0.44 | 0.43 | -0.06 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.01 | -0.01 | 0.01 | 0.00 | -0.00 | -0.01 | 0.05 | -0.01 | -0.01 | 0.03 | -0.01 | 0.01 | -0.00 | -0.03 | 0.01 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.44 | 2.69% | 2.36% | 18.8% |
| 2 | 0.23 | 0.40 | 2.69% | 1.85% | 14.6% |
| 5 | 0.35 | 0.52 | 3.52% | 1.42% | 11.2% |
| 10 | 0.24 | 0.40 | 1.88% | 1.01% | 8.0% |
| 20 | 0.13 | 0.29 | 0.74% | 0.70% | 5.5% |
| 40 | -0.24 | -0.06 | -1.02% | 0.51% | 4.0% |
| 60 | -0.37 | -0.19 | -1.42% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.44 | -0.41 | -0.34 | -0.27 | -0.12 | -0.10 | -0.39 | -0.39 | -0.45 | -0.40 | -0.46 | -0.51 | -0.29 | -0.29 | -0.36 | -0.22 | -0.06 | -0.15 | -0.25 | -0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.52 | 1.31 | 2.12 | 1.83 | 1.52 | 1.31 |
| 2013 | -0.60 | 1.25 | 1.03 | 0.12 | -0.20 | 1.25 | 1.03 |
| 2014 | -0.73 | -1.16 | -1.26 | -0.92 | -1.04 | -1.16 | -1.26 |
| 2015 | 0.37 | 1.89 | 1.66 | 1.42 | 1.10 | 1.89 | 1.66 |
| 2016 | 0.37 | 0.88 | 0.68 | 0.30 | 0.09 | 0.88 | 0.68 |
| 2017 | -0.82 | 0.68 | 0.45 | -0.04 | -0.27 | 0.68 | 0.45 |
| 2018 | 0.02 | 0.23 | 0.13 | 0.58 | 0.39 | 0.23 | 0.13 |
| 2019 | -1.67 | -0.96 | -1.14 | -0.67 | -0.87 | -0.96 | -1.14 |
| 2020 | 1.06 | 1.69 | 1.55 | 1.88 | 1.68 | 1.69 | 1.55 |
| 2021 | -2.19 | 0.86 | 0.66 | 1.28 | 1.00 | 0.86 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.52

- Top 1% of name-days: 91% of the gross P&L (59% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 5.54% against 5.15%).
- Against the market: long side 3.29% a year (Sharpe 0.49), short side 1.86% (Sharpe 0.22; positive = its names lagged the market); long share 64%. Raw: long 9.10%, short -3.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.84% | 0.25 | 0.27 |
| mid | 21% | 1.06% | 0.18 | 0.27 |
| high | 44% | 2.25% | 0.46 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.586% | -30.8% | 696 |
| SKY@2004-01-02 | SKY | 0.640% | 12.4% | 657 |
| KORS@2011-12-15 | CPRI | 0.630% | 12.2% | 1953 |
| SVU@2004-01-02 |  | -0.620% | -12.0% | 1020 |
| LIZ@2004-01-02 |  | 0.529% | 10.3% | 1283 |
| DBRN@2004-01-02 | ASNA | -0.515% | -10.0% | 1136 |
| NCLH@2013-01-18 | NCLH | -0.506% | -9.8% | 1703 |
| WGO@2004-01-02 | WGO | 0.504% | 9.8% | 1703 |
| NTAP@2004-01-02 | NTAP | -0.501% | -9.7% | 2154 |
| RI@2004-01-02 | RT | 0.442% | 8.6% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.30781 | 47.2% | -14.5328% | -28.3% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26466 | 25.7% | 6.7990% | 13.2% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.30167 | 18.9% | 5.6917% | 11.1% |  |
| 2014-05-28 | DAKT@2004-01-02 | DAKT | 0.30156 | -18.5% | -5.5643% | -10.8% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.15507 | -29.9% | -4.6407% | -9.0% |  |
| 2015-08-25 | DAKT@2004-01-02 | DAKT | -0.20501 | -20.3% | 4.1558% | 8.1% |  |
| 2012-12-12 | CENTA@2007-02-06 | CENTA | 0.23369 | -15.6% | -3.6483% | -7.1% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.11841 | 29.8% | 3.5335% | 6.9% |  |
| 2012-11-28 | GMCR@2004-01-02 | GMCR | 0.12666 | 27.3% | 3.4607% | 6.7% |  |
| 2021-07-27 | LW@2016-11-10 | LW | -0.25315 | -13.5% | 3.4239% | 6.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 98% of the gross P&L (61% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 5.71% against 5.22%).
- Against the market: long side 4.03% a year (Sharpe 0.50), short side 1.16% (Sharpe 0.12; positive = its names lagged the market); long share 78%. Raw: long 10.58%, short -5.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 1.16% | 0.13 | 0.21 |
| mid | 38% | 2.00% | 0.28 | 0.21 |
| high | 40% | 2.07% | 0.38 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.846% | -35.3% | 537 |
| SKY@2004-01-02 | SKY | 1.060% | 20.3% | 522 |
| DBRN@2004-01-02 | ASNA | -0.976% | -18.7% | 882 |
| WGO@2004-01-02 | WGO | 0.696% | 13.3% | 1347 |
| LZB@2004-01-02 | LZB | -0.692% | -13.2% | 1703 |
| SONO@2018-08-02 | SONO | 0.629% | 12.0% | 417 |
| FSLR@2006-11-17 | FSLR | 0.609% | 11.7% | 1703 |
| SGH@2017-05-24 | SGH | 0.581% | 11.1% | 548 |
| WDC@2004-01-02 | WDC | 0.540% | 10.3% | 1703 |
| RECN@2004-01-02 | RGP | 0.465% | 8.9% | 1555 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.37692 | 47.2% | -17.7957% | -34.1% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.35087 | -29.9% | -10.5002% | -20.1% |  |
| 2017-06-21 | LZB@2004-01-02 | LZB | -0.41235 | 22.1% | -9.1284% | -17.5% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.42966 | 18.9% | 8.1065% | 15.5% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26553 | 25.7% | 6.8214% | 13.1% |  |
| 2014-05-28 | DAKT@2004-01-02 | DAKT | 0.30189 | -18.5% | -5.5704% | -10.7% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.16710 | 29.8% | 4.9865% | 9.6% |  |
| 2016-03-14 | TFM@2010-11-05 | TFM | 0.19137 | 23.5% | 4.5053% | 8.6% |  |
| 2012-12-12 | CENTA@2007-02-06 | CENTA | 0.28487 | -15.6% | -4.4474% | -8.5% |  |
| 2021-07-27 | LW@2016-11-10 | LW | -0.32481 | -13.5% | 4.3931% | 8.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.51 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **61,434**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
