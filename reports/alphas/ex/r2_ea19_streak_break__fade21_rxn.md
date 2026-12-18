# r2_ea19_streak_break__fade21_rxn

EA19 reversal of the reaction: on a broken streak (as the catalogue form) the score is minus EA1's 15:30 announcement reaction (close of a-1 to 15:30 of a less the industry, over the 63-session volatility); held 21 sessions, against 0 for the rest of the universe.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.64 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.61 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 167% / 42% / 15% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.05 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.54 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.34 | 0.33 |
| residual Sharpe after momentum and reversal | 0.64 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.58 |
| rank IC x 100 | -0.25 | -0.18 |
| IC t-stat | -1.05 | -0.84 |
| P&L t-stat, gross, unsmoothed | 1.08 | 1.03 |
| Sharpe, gross, best-net half-life | 0.54 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.18 |
| best-net half-life | 40 | 40 |
| style R² | 0.09 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.57 | **0.64** | -0.06 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.34 | 0.34 | -0.04 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.00 | -0.15 | 0.01 | 0.04 | -0.02 | -0.25 | 0.08 | -0.07 | -0.03 | 0.07 | 0.08 | 0.09 | 0.06 | -0.12 | 0.09 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.34 | -0.50% | 1.05% | 8.3% |
| 2 | -0.17 | 0.28 | -0.35% | 0.80% | 6.4% |
| 5 | 0.14 | 0.57 | 0.28% | 0.73% | 5.8% |
| 10 | 0.04 | 0.46 | 0.07% | 0.70% | 5.6% |
| 20 | -0.11 | 0.23 | -0.22% | 0.50% | 4.0% |
| 40 | 0.22 | 0.54 | 0.39% | 0.33% | 2.6% |
| 60 | 0.16 | 0.48 | 0.26% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.10 | -0.27 | -0.23 | -0.22 | -0.11 | -0.22 | -0.32 | -0.36 | -0.14 | -0.12 | -0.12 | -0.14 | -0.22 | -0.11 | -0.19 | -0.26 | -0.37 | -0.40 | -0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.74 | -0.29 | -0.68 | -1.11 | -1.62 | -0.58 | -0.82 |
| 2014 | -0.52 | 1.58 | 0.97 | 0.44 | -0.49 | 1.02 | 0.64 |
| 2015 | 0.12 | -0.50 | -1.02 | 0.05 | -0.83 | 1.30 | 0.96 |
| 2016 | -0.26 | 0.44 | -0.08 | -1.39 | -2.10 | 1.55 | 1.17 |
| 2017 | 0.32 | 0.08 | -0.45 | -0.17 | -0.95 | -0.29 | -0.68 |
| 2018 | -0.28 | -0.03 | -0.61 | 1.18 | 0.37 | 0.40 | 0.06 |
| 2019 | -1.47 | 2.01 | 1.41 | 0.51 | -0.27 | 2.26 | 1.85 |
| 2020 | 0.31 | 0.48 | 0.16 | 1.13 | 0.74 | 0.55 | 0.25 |
| 2021 | 0.12 | 1.52 | 1.10 | 1.15 | 0.52 | -0.69 | -0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.57

- Top 1% of name-days: 167% of the gross P&L (42% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.17% against 1.13%).
- Against the market: long side 1.10% a year (Sharpe 0.60), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 4.43%, short -3.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.24% | 0.16 | 0.16 |
| mid | 46% | 0.52% | 0.35 | 0.17 |
| high | 33% | 0.37% | 0.36 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPRE@2006-03-15 | GPRE | 0.093% | 8.2% | 1112 |
| ASPS@2009-08-10 | ASPS | 0.092% | 8.1% | 1093 |
| INCY@2004-01-02 | INCY | -0.080% | -7.0% | 1269 |
| CRC@2014-12-01 | CRC | 0.076% | 6.7% | 573 |
| LPI@2011-12-15 | LPI | -0.071% | -6.3% | 868 |
| PTEN@2004-01-02 | PTEN | -0.070% | -6.2% | 1020 |
| ESPR@2013-06-26 | ESPR | 0.067% | 5.9% | 1055 |
| RRC@2004-01-02 | RRC | 0.066% | 5.8% | 1153 |
| EGN@2004-01-02 |  | -0.065% | -5.7% | 797 |
| BLI@2004-01-02 | BIG | 0.064% | 5.6% | 1269 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01054 | 74.1% | 0.7816% | 6.9% |  |
| 2016-03-28 | ALDR@2014-05-08 | ALDR | 0.01436 | 49.6% | 0.7121% | 6.3% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00980 | 65.2% | -0.6385% | -5.6% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00948 | 60.8% | -0.5763% | -5.1% |  |
| 2015-12-08 | TXMD@2013-04-23 | TXMD | -0.01299 | 38.7% | -0.5031% | -4.4% |  |
| 2019-09-16 | CRC@2014-12-01 | CRC | 0.01241 | 38.0% | 0.4714% | 4.2% |  |
| 2018-08-29 | GKOS@2015-06-25 | GKOS | 0.01141 | 40.3% | 0.4598% | 4.1% |  |
| 2020-03-24 | TOL@2004-01-02 | TOL | 0.01175 | 39.1% | 0.4589% | 4.1% |  |
| 2020-11-09 | DK@2006-05-04 | DK | -0.01411 | 31.5% | -0.4450% | -3.9% |  |
| 2020-03-09 | PTEN@2004-01-02 | PTEN | 0.00970 | -44.7% | -0.4332% | -3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 174% of the gross P&L (45% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.69% against 0.64%).
- Against the market: long side 1.03% a year (Sharpe 0.57), short side -0.38% (Sharpe -0.25; positive = its names lagged the market); long share 160%. Raw: long 3.21%, short -2.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.38% | 0.26 | 0.12 |
| mid | 16% | 0.10% | 0.07 | 0.13 |
| high | 25% | 0.16% | 0.16 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.100% | 15.6% | 801 |
| GPRE@2006-03-15 | GPRE | 0.099% | 15.6% | 816 |
| ESPR@2013-06-26 | ESPR | 0.098% | 15.3% | 773 |
| AGIO@2013-07-24 | AGIO | 0.083% | 12.9% | 819 |
| LXU@2004-01-02 | LXU | -0.082% | -12.8% | 511 |
| GKOS@2015-06-25 | GKOS | 0.081% | 12.6% | 591 |
| CXO@2007-08-03 | CXO | 0.077% | 12.1% | 820 |
| KNL@2004-12-14 |  | -0.076% | -11.9% | 876 |
| RRGB@2004-01-02 | RRGB | -0.075% | -11.7% | 927 |
| DYN@2012-10-03 |  | -0.074% | -11.6% | 435 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01281 | 74.1% | 0.9497% | 14.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.01273 | 65.2% | -0.8297% | -13.0% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.01274 | 60.8% | -0.7746% | -12.2% |  |
| 2020-03-24 | TOL@2004-01-02 | TOL | 0.01688 | 39.1% | 0.6591% | 10.3% |  |
| 2020-03-24 | AGS@2018-01-26 | AGS | 0.01515 | 39.1% | 0.5929% | 9.3% |  |
| 2020-03-24 | PBA@2012-04-02 | PBA | 0.01664 | 35.4% | 0.5892% | 9.2% |  |
| 2021-06-07 | USCR@2011-02-01 | USCR | 0.01916 | 29.3% | 0.5609% | 8.8% |  |
| 2020-03-17 | PCR@2004-01-02 | TPC | -0.01204 | -45.4% | 0.5466% | 8.6% |  |
| 2018-08-29 | GKOS@2015-06-25 | GKOS | 0.01352 | 40.3% | 0.5452% | 8.6% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | 0.00870 | -60.5% | -0.5267% | -8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.16 | -0.44 |

## Trials

Trials in this window, every evaluation counted: **50,192**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
