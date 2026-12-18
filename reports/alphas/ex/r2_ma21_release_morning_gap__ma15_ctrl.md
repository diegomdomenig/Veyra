# r2_ma21_release_morning_gap__ma15_ctrl

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: control: MA15's main score (joint five-factor exposures x factor moves to 15:30, orthogonal to the move to 15:30) on these release days, hold 1.

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.56 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.62 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 13% / 11% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 1.24 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.67 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.67 |
| residual Sharpe after momentum and reversal | 0.56 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.67 |
| rank IC x 100 | 0.30 | 0.52 |
| IC t-stat | 1.24 | 1.88 |
| P&L t-stat, gross, unsmoothed | 1.80 | 2.16 |
| Sharpe, gross, best-net half-life | 0.62 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.06 |
| best-net half-life | 60 | 10 |
| style R² | 0.25 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.63 | **0.56** | 0.12 | -0.01 | 0.08 |
| unsmoothed (h0) | 0.57 | 0.60 | -0.02 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.18 | 0.14 | -0.00 | 0.06 | 0.02 | 0.28 | -0.00 | 0.32 | -0.01 | -0.21 | -0.32 | -0.29 | -0.30 | 0.22 | 0.25 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.76 | 0.57 | -3.86% | 4.36% | 34.6% |
| 2 | -2.33 | -0.32 | -3.81% | 3.14% | 24.9% |
| 5 | -1.49 | -0.16 | -2.75% | 2.22% | 17.6% |
| 10 | -0.09 | 0.57 | -0.18% | 1.05% | 8.4% |
| 20 | 0.07 | 0.60 | 0.13% | 0.79% | 6.2% |
| 40 | 0.16 | 0.63 | 0.30% | 0.61% | 4.8% |
| 60 | 0.18 | 0.62 | 0.33% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | -0.17 | -0.22 | -0.17 | 0.05 | -0.11 | -0.16 | 0.09 | 0.25 | 0.33 | -0.02 | -0.00 | 0.44 | -0.47 | 0.32 | 0.18 | -0.16 | 0.07 | 0.06 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 0.55 | -0.45 | 0.33 | -6.82 | 0.34 | -0.56 |
| 2013 | 0.40 | 0.72 | -0.12 | 0.65 | -6.81 | 0.54 | -0.22 |
| 2014 | -0.11 | 1.41 | 0.75 | 0.13 | -8.09 | 1.40 | 0.78 |
| 2015 | 2.18 | 1.44 | 1.11 | 2.41 | -2.11 | 1.42 | 1.10 |
| 2016 | -0.03 | -1.00 | -1.25 | 0.37 | -2.72 | -1.06 | -1.29 |
| 2017 | -0.70 | 0.95 | 0.49 | -1.65 | -6.62 | 1.04 | 0.62 |
| 2018 | -0.23 | 1.14 | 0.48 | -0.44 | -7.01 | 1.39 | 0.79 |
| 2019 | 0.28 | 1.03 | 0.49 | 0.05 | -4.23 | 0.90 | 0.43 |
| 2020 | 0.84 | 1.40 | 1.04 | 1.63 | -0.84 | 1.51 | 1.17 |
| 2021 | -0.23 | 0.04 | -0.52 | 0.08 | -4.52 | -0.08 | -0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.63

- Top 1% of name-days: 44% of the gross P&L (13% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.13% against 1.16%).
- Against the market: long side 0.98% a year (Sharpe 0.84), short side 0.17% (Sharpe 0.13; positive = its names lagged the market); long share 85%. Raw: long 8.85%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.30% | 0.27 | 0.30 |
| mid | 17% | 0.20% | 0.18 | 0.33 |
| high | 56% | 0.66% | 0.62 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.053% | -4.6% | 2303 |
| PLUG@2004-01-02 | PLUG | -0.048% | -4.1% | 378 |
| LPI@2011-12-15 | LPI | 0.046% | 4.0% | 1277 |
| ZONA@2004-01-02 | RPRX | 0.042% | 3.6% | 669 |
| TROX@2012-06-18 | TROX | 0.039% | 3.4% | 1332 |
| LSCC@2004-01-02 | LSCC | 0.039% | 3.4% | 1929 |
| CDN@2004-01-02 | CDNS | 0.036% | 3.1% | 2517 |
| LC@2014-12-11 | LC | -0.035% | -3.0% | 580 |
| MWA@2006-05-26 | MWA | 0.033% | 2.8% | 2306 |
| ALGN@2004-01-02 | ALGN | 0.033% | 2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00610 | 76.3% | 0.4654% | 4.0% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00893 | 37.8% | 0.3373% | 2.9% |  |
| 2012-11-07 | JRCC@2005-01-25 | JRCC | 0.00855 | -30.0% | -0.2564% | -2.2% |  |
| 2021-03-19 | CLVS@2011-11-16 | CLVS | -0.00501 | 47.7% | -0.2393% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00114 | 171.6% | -0.1957% | -1.7% |  |
| 2021-05-10 | LC@2014-12-11 | LC | 0.01723 | -11.1% | -0.1913% | -1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00190 | 95.2% | -0.1806% | -1.6% |  |
| 2021-11-10 | CRK@2004-01-02 | CRK | -0.01866 | -9.6% | 0.1783% | 1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00116 | 145.0% | 0.1680% | 1.4% |  |
| 2012-11-09 | JRCC@2005-01-25 | JRCC | 0.00855 | -19.6% | -0.1679% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: 59% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.57% against 0.55%).
- Against the market: long side 0.21% a year (Sharpe 0.31), short side 0.34% (Sharpe 0.61; positive = its names lagged the market); long share 38%. Raw: long 1.22%, short -0.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.03% | 0.09 | 0.06 |
| mid | 30% | 0.17% | 0.40 | 0.06 |
| high | 63% | 0.35% | 0.61 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.024% | -4.5% | 436 |
| DRQ@2004-01-02 | DRQ | 0.018% | 3.3% | 479 |
| NOI@2004-01-02 | NOV | 0.017% | 3.1% | 479 |
| PENN@2004-01-02 | PENN | 0.016% | 2.9% | 479 |
| TRGP@2010-12-07 | TRGP | 0.014% | 2.6% | 425 |
| NVAX@2004-01-02 | NVAX | -0.014% | -2.6% | 190 |
| TCBI@2004-01-02 | TCBI | 0.014% | 2.5% | 479 |
| UCO@2004-01-02 | AROC | 0.013% | 2.4% | 381 |
| INSM@2004-01-02 | INSM | -0.013% | -2.3% | 330 |
| DK@2006-05-04 | DK | -0.013% | -2.3% | 479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00111 | 98.0% | -0.1087% | -2.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00120 | -84.5% | -0.1018% | -1.9% | yes |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00155 | -61.3% | -0.0951% | -1.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00092 | 99.8% | 0.0916% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00052 | 151.2% | 0.0793% | 1.5% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00124 | 50.9% | -0.0633% | -1.2% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00168 | 37.3% | 0.0626% | 1.1% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00103 | 58.7% | -0.0605% | -1.1% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00114 | -52.5% | -0.0599% | -1.1% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | 0.00096 | -62.3% | -0.0597% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.41 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **41,946**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
