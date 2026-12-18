# r2_fc8_profit_trend__t8

t statistic of the main slope (8 quarters, quarter-of-year intercepts, 3 degrees of freedom): a reliable trend rather than a large one.

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 12% / 40% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.95 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 3.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / -0.39% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.36 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.54 | 0.32 |
| residual Sharpe after momentum and reversal | 0.48 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.34 |
| rank IC x 100 | 0.38 | 0.39 |
| IC t-stat | 3.95 | 3.67 |
| P&L t-stat, gross, unsmoothed | 1.64 | 1.00 |
| Sharpe, gross, best-net half-life | 0.60 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.10 |
| best-net half-life | 60 | 20 |
| style R² | 0.17 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.48** | 0.12 | 0.01 | 0.12 |
| unsmoothed (h0) | 0.54 | 0.43 | 0.17 | -0.01 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.05 | 0.06 | 0.03 | 0.00 | 0.02 | 0.33 | -0.02 | 0.23 | 0.03 | -0.08 | -0.14 | -0.09 | -0.10 | 0.29 | 0.17 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.54 | 0.25% | 0.39% | 3.1% |
| 2 | 0.20 | 0.55 | 0.34% | 0.33% | 2.6% |
| 5 | 0.24 | 0.57 | 0.39% | 0.31% | 2.5% |
| 10 | 0.25 | 0.58 | 0.41% | 0.30% | 2.3% |
| 20 | 0.27 | 0.59 | 0.43% | 0.28% | 2.3% |
| 40 | 0.27 | 0.59 | 0.43% | 0.28% | 2.2% |
| 60 | 0.27 | 0.60 | 0.44% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.38 | 0.38 | 0.38 | 0.37 | 0.37 | 0.37 | 0.35 | 0.36 | 0.35 | 0.36 | 0.34 | 0.34 | 0.33 | 0.34 | 0.33 | 0.34 | 0.34 | 0.34 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.92 | 0.82 | 0.50 | 1.28 | 0.88 | 0.82 | 0.50 |
| 2013 | 0.26 | 0.86 | 0.47 | 1.03 | 0.57 | 0.86 | 0.47 |
| 2014 | 0.84 | 3.14 | 2.74 | 3.03 | 2.53 | 3.14 | 2.74 |
| 2015 | 0.79 | 1.46 | 1.09 | 0.89 | 0.44 | 1.46 | 1.09 |
| 2016 | 0.08 | -0.99 | -1.27 | -1.00 | -1.32 | -0.99 | -1.27 |
| 2017 | 0.69 | 0.66 | 0.37 | 0.88 | 0.54 | 0.66 | 0.37 |
| 2018 | 0.05 | 0.40 | 0.08 | 0.22 | -0.17 | 0.40 | 0.08 |
| 2019 | -0.18 | 0.15 | -0.25 | -0.65 | -1.13 | 0.15 | -0.25 |
| 2020 | -0.29 | -1.05 | -1.37 | -1.42 | -1.78 | -1.05 | -1.37 |
| 2021 | 0.67 | 1.80 | 1.50 | 2.17 | 1.81 | 1.80 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: -8% of the gross P&L (12% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.96% against 0.97%).
- Against the market: long side 1.35% a year (Sharpe 0.84), short side -0.39% (Sharpe -0.26; positive = its names lagged the market); long share 140%. Raw: long 9.22%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.07% | 0.08 | 0.30 |
| mid | 51% | 0.49% | 0.55 | 0.32 |
| high | 41% | 0.40% | 0.50 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IR@2004-01-02 | TT | 0.059% | 6.1% | 2517 |
| RUBI@2014-04-02 | MGNI | 0.057% | 5.9% | 795 |
| FLGT@2016-09-29 | FLGT | 0.050% | 5.1% | 442 |
| SPWRA@2008-09-30 | SPWR | 0.049% | 5.1% | 2205 |
| EXAS@2004-01-02 | EXAS | 0.049% | 5.1% | 1974 |
| EPAM@2012-02-08 | EPAM | -0.046% | -4.8% | 1967 |
| NVCR@2015-10-02 | NVCR | 0.043% | 4.5% | 1051 |
| SNAP@2017-03-02 | SNAP | 0.042% | 4.3% | 731 |
| VSTO@2015-02-10 | VSTO | 0.042% | 4.3% | 1231 |
| GPAC@2015-10-29 | PRPL | 0.041% | 4.2% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00641 | 51.7% | 0.3315% | 3.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00175 | 151.2% | -0.2641% | -2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00161 | 146.0% | -0.2357% | -2.4% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00687 | -32.8% | 0.2249% | 2.3% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00979 | 18.8% | -0.1839% | -1.9% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00197 | 92.5% | 0.1820% | 1.9% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00626 | -27.6% | -0.1726% | -1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00101 | 170.8% | 0.1717% | 1.8% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.00785 | -19.7% | 0.1548% | 1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00118 | 130.0% | 0.1528% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: -29% of the gross P&L (12% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.88% against 0.90%).
- Against the market: long side 1.26% a year (Sharpe 0.77), short side -0.38% (Sharpe -0.26; positive = its names lagged the market); long share 142%. Raw: long 9.14%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.02 | 0.30 |
| mid | 46% | 0.41% | 0.47 | 0.32 |
| high | 52% | 0.47% | 0.56 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HPQ@2004-01-02 | HPQ | 0.056% | 6.2% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.050% | 5.6% | 1972 |
| IR@2004-01-02 | TT | 0.048% | 5.4% | 2517 |
| LE@2014-04-07 | LE | 0.047% | 5.3% | 1653 |
| RUBI@2014-04-02 | MGNI | 0.044% | 5.0% | 795 |
| NVCR@2015-10-02 | NVCR | 0.044% | 4.9% | 1051 |
| GPAC@2015-10-29 | PRPL | 0.042% | 4.7% | 442 |
| WTW@2004-01-02 | WW | 0.041% | 4.6% | 2257 |
| HZNP@2011-07-28 | HZNP | 0.039% | 4.4% | 1993 |
| FLGT@2016-09-29 | FLGT | 0.039% | 4.4% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00670 | 51.7% | 0.3463% | 3.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00141 | 146.0% | -0.2062% | -2.3% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.01069 | 18.8% | -0.2007% | -2.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00193 | 92.5% | 0.1788% | 2.0% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00526 | -32.8% | 0.1723% | 1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00113 | 151.2% | -0.1707% | -1.9% |  |
| 2012-02-02 | OTEX@2004-01-02 | OTEX | 0.01156 | 14.7% | 0.1699% | 1.9% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00585 | -27.6% | -0.1611% | -1.8% |  |
| 2012-01-11 | URBN@2004-01-02 | URBN | -0.00827 | -18.6% | 0.1541% | 1.7% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00203 | -75.5% | -0.1532% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.54 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **49,520**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
