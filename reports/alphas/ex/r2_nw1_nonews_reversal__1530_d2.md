# r2_nw1_nonews_reversal__1530_d2

[1530] minus (z1530[t] + z[t-1]) where t-1 was NONEWS and no article is known by 15:30 of t.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.08** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.74 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.10 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 14% / 1% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 2.71 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 2.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.05 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 19.1% |
| cost-model cost a year | 6.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.65% / 1.24% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.73 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.76 | 0.31 |
| residual Sharpe after momentum and reversal | 0.74 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.76 |
| rank IC x 100 | 0.37 | 0.44 |
| IC t-stat | 2.71 | 2.62 |
| P&L t-stat, gross, unsmoothed | 2.18 | 1.01 |
| Sharpe, gross, best-net half-life | 0.84 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.61 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.08 | **0.74** | 0.02 | 0.77 | 0.67 |
| unsmoothed (h0) | 0.76 | 0.39 | 0.07 | 0.46 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.35 | 0.08 | -0.09 | 0.06 | 0.23 | -0.30 | -0.65 | -0.08 | -0.29 | 0.17 | 0.27 | 0.17 | 0.18 | -0.03 | 0.61 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.40 | 0.76 | -11.74% | 14.11% | 112.0% |
| 2 | -1.05 | 1.08 | -3.65% | 7.16% | 56.8% |
| 5 | -0.34 | 1.07 | -1.19% | 4.64% | 36.8% |
| 10 | -0.02 | 1.03 | -0.07% | 3.32% | 26.4% |
| 20 | 0.07 | 0.84 | 0.23% | 2.40% | 19.1% |
| 40 | -0.01 | 0.57 | -0.02% | 1.78% | 14.1% |
| 60 | -0.09 | 0.40 | -0.33% | 1.53% | 12.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.00 | 0.13 | 0.01 | -0.22 | -0.03 | -0.01 | 0.04 | -0.15 | -0.19 | -0.00 | 0.13 | 0.19 | 0.03 | -0.16 | -0.04 | 0.05 | 0.06 | -0.04 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 2.91 | -1.10 | 1.94 | -5.40 | 2.67 | 1.45 |
| 2013 | 0.32 | 2.42 | -2.21 | 1.37 | -6.71 | 1.00 | -0.41 |
| 2014 | -0.15 | -0.33 | -2.99 | -0.98 | -6.43 | -0.40 | -1.18 |
| 2015 | 0.83 | 1.38 | -1.26 | 1.08 | -3.78 | -0.26 | -1.01 |
| 2016 | 0.87 | 0.84 | -1.68 | 2.12 | -2.46 | 1.16 | 0.19 |
| 2017 | 0.65 | 1.64 | -1.97 | 1.82 | -5.06 | 1.36 | 0.21 |
| 2018 | 0.46 | 2.01 | -1.43 | 2.34 | -4.06 | 0.32 | -0.74 |
| 2019 | -0.22 | -0.54 | -3.32 | -1.14 | -6.59 | 1.60 | 0.53 |
| 2020 | 0.46 | 1.94 | 0.91 | 0.80 | -1.28 | 1.28 | 0.87 |
| 2021 | 0.18 | 0.52 | -1.09 | 0.25 | -3.03 | 0.95 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.08

- Top 1% of name-days: 47% of the gross P&L (14% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 3.79% against 3.76%).
- Against the market: long side 1.98% a year (Sharpe 1.09), short side 1.79% (Sharpe 0.91; positive = its names lagged the market); long share 53%. Raw: long 9.86%, short -6.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.56% | 1.04 | 0.36 |
| mid | 34% | 1.29% | 0.84 | 0.36 |
| high | 24% | 0.91% | 0.78 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.042% | -1.1% | 2014 |
| CWEI@2004-01-02 |  | -0.039% | -1.0% | 1340 |
| HOLI@2008-08-01 | HOLI | 0.035% | 0.9% | 2390 |
| BZH@2004-01-02 | BZH | 0.034% | 0.9% | 2307 |
| PBYI@2012-10-19 | PBYI | 0.033% | 0.9% | 1951 |
| ARVN@2018-09-27 | ARVN | -0.033% | -0.9% | 487 |
| CSTM@2013-05-23 | CSTM | 0.032% | 0.9% | 1701 |
| INSM@2004-01-02 | INSM | 0.031% | 0.8% | 2055 |
| ACHC@2011-11-01 | ACHC | 0.029% | 0.8% | 2264 |
| MBI@2004-01-02 | MBI | -0.028% | -0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00111 | 281.1% | -0.3129% | -0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00267 | 110.5% | 0.2950% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00086 | 295.4% | 0.2555% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00248 | 95.1% | -0.2359% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00105 | 193.5% | 0.2032% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00150 | 130.0% | -0.1946% | -0.5% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00319 | -58.4% | -0.1865% | -0.5% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00279 | 65.5% | -0.1828% | -0.5% |  |
| 2020-03-18 | ATKR@2016-06-10 | ATKR | 0.00438 | -40.8% | -0.1788% | -0.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00198 | 84.4% | 0.1666% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: 1% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.68% against 2.62%).
- Against the market: long side 1.42% a year (Sharpe 0.79), short side 1.21% (Sharpe 0.55; positive = its names lagged the market); long share 54%. Raw: long 9.30%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 2.14% | 1.32 | 0.37 |
| mid | 19% | 0.50% | 0.31 | 0.36 |
| high | -0% | -0.01% | -0.01 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MBI@2004-01-02 | MBI | -0.048% | -1.8% | 2023 |
| EXTN@2015-11-04 | EXTN | -0.046% | -1.8% | 700 |
| CSTM@2013-05-23 | CSTM | 0.045% | 1.7% | 1442 |
| ASPS@2009-08-10 | ASPS | -0.043% | -1.7% | 1972 |
| ATKR@2016-06-10 | ATKR | -0.041% | -1.6% | 995 |
| ICPT@2012-10-11 | ICPT | -0.040% | -1.5% | 1368 |
| ANK@2004-01-02 | ATNI | 0.039% | 1.5% | 2129 |
| TSRO@2012-06-28 |  | 0.037% | 1.4% | 1003 |
| PRTA@2012-12-21 | PRTA | 0.037% | 1.4% | 1581 |
| WTW@2004-01-02 | WW | -0.037% | -1.4% | 1723 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00149 | 281.1% | -0.4197% | -1.6% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00657 | 55.7% | -0.3657% | -1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00257 | 130.0% | -0.3347% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00126 | 193.5% | 0.2429% | 0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00204 | 110.5% | 0.2260% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00204 | 108.0% | 0.2207% | 0.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00237 | 92.6% | 0.2199% | 0.8% |  |
| 2020-03-18 | ATKR@2016-06-10 | ATKR | 0.00535 | -40.8% | -0.2184% | -0.8% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00235 | 80.4% | 0.1886% | 0.7% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00257 | 72.4% | -0.1861% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.16 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **15,346**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
