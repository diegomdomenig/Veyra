# r2_fq90_profit_threshold_cross__fcf_n4_dn

Free-cash-flow crossing, streak 4, down-events only.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -187% / 34% / 9% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.58 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0044 / 1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.69 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 1.27% |
| daily turnover | 4.5% |
| cost-model cost a year | 2.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 1.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.51 |
| residual Sharpe after momentum and reversal | 0.75 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.46 |
| rank IC x 100 | -0.09 | 0.19 |
| IC t-stat | -0.58 | 1.75 |
| P&L t-stat, gross, unsmoothed | 2.69 | 1.59 |
| Sharpe, gross, best-net half-life | 0.84 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.26 |
| best-net half-life | 0 | 0 |
| style R² | 0.14 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.75** | 0.17 | 0.01 | 0.10 |
| unsmoothed (h0) | 0.84 | 0.75 | 0.17 | 0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | 0.02 | -0.02 | -0.03 | -0.00 | 0.27 | -0.01 | -0.02 | 0.12 | -0.09 | -0.13 | 0.00 | -0.10 | 0.16 | 0.14 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.51 | 0.84 | 1.27% | 0.57% | 4.5% |
| 2 | 0.34 | 0.63 | 0.82% | 0.45% | 3.6% |
| 5 | 0.22 | 0.50 | 0.52% | 0.41% | 3.3% |
| 10 | 0.10 | 0.37 | 0.24% | 0.38% | 3.0% |
| 20 | -0.01 | 0.26 | -0.02% | 0.35% | 2.8% |
| 40 | -0.10 | 0.18 | -0.22% | 0.33% | 2.6% |
| 60 | -0.16 | 0.14 | -0.30% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.10 | -0.13 | -0.15 | -0.17 | -0.16 | -0.16 | -0.17 | -0.20 | -0.21 | -0.23 | -0.23 | -0.24 | -0.24 | -0.25 | -0.27 | -0.28 | -0.27 | -0.27 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | 1.15 | 0.78 | 1.15 | 0.78 | 1.15 | 0.78 |
| 2013 | -0.16 | 3.07 | 2.69 | 3.07 | 2.69 | 3.07 | 2.69 |
| 2014 | -0.31 | 1.56 | 1.15 | 1.56 | 1.15 | 1.56 | 1.15 |
| 2015 | -0.34 | 0.38 | 0.04 | 0.38 | 0.04 | 0.38 | 0.04 |
| 2016 | 0.60 | 1.38 | 1.04 | 1.38 | 1.04 | 1.38 | 1.04 |
| 2017 | -0.24 | 0.66 | 0.30 | 0.66 | 0.30 | 0.66 | 0.30 |
| 2018 | -0.31 | 0.97 | 0.58 | 0.97 | 0.58 | 0.97 | 0.58 |
| 2019 | -0.15 | 0.79 | 0.47 | 0.79 | 0.47 | 0.79 | 0.47 |
| 2020 | -0.16 | -0.79 | -1.04 | -0.79 | -1.04 | -0.79 | -1.04 |
| 2021 | 0.44 | 1.12 | 0.78 | 1.12 | 0.78 | 1.12 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: -187% of the gross P&L (34% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.82% against 2.09%).
- Against the market: long side 1.03% a year (Sharpe 0.74), short side 1.05% (Sharpe 0.36; positive = its names lagged the market); long share 50%. Raw: long 8.91%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.16% | 0.68 | 0.39 |
| mid | 16% | 0.34% | 0.22 | 0.33 |
| high | 28% | 0.59% | 0.43 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.104% | -5.0% | 565 |
| FLGT@2016-09-29 | FLGT | -0.102% | -4.9% | 442 |
| X@2004-01-02 | X | 0.100% | 4.8% | 2517 |
| ENDP@2004-01-02 | ENDP | 0.100% | 4.8% | 1948 |
| EDMC@2009-10-02 | EDMC | 0.099% | 4.8% | 147 |
| TROX@2012-06-18 | TROX | 0.098% | 4.7% | 1658 |
| PBF@2012-12-13 | PBF | -0.097% | -4.6% | 1974 |
| HSC@2004-01-02 | HSC | 0.095% | 4.6% | 1863 |
| HUN@2005-02-11 | HUN | -0.095% | -4.6% | 2517 |
| TWGP@2004-10-21 | TWGP | 0.093% | 4.5% | 462 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00778 | 81.1% | -0.6306% | -3.0% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.01010 | -59.5% | 0.6010% | 2.9% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00891 | -60.5% | 0.5395% | 2.6% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00771 | -67.2% | 0.5179% | 2.5% |  |
| 2016-02-26 | HSC@2004-01-02 | HSC | -0.01330 | -37.3% | 0.4960% | 2.4% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00894 | 55.5% | -0.4959% | -2.4% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.00816 | 59.8% | -0.4877% | -2.3% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00846 | 55.9% | -0.4730% | -2.3% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00764 | 61.5% | -0.4694% | -2.3% |  |
| 2014-02-14 | CRAY@2004-01-02 | CRAY | -0.01199 | 39.0% | -0.4675% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.01 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **91,555**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
