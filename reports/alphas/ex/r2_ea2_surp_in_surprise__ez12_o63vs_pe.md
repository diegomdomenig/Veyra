# r2_ea2_surp_in_surprise__ez12_o63vs_pe

EA2 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): __ez12_own63_vs rebuilt from records last edited within 30 days of their release only, the current one and its whole history.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.92 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.02 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 13% / -15% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.88 |
| IC t-stat (Newey-West, 10 lags) | 5.42 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 6% |
| event IC (scored names only), mean / t-stat | 0.0050 / 4.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.48 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.73 | 0.17 |
| residual Sharpe after momentum and reversal | 0.92 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.56 |
| rank IC x 100 | 0.37 | 0.46 |
| IC t-stat | 5.42 | 4.99 |
| P&L t-stat, gross, unsmoothed | 2.22 | 0.54 |
| Sharpe, gross, best-net half-life | 0.94 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.94 | **0.92** | 0.08 | -0.02 | 0.08 |
| unsmoothed (h0) | 0.73 | 0.65 | 0.09 | -0.00 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | -0.02 | 0.04 | -0.02 | 0.02 | 0.26 | 0.05 | 0.29 | 0.04 | -0.22 | -0.21 | -0.04 | -0.18 | 0.13 | 0.16 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.73 | 0.10% | 0.65% | 5.2% |
| 2 | 0.32 | 0.82 | 0.42% | 0.44% | 3.5% |
| 5 | 0.40 | 0.85 | 0.52% | 0.37% | 2.9% |
| 10 | 0.44 | 0.85 | 0.57% | 0.33% | 2.6% |
| 20 | 0.48 | 0.87 | 0.63% | 0.31% | 2.4% |
| 40 | 0.54 | 0.92 | 0.71% | 0.29% | 2.3% |
| 60 | 0.57 | 0.94 | 0.75% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.38 | 0.38 | 0.38 | 0.39 | 0.38 | 0.38 | 0.38 | 0.38 | 0.37 | 0.37 | 0.37 | 0.35 | 0.34 | 0.35 | 0.35 | 0.36 | 0.35 | 0.36 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.05 | 0.60 | 0.28 | 0.61 | -0.01 | 0.60 | 0.28 |
| 2014 | 0.15 | 0.54 | 0.19 | -0.60 | -1.24 | 0.54 | 0.19 |
| 2015 | 0.42 | 2.61 | 2.26 | 2.25 | 1.58 | 2.61 | 2.26 |
| 2016 | -0.10 | -1.14 | -1.52 | -1.11 | -1.76 | -1.14 | -1.52 |
| 2017 | 0.74 | 2.20 | 1.72 | 2.10 | 1.24 | 2.20 | 1.72 |
| 2018 | 0.49 | 1.70 | 1.25 | 1.83 | 1.05 | 1.70 | 1.25 |
| 2019 | 0.48 | 0.29 | -0.19 | 0.11 | -0.77 | 0.29 | -0.19 |
| 2020 | 0.35 | 0.58 | 0.15 | 1.01 | 0.38 | 0.58 | 0.15 |
| 2021 | 0.59 | 2.01 | 1.58 | 1.41 | 0.73 | 2.01 | 1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.94

- Top 1% of name-days: 24% of the gross P&L (13% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.32% against 1.25%).
- Against the market: long side 0.53% a year (Sharpe 0.39), short side 0.73% (Sharpe 0.57; positive = its names lagged the market); long share 42%. Raw: long 6.44%, short -5.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.60% | 0.67 | 0.31 |
| mid | 32% | 0.40% | 0.45 | 0.29 |
| high | 20% | 0.25% | 0.39 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.059% | 4.7% | 2018 |
| CORE@2005-12-02 |  | -0.057% | -4.6% | 2053 |
| POT@2004-01-02 |  | 0.056% | 4.5% | 1139 |
| DST@2004-01-02 |  | -0.055% | -4.4% | 1199 |
| FARO@2004-01-02 | FARO | -0.050% | -4.0% | 2121 |
| TQNT@2004-01-02 |  | -0.049% | -3.9% | 383 |
| FOSL@2004-01-02 | FOSL | -0.043% | -3.5% | 1653 |
| COI@2004-01-02 | CCOI | -0.042% | -3.4% | 2115 |
| COKE@2004-01-02 | COKE | -0.042% | -3.3% | 2115 |
| JAH@2004-01-02 |  | 0.041% | 3.3% | 697 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-30 | POT@2004-01-02 | POT | -0.02581 | -16.5% | 0.4270% | 3.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00299 | 82.2% | -0.2456% | -2.0% |  |
| 2013-07-31 | POT@2004-01-02 | POT | -0.02690 | -8.3% | 0.2237% | 1.8% |  |
| 2013-10-30 | BLKB@2004-07-22 | BLKB | 0.01195 | -16.0% | -0.1907% | -1.5% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00323 | -54.7% | -0.1770% | -1.4% |  |
| 2013-10-31 | FARO@2004-01-02 | FARO | -0.01125 | 13.6% | -0.1534% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00089 | 171.6% | -0.1529% | -1.2% |  |
| 2013-08-01 | DST@2004-01-02 | DST | -0.04671 | 3.2% | -0.1514% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1495% | -1.2% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00186 | -78.8% | 0.1469% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: -8% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.06% against 0.96%).
- Against the market: long side 0.49% a year (Sharpe 0.36), short side 0.47% (Sharpe 0.36; positive = its names lagged the market); long share 52%. Raw: long 6.42%, short -5.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.35% | 0.41 | 0.31 |
| mid | 26% | 0.25% | 0.28 | 0.29 |
| high | 37% | 0.36% | 0.55 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TQNT@2004-01-02 |  | -0.054% | -5.6% | 368 |
| CORE@2005-12-02 |  | -0.050% | -5.2% | 1926 |
| SXT@2004-01-02 | SXT | -0.045% | -4.7% | 1820 |
| DST@2004-01-02 |  | -0.044% | -4.6% | 988 |
| AMBA@2012-10-10 | AMBA | 0.043% | 4.4% | 1885 |
| POT@2004-01-02 |  | 0.043% | 4.4% | 1064 |
| MED@2004-01-02 | MED | 0.040% | 4.1% | 1696 |
| LPSN@2004-01-02 | LPSN | -0.039% | -4.1% | 1790 |
| LLTC@2004-01-02 |  | -0.039% | -4.0% | 791 |
| STMP@2004-01-02 |  | 0.038% | 4.0% | 1734 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-30 | POT@2004-01-02 | POT | -0.02386 | -16.5% | 0.3947% | 4.1% |  |
| 2013-07-31 | POT@2004-01-02 | POT | -0.02668 | -8.3% | 0.2218% | 2.3% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00266 | 82.2% | -0.2188% | -2.3% |  |
| 2015-02-05 | HSP@2004-05-03 | HSP | 0.00538 | 35.2% | 0.1895% | 2.0% |  |
| 2014-02-04 | HDWR@2004-01-02 | HW | -0.00854 | 20.2% | -0.1729% | -1.8% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00307 | -54.7% | -0.1681% | -1.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00133 | 120.1% | -0.1599% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00090 | 171.6% | -0.1547% | -1.6% |  |
| 2013-07-26 | MDCO@2004-01-02 | MDCO | 0.04347 | 3.4% | 0.1465% | 1.5% |  |
| 2014-11-03 | SAPE@2004-01-02 | SAPE | 0.00346 | 42.0% | 0.1454% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.33 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **23,186**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
