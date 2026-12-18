# r2_pa27_pci_pairs__dm5_1530_lag

__dm5_1530 served by the previous rebuild.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.41** |
| Sharpe, gross, unsmoothed | 1.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.21 / 1.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.49 / 1.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 3.86 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 3.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.88 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.09 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 16.3% |
| cost-model cost a year | 5.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.67% / 1.01% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.41 | 1.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.41 | 1.24 |
| residual Sharpe after momentum and reversal | 1.21 | 1.12 |
| Sharpe, gross, returns clipped at ±30% | 1.49 | 1.31 |
| rank IC x 100 | 0.40 | 0.39 |
| IC t-stat | 3.86 | 3.51 |
| P&L t-stat, gross, unsmoothed | 3.88 | 3.56 |
| Sharpe, gross, best-net half-life | 1.37 | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.23 |
| best-net half-life | 20 | 40 |
| style R² | 0.41 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.41 | **1.21** | 0.04 | 0.46 | 0.56 |
| unsmoothed (h0) | 1.41 | 1.21 | 0.04 | 0.46 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.27 | 0.03 | -0.08 | 0.06 | 0.20 | -0.18 | -0.55 | -0.01 | -0.25 | 0.14 | 0.20 | 0.13 | 0.13 | 0.00 | 0.41 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.09 | 1.41 | -4.76% | 7.74% | 61.4% |
| 2 | -0.86 | 1.33 | -1.85% | 4.49% | 35.6% |
| 5 | -0.38 | 1.41 | -0.76% | 3.36% | 26.7% |
| 10 | -0.12 | 1.38 | -0.23% | 2.67% | 21.2% |
| 20 | 0.19 | 1.37 | 0.38% | 2.06% | 16.3% |
| 40 | 0.16 | 1.07 | 0.31% | 1.57% | 12.5% |
| 60 | 0.08 | 0.88 | 0.16% | 1.35% | 10.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.07 | 0.11 | 0.09 | 0.04 | -0.04 | -0.05 | 0.01 | 0.01 | 0.04 | 0.13 | 0.12 | 0.11 | 0.05 | 0.10 | 0.14 | 0.11 | 0.03 | -0.04 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 2.97 | -3.01 | 2.97 | -3.01 | 3.00 | 1.67 |
| 2013 | 0.57 | 3.59 | -4.43 | 3.59 | -4.43 | 2.12 | -0.01 |
| 2014 | 0.32 | 0.63 | -5.61 | 0.63 | -5.61 | 0.09 | -1.51 |
| 2015 | 0.55 | 2.51 | -3.58 | 2.51 | -3.58 | 0.03 | -1.45 |
| 2016 | 0.20 | 0.92 | -4.51 | 0.92 | -4.51 | 2.67 | 1.00 |
| 2017 | 0.67 | 3.04 | -4.04 | 3.04 | -4.04 | 1.64 | -0.06 |
| 2018 | 0.13 | 1.65 | -4.61 | 1.65 | -4.61 | -0.58 | -2.05 |
| 2019 | -0.09 | -0.11 | -5.57 | -0.11 | -5.57 | 1.38 | -0.03 |
| 2020 | 0.94 | 2.30 | 0.83 | 2.30 | 0.83 | 2.28 | 1.65 |
| 2021 | 0.02 | 0.39 | -2.41 | 0.39 | -2.41 | 1.45 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.41

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.49 (return a year 3.22% against 3.22%).
- Against the market: long side 1.94% a year (Sharpe 1.13), short side 1.29% (Sharpe 0.81; positive = its names lagged the market); long share 60%. Raw: long 9.82%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.47% | 1.45 | 0.28 |
| mid | 24% | 0.78% | 0.68 | 0.33 |
| high | 30% | 0.98% | 0.97 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.075% | -2.3% | 1105 |
| GCO@2004-01-02 | GCO | 0.054% | 1.7% | 2265 |
| MTDR@2012-02-02 | MTDR | -0.040% | -1.2% | 1904 |
| MTW@2004-01-02 | MTW | 0.038% | 1.2% | 2327 |
| TTD@2016-09-21 | TTD | 0.037% | 1.2% | 921 |
| SAVE@2011-05-26 | SAVE | -0.036% | -1.1% | 1467 |
| PBCT@2007-05-14 | PBCT | 0.035% | 1.1% | 2517 |
| TSRO@2012-06-28 | TSRO | 0.035% | 1.1% | 763 |
| CIEN@2004-01-02 | CIEN | 0.035% | 1.1% | 2202 |
| PCG@2004-01-02 | PCG | -0.034% | -1.0% | 1974 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00184 | 146.0% | 0.2692% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00185 | 119.6% | 0.2207% | 0.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00238 | 91.1% | -0.2164% | -0.7% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00278 | 73.1% | 0.2035% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00108 | 171.6% | -0.1861% | -0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00217 | 74.6% | -0.1617% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00146 | 108.0% | 0.1582% | 0.5% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00213 | 70.0% | -0.1489% | -0.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00188 | 74.1% | 0.1395% | 0.4% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00162 | 85.2% | 0.1382% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.31 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **69,316**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
