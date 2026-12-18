# r2_ea19_streak_break__fade21_k6

EA19 reversed (overreaction to the break): the first miss after K >= 4 beats scores +min(K, 8)/8, the first beat after K >= 3 misses -min(K, 8)/8, from the release's known session, against 0 for the rest of the universe; beat runs of K >= 6 only; held 21 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.64 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.55 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 44% / 6% |
| rank IC (1 session ahead), mean | -0.0049 |
| IC information ratio, annualised | -0.83 |
| IC t-stat (Newey-West, 10 lags) | -1.74 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0067 / 1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.40 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.48 | 0.32 |
| residual Sharpe after momentum and reversal | 0.64 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.37 |
| rank IC x 100 | -0.49 | -0.55 |
| IC t-stat | -1.74 | -2.18 |
| P&L t-stat, gross, unsmoothed | 1.62 | 1.13 |
| Sharpe, gross, best-net half-life | 0.59 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.11 |
| best-net half-life | 10 | 10 |
| style R² | 0.04 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.59 | **0.64** | -0.02 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.48 | 0.53 | -0.03 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.12 | 0.02 | 0.03 | -0.03 | -0.02 | 0.06 | 0.04 | -0.06 | 0.02 | -0.03 | 0.03 | -0.04 | -0.03 | 0.04 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.48 | 0.03% | 0.93% | 7.4% |
| 2 | -0.04 | 0.33 | -0.10% | 0.73% | 5.8% |
| 5 | 0.07 | 0.43 | 0.16% | 0.66% | 5.3% |
| 10 | 0.24 | 0.59 | 0.54% | 0.64% | 5.1% |
| 20 | 0.09 | 0.38 | 0.22% | 0.48% | 3.8% |
| 40 | -0.04 | 0.23 | -0.08% | 0.32% | 2.5% |
| 60 | 0.10 | 0.38 | 0.18% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.49 | -0.38 | -0.45 | -0.48 | -0.57 | -0.66 | -0.68 | -0.72 | -0.74 | -0.75 | -0.45 | -0.65 | -0.47 | -0.40 | -0.33 | -0.65 | -0.74 | -0.59 | -0.66 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -2.10 | -0.69 | -0.88 | -1.64 | -1.92 | -0.69 | -0.88 |
| 2014 | -0.81 | 0.06 | -0.37 | -0.60 | -1.31 | 0.06 | -0.37 |
| 2015 | -0.45 | 0.58 | 0.17 | 1.20 | 0.60 | 0.58 | 0.17 |
| 2016 | 0.14 | -0.06 | -0.44 | -1.01 | -1.63 | -0.06 | -0.44 |
| 2017 | -1.41 | 0.99 | 0.58 | 0.80 | 0.31 | 0.99 | 0.58 |
| 2018 | -1.04 | 1.16 | 0.76 | -0.04 | -0.70 | 1.16 | 0.76 |
| 2019 | -1.00 | -0.28 | -0.75 | 0.40 | -0.26 | -0.28 | -0.75 |
| 2020 | 0.80 | 1.49 | 1.17 | 1.77 | 1.45 | 1.49 | 1.17 |
| 2021 | 0.03 | 1.11 | 0.74 | 0.87 | 0.37 | 1.11 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.59

- Top 1% of name-days: -8% of the gross P&L (44% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.21% against 1.34%).
- Against the market: long side 1.23% a year (Sharpe 0.66), short side 0.11% (Sharpe 0.05; positive = its names lagged the market); long share 92%. Raw: long 5.35%, short -4.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.69% | 0.45 | 0.20 |
| mid | 76% | 1.02% | 0.59 | 0.20 |
| high | -28% | -0.37% | -0.32 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSUR@2004-01-02 | OSUR | 0.150% | 11.2% | 888 |
| X@2004-01-02 | X | -0.135% | -10.1% | 1503 |
| ESPR@2013-06-26 | ESPR | 0.127% | 9.5% | 1295 |
| CVT@2013-08-09 |  | 0.107% | 8.0% | 207 |
| TTPH@2013-03-20 | TTPH | -0.097% | -7.2% | 224 |
| LXU@2004-01-02 | LXU | -0.090% | -6.7% | 805 |
| ASPS@2009-08-10 | ASPS | 0.089% | 6.7% | 1281 |
| SN@2011-12-14 | SN | 0.082% | 6.1% | 653 |
| ALDR@2014-05-08 |  | -0.077% | -5.8% | 790 |
| PEGA@2004-01-02 | PEGA | -0.072% | -5.4% | 1503 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.01520 | 65.4% | 0.9944% | 7.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01316 | 74.1% | 0.9759% | 7.3% |  |
| 2016-03-28 | ALDR@2014-05-08 | ALDR | -0.01516 | 49.6% | -0.7520% | -5.6% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.01138 | 65.2% | -0.7416% | -5.5% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.01079 | 60.8% | -0.6561% | -4.9% |  |
| 2015-12-08 | TXMD@2013-04-23 | TXMD | -0.01650 | 38.7% | -0.6392% | -4.8% |  |
| 2014-12-17 | SN@2011-12-14 | SN | -0.02041 | 28.0% | -0.5708% | -4.3% |  |
| 2014-11-28 | SN@2011-12-14 | SN | -0.01837 | -29.5% | 0.5417% | 4.1% |  |
| 2020-03-24 | TOL@2004-01-02 | TOL | 0.01387 | 39.1% | 0.5416% | 4.1% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | -0.01087 | -46.8% | 0.5092% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -1% of the gross P&L (49% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.98% against 1.04%).
- Against the market: long side 0.96% a year (Sharpe 0.52), short side 0.09% (Sharpe 0.04; positive = its names lagged the market); long share 92%. Raw: long 3.72%, short -2.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.18% | 0.11 | 0.11 |
| mid | 114% | 1.19% | 0.70 | 0.11 |
| high | -31% | -0.33% | -0.35 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.144% | 13.8% | 737 |
| LXU@2004-01-02 | LXU | -0.133% | -12.8% | 445 |
| AGIO@2013-07-24 | AGIO | -0.128% | -12.3% | 778 |
| ASPS@2009-08-10 | ASPS | 0.118% | 11.4% | 721 |
| GPRE@2006-03-15 | GPRE | 0.110% | 10.5% | 738 |
| SN@2011-12-14 | SN | 0.109% | 10.5% | 354 |
| KNL@2004-12-14 |  | -0.101% | -9.7% | 795 |
| REVG@2017-01-27 | REVG | 0.098% | 9.4% | 258 |
| DYN@2012-10-03 |  | 0.097% | 9.3% | 403 |
| CXO@2007-08-03 | CXO | 0.093% | 8.9% | 742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02054 | 74.1% | 1.5231% | 14.6% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.02138 | 65.2% | -1.3935% | -13.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.02151 | 60.8% | -1.3083% | -12.6% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | 0.01720 | -60.5% | -1.0412% | -10.0% |  |
| 2020-03-24 | TOL@2004-01-02 | TOL | 0.02574 | 39.1% | 1.0052% | 9.7% |  |
| 2020-03-20 | GCA@2005-09-23 | EVRI | 0.02181 | 45.3% | 0.9872% | 9.5% |  |
| 2020-03-17 | PCR@2004-01-02 | TPC | -0.02048 | -45.4% | 0.9298% | 8.9% |  |
| 2020-03-24 | AGS@2018-01-26 | AGS | -0.02282 | 39.1% | -0.8931% | -8.6% |  |
| 2020-03-18 | AGS@2018-01-26 | AGS | -0.01941 | -41.3% | 0.8025% | 7.7% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01706 | 46.8% | -0.7988% | -7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.26 | -0.86 |

## Trials

Trials in this window, every evaluation counted: **50,752**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
