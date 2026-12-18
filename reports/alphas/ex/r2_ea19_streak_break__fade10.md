# r2_ea19_streak_break__fade10

EA19 reversed (overreaction to the break): the first miss after K >= 4 beats scores +min(K, 8)/8, the first beat after K >= 3 misses -min(K, 8)/8, from the release's known session, against 0 for the rest of the universe; held 10 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.53 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.44 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 136% / 42% / 37% |
| rank IC (1 session ahead), mean | -0.0079 |
| IC information ratio, annualised | -1.49 |
| IC t-stat (Newey-West, 10 lags) | -2.50 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0052 / 0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.53% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 22% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.32 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | 0.03 | 0.06 |
| residual Sharpe after momentum and reversal | 0.53 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.40 |
| rank IC x 100 | -0.79 | -0.54 |
| IC t-stat | -2.50 | -2.00 |
| P&L t-stat, gross, unsmoothed | 0.11 | 0.20 |
| Sharpe, gross, best-net half-life | 0.40 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.42 | **0.53** | -0.01 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.03 | 0.04 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | -0.14 | 0.02 | 0.00 | -0.03 | -0.11 | 0.01 | 0.04 | -0.04 | 0.02 | -0.02 | 0.12 | -0.03 | -0.03 | 0.06 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.03 | -1.12% | 1.11% | 8.8% |
| 2 | -0.32 | 0.22 | -0.52% | 0.81% | 6.5% |
| 5 | -0.07 | 0.40 | -0.12% | 0.74% | 5.8% |
| 10 | -0.02 | 0.42 | -0.05% | 0.73% | 5.8% |
| 20 | -0.14 | 0.26 | -0.30% | 0.68% | 5.4% |
| 40 | 0.03 | 0.34 | 0.04% | 0.32% | 2.5% |
| 60 | 0.09 | 0.40 | 0.15% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.79 | -0.75 | -0.79 | -0.44 | -0.65 | -0.66 | -0.55 | -0.69 | -0.90 | -0.88 | -0.74 | -0.69 | -0.32 | -0.46 | -0.19 | -0.44 | -0.23 | -0.22 | -0.44 | -0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.04 | 0.29 | -0.09 | 0.23 | -0.39 | 1.19 | 0.95 |
| 2014 | -0.75 | -0.14 | -0.70 | -0.15 | -1.02 | 0.49 | 0.09 |
| 2015 | -0.76 | 0.55 | 0.01 | 0.23 | -0.61 | 1.79 | 1.49 |
| 2016 | -1.02 | -0.04 | -0.56 | -0.70 | -1.46 | -0.45 | -0.78 |
| 2017 | -1.64 | 0.81 | 0.28 | 0.59 | -0.34 | 0.16 | -0.21 |
| 2018 | 0.67 | -0.46 | -1.00 | -0.49 | -1.33 | 0.66 | 0.33 |
| 2019 | -1.16 | 0.36 | -0.25 | -1.26 | -2.17 | 0.60 | 0.20 |
| 2020 | -0.13 | 1.28 | 0.93 | 0.91 | 0.31 | 0.21 | -0.10 |
| 2021 | -1.86 | 0.76 | 0.30 | 0.67 | -0.08 | -0.71 | -1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.42

- Top 1% of name-days: 136% of the gross P&L (42% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.81% against 0.81%).
- Against the market: long side 0.97% a year (Sharpe 0.58), short side -0.17% (Sharpe -0.10; positive = its names lagged the market); long share 121%. Raw: long 4.70%, short -3.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 0.56% | 0.40 | 0.16 |
| mid | 80% | 0.64% | 0.47 | 0.17 |
| high | -50% | -0.40% | -0.42 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.096% | 11.9% | 1080 |
| LPI@2011-12-15 | LPI | 0.079% | 9.8% | 862 |
| TTPH@2013-03-20 | TTPH | -0.076% | -9.4% | 186 |
| OSUR@2004-01-02 | OSUR | 0.076% | 9.4% | 716 |
| AGIO@2013-07-24 | AGIO | -0.073% | -9.0% | 1113 |
| SM@2004-01-02 | SM | -0.069% | -8.5% | 1143 |
| IMGN@2004-01-02 | IMGN | 0.069% | 8.5% | 665 |
| CRC@2014-12-01 | CRC | 0.068% | 8.5% | 574 |
| GPRE@2006-03-15 | GPRE | 0.067% | 8.3% | 1104 |
| FOLD@2007-05-31 | FOLD | 0.063% | 7.8% | 1081 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01044 | 74.1% | 0.7743% | 9.6% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.01188 | 65.2% | -0.7741% | -9.6% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.01198 | 60.8% | -0.7287% | -9.1% |  |
| 2016-03-28 | ALDR@2014-05-08 | ALDR | -0.01230 | 49.6% | -0.6101% | -7.6% |  |
| 2013-08-21 | INCY@2004-01-02 | INCY | 0.01690 | 33.5% | 0.5657% | 7.0% |  |
| 2020-03-17 | PCR@2004-01-02 | TPC | -0.01211 | -45.4% | 0.5499% | 6.8% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | 0.00852 | -60.5% | -0.5159% | -6.4% |  |
| 2015-12-08 | TXMD@2013-04-23 | TXMD | -0.01257 | 38.7% | -0.4869% | -6.1% |  |
| 2018-08-29 | GKOS@2015-06-25 | GKOS | 0.01197 | 40.3% | 0.4825% | 6.0% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | -0.00978 | -46.8% | 0.4581% | 5.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: -156% of the gross P&L (49% of the absolute contributions); top 10 names: -428%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.05% against 0.05%).
- Against the market: long side 0.24% a year (Sharpe 0.18), short side -0.17% (Sharpe -0.12; positive = its names lagged the market); long share 353%. Raw: long 0.65%, short -0.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 197% | 0.10% | 0.09 | 0.07 |
| mid | 133% | 0.07% | 0.07 | 0.08 |
| high | -230% | -0.12% | -0.15 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBA@2012-04-02 | PBA | -0.155% | -295.7% | 490 |
| PETD@2004-01-02 | PDCE | 0.144% | 274.3% | 566 |
| DK@2006-05-04 | DK | -0.130% | -246.6% | 566 |
| WIFI@2011-05-04 | WIFI | -0.118% | -223.9% | 260 |
| CLW@2008-12-17 | CLW | 0.103% | 195.8% | 566 |
| AGS@2018-01-26 | AGS | 0.098% | 186.7% | 75 |
| REVG@2017-01-27 | REVG | 0.092% | 175.8% | 168 |
| LXU@2004-01-02 | LXU | -0.090% | -171.6% | 310 |
| NKTR@2004-01-02 | NKTR | -0.085% | -162.4% | 566 |
| DRNA@2014-01-30 | DRNA | -0.084% | -160.1% | 208 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | PETD@2004-01-02 | PDCE | -0.01995 | -48.2% | 0.9619% | 183.3% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.01113 | 78.7% | -0.8761% | -166.9% |  |
| 2020-03-09 | BCEI@2011-12-15 | BCEI | 0.02008 | -33.0% | -0.6624% | -126.2% |  |
| 2020-03-10 | GLNG@2004-01-02 | GLNG | -0.02065 | 27.3% | -0.5630% | -107.3% |  |
| 2020-03-12 | AGS@2018-01-26 | AGS | -0.02103 | -24.9% | 0.5238% | 99.8% |  |
| 2016-03-02 | LXU@2004-01-02 | LXU | -0.01684 | 29.9% | -0.5042% | -96.1% |  |
| 2020-03-09 | PBA@2012-04-02 | PBA | 0.02003 | -25.1% | -0.5025% | -95.7% |  |
| 2020-03-09 | DK@2006-05-04 | DK | 0.01852 | -26.5% | -0.4905% | -93.5% |  |
| 2020-03-12 | PBA@2012-04-02 | PBA | 0.02339 | -20.5% | -0.4801% | -91.5% |  |
| 2020-03-12 | WIFI@2011-05-04 | WIFI | 0.02371 | -20.2% | -0.4782% | -91.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.82 | -0.97 |

## Trials

Trials in this window, every evaluation counted: **50,612**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
