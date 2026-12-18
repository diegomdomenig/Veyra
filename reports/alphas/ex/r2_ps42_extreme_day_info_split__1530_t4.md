# r2_ps42_extreme_day_info_split__1530_t4

__1530 with event threshold |z| > 4.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 15% / 13% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0045 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.05% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.64 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.44 |
| residual Sharpe after momentum and reversal | -0.07 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.69 |
| rank IC x 100 | 0.15 | 0.15 |
| IC t-stat | 2.42 | 2.23 |
| P&L t-stat, gross, unsmoothed | 0.55 | 1.34 |
| Sharpe, gross, best-net half-life | 0.36 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.36 | **-0.07** | 0.15 | 0.21 | 0.25 |
| unsmoothed (h0) | 0.18 | 0.01 | 0.16 | 0.39 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.07 | 0.06 | -0.08 | 0.04 | 0.13 | 0.32 | -0.40 | 0.15 | 0.08 | -0.11 | -0.01 | 0.04 | -0.03 | 0.10 | 0.30 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | 0.18 | -7.67% | 8.91% | 70.7% |
| 2 | -0.66 | 0.10 | -3.87% | 4.24% | 33.6% |
| 5 | -0.68 | -0.09 | -2.95% | 2.32% | 18.4% |
| 10 | -0.45 | 0.03 | -1.54% | 1.39% | 11.0% |
| 20 | -0.15 | 0.26 | -0.40% | 0.84% | 6.6% |
| 40 | -0.02 | 0.34 | -0.05% | 0.54% | 4.3% |
| 60 | 0.02 | 0.36 | 0.03% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.05 | 0.05 | 0.04 | 0.12 | 0.06 | 0.08 | 0.07 | 0.05 | 0.06 | 0.02 | -0.02 | -0.01 | 0.07 | 0.03 | 0.01 | -0.01 | -0.02 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -0.10 | -0.59 | 0.20 | -1.31 | -0.10 | -0.59 |
| 2013 | 0.28 | -0.06 | -0.62 | 3.14 | 1.66 | -0.06 | -0.62 |
| 2014 | -0.10 | 0.07 | -0.44 | -0.60 | -2.03 | 0.07 | -0.44 |
| 2015 | 0.30 | -0.20 | -0.68 | -0.29 | -1.59 | -0.20 | -0.68 |
| 2016 | 0.13 | -0.66 | -1.16 | -0.14 | -1.46 | -0.66 | -1.16 |
| 2017 | 0.15 | 1.94 | 1.48 | 0.01 | -1.27 | 1.94 | 1.48 |
| 2018 | 0.15 | 0.54 | 0.11 | -1.35 | -2.47 | 0.54 | 0.11 |
| 2019 | 0.01 | -0.41 | -0.84 | 0.26 | -0.94 | -0.41 | -0.84 |
| 2020 | 0.18 | 0.56 | 0.39 | 0.25 | -0.30 | 0.56 | 0.39 |
| 2021 | 0.46 | 1.56 | 1.23 | 0.57 | -0.20 | 1.56 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.36

- Top 1% of name-days: -50% of the gross P&L (15% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.81% against 0.74%).
- Against the market: long side 0.72% a year (Sharpe 0.53), short side 0.05% (Sharpe 0.04; positive = its names lagged the market); long share 94%. Raw: long 8.57%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | -0.19% | -0.19 | 0.33 |
| mid | 67% | 0.50% | 0.47 | 0.35 |
| high | 59% | 0.44% | 0.49 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HUBS@2014-10-09 | HUBS | 0.055% | 7.4% | 1487 |
| TDSC@2004-01-02 | DDD | 0.053% | 7.1% | 2434 |
| SGMS@2004-01-02 | SGMS | -0.046% | -6.2% | 2517 |
| GME@2004-01-02 | GME | -0.046% | -6.2% | 2104 |
| ITMN@2004-01-02 |  | -0.044% | -5.9% | 691 |
| SOLR@2008-07-24 |  | 0.044% | 5.9% | 439 |
| ASGN@2004-01-02 | ASGN | -0.043% | -5.8% | 2336 |
| BOOT@2014-10-30 | BOOT | 0.041% | 5.6% | 1303 |
| PRTA@2012-12-21 | PRTA | 0.041% | 5.5% | 1709 |
| FLDM@2011-02-10 | FLDM | 0.041% | 5.5% | 681 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00247 | 170.8% | -0.4221% | -5.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00210 | 134.8% | -0.2837% | -3.8% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00297 | 78.6% | -0.2332% | -3.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00207 | 92.8% | -0.1916% | -2.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00150 | 124.5% | 0.1872% | 2.5% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.00352 | 52.4% | -0.1842% | -2.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00199 | 92.7% | -0.1842% | -2.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00139 | 121.7% | 0.1687% | 2.3% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | -0.00347 | 47.2% | -0.1638% | -2.2% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | 0.00295 | -54.9% | -0.1621% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -135% of the gross P&L (17% of the absolute contributions); top 10 names: -130%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 1.85% against 1.45%).
- Against the market: long side -1.67% a year (Sharpe -0.27), short side 3.07% (Sharpe 0.49; positive = its names lagged the market); long share -120%. Raw: long 3.18%, short -1.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.13% | -0.03 | 0.28 |
| mid | 10% | 0.15% | 0.03 | 0.30 |
| high | 99% | 1.44% | 0.36 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | -0.615% | -42.3% | 89 |
| HRTX@2014-01-23 | HRTX | -0.437% | -30.1% | 53 |
| GME@2004-01-02 | GME | -0.425% | -29.3% | 73 |
| ZOES@2014-04-11 | ZOES | -0.418% | -28.8% | 31 |
| RYTM@2017-10-05 | RYTM | 0.308% | 21.2% | 12 |
| VHC@2007-12-26 | VHC | -0.296% | -20.4% | 23 |
| MGNX@2013-10-10 | MGNX | -0.280% | -19.3% | 98 |
| TXMD@2013-04-23 | TXMD | 0.273% | 18.8% | 15 |
| TK@2004-01-02 | TK | -0.259% | -17.8% | 63 |
| BBIO@2019-06-27 | BBIO | 0.257% | 17.7% | 6 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-25 | ZOES@2014-04-11 | ZOES | 0.09815 | -40.2% | -3.9479% | -27.2% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.04412 | 74.1% | -3.2711% | -22.5% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.03016 | -72.0% | 2.1709% | 15.0% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | 0.07102 | -27.8% | -1.9735% | -13.6% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.03854 | 50.6% | 1.9491% | 13.4% |  |
| 2021-10-13 | ALLO@2018-10-11 | ALLO | -0.10285 | 18.7% | -1.9223% | -13.3% |  |
| 2018-06-19 | PTCT@2013-06-20 | PTCT | 0.05664 | -30.6% | -1.7317% | -11.9% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.03400 | -49.7% | -1.6890% | -11.6% |  |
| 2018-08-23 | AKN@2004-11-24 | AKRX | 0.09052 | -17.6% | -1.5895% | -11.0% |  |
| 2016-09-16 | AERI@2013-10-25 | AERI | 0.11352 | 13.9% | 1.5798% | 10.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.13 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **37,228**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
