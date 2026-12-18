# r2_ps14_liq_matched_horizon_rev__1530_flip

__flip ending at 15:30 of t.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.33 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.87 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.00 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 15.8% |
| cost-model cost a year | 4.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / 1.47% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.52 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.73 | 0.41 |
| residual Sharpe after momentum and reversal | 0.33 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.56 |
| rank IC x 100 | 0.33 | 0.36 |
| IC t-stat | 2.00 | 1.87 |
| P&L t-stat, gross, unsmoothed | 2.00 | 1.25 |
| Sharpe, gross, best-net half-life | 0.74 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.59 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.81 | **0.33** | -0.07 | 0.96 | 0.75 |
| unsmoothed (h0) | 0.73 | 0.17 | -0.01 | 0.84 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.04 | -0.11 | 0.07 | 0.26 | -0.27 | -0.61 | -0.04 | -0.31 | 0.16 | 0.28 | 0.17 | 0.19 | -0.02 | 0.59 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.57 | 0.73 | -6.03% | 8.60% | 68.3% |
| 2 | -0.24 | 0.81 | -0.99% | 4.10% | 32.6% |
| 5 | 0.09 | 0.80 | 0.36% | 2.71% | 21.5% |
| 10 | 0.21 | 0.74 | 0.86% | 2.00% | 15.8% |
| 20 | 0.12 | 0.52 | 0.54% | 1.48% | 11.7% |
| 40 | -0.06 | 0.23 | -0.27% | 1.12% | 8.9% |
| 60 | -0.16 | 0.09 | -0.79% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.02 | 0.10 | 0.01 | -0.07 | -0.05 | -0.03 | -0.00 | -0.11 | -0.09 | 0.06 | 0.13 | 0.08 | -0.04 | -0.14 | -0.06 | 0.00 | -0.01 | -0.08 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 2.09 | -0.25 | 1.36 | -3.98 | 2.39 | 1.46 |
| 2013 | 0.17 | 0.43 | -2.19 | 0.80 | -5.18 | -0.40 | -1.48 |
| 2014 | 0.02 | -0.59 | -2.11 | -0.87 | -4.45 | -0.91 | -1.57 |
| 2015 | 0.18 | -0.11 | -1.52 | 0.24 | -3.06 | -0.56 | -1.17 |
| 2016 | 0.52 | 1.30 | -0.27 | 1.09 | -2.27 | 1.89 | 1.15 |
| 2017 | 0.85 | 1.31 | -0.77 | 1.60 | -3.44 | 1.00 | 0.08 |
| 2018 | 0.54 | 1.64 | -0.42 | 2.31 | -2.22 | 0.28 | -0.59 |
| 2019 | -0.09 | 0.01 | -1.68 | -0.68 | -4.32 | 1.62 | 0.84 |
| 2020 | 0.96 | 1.83 | 1.37 | 1.80 | 0.81 | 1.39 | 1.14 |
| 2021 | 0.02 | 0.60 | -0.24 | 0.22 | -1.64 | 0.95 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.81

- Top 1% of name-days: 57% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 3.51% against 3.37%).
- Against the market: long side 1.74% a year (Sharpe 0.73), short side 1.63% (Sharpe 0.83; positive = its names lagged the market); long share 52%. Raw: long 9.62%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.03% | 0.72 | 0.32 |
| mid | 42% | 1.41% | 0.86 | 0.35 |
| high | 28% | 0.93% | 0.55 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.036% | -1.1% | 2285 |
| ITCI@2014-01-31 | ITCI | -0.036% | -1.1% | 1595 |
| INSM@2004-01-02 | INSM | 0.035% | 1.0% | 2055 |
| PCR@2004-01-02 | TPC | 0.032% | 1.0% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.032% | -0.9% | 2014 |
| AMC@2013-12-18 | AMC | -0.029% | -0.9% | 1491 |
| GCO@2004-01-02 | GCO | 0.029% | 0.8% | 2517 |
| SDRL@2010-04-15 | SDRL | -0.028% | -0.8% | 1151 |
| SIG@2004-11-16 | SIG | 0.027% | 0.8% | 2517 |
| ITG@2004-01-02 |  | -0.027% | -0.8% | 1805 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00127 | 281.1% | -0.3565% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00152 | 193.5% | -0.2939% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00156 | 134.8% | -0.2103% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00114 | 171.6% | 0.1954% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00191 | 95.2% | -0.1821% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 130.4% | 0.1627% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00143 | 112.4% | -0.1608% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00088 | 168.1% | -0.1487% | -0.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00161 | 87.0% | 0.1401% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00145 | 92.7% | -0.1348% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.90% against 2.83%).
- Against the market: long side 1.16% a year (Sharpe 0.56), short side 1.67% (Sharpe 0.89; positive = its names lagged the market); long share 41%. Raw: long 9.04%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 1.44% | 1.03 | 0.33 |
| mid | 34% | 0.97% | 0.62 | 0.34 |
| high | 15% | 0.42% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -1.7% | 2285 |
| ITCI@2014-01-31 | ITCI | -0.032% | -1.1% | 1595 |
| GCO@2004-01-02 | GCO | 0.031% | 1.1% | 2517 |
| CWEI@2004-01-02 |  | -0.029% | -1.0% | 1336 |
| ICPT@2012-10-11 | ICPT | -0.028% | -1.0% | 2013 |
| GES@2004-01-02 | GES | 0.027% | 1.0% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.027% | -1.0% | 545 |
| HOLI@2008-08-01 | HOLI | 0.025% | 0.9% | 2390 |
| ZAGG@2009-11-10 | ZAGG | 0.025% | 0.9% | 1087 |
| KRYS@2017-09-20 | KRYS | 0.024% | 0.9% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00096 | 281.1% | -0.2698% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00108 | 193.5% | -0.2088% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00062 | 295.4% | 0.1821% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00124 | 134.8% | -0.1674% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00107 | 145.0% | 0.1550% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00158 | 95.2% | -0.1503% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00077 | 171.6% | 0.1317% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00094 | 124.5% | 0.1165% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00093 | 119.6% | 0.1108% | 0.4% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00136 | 80.4% | 0.1091% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.20 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **10,320**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
