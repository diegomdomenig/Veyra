# r2_sh14_rally_shorted_divergence__s63_small

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (63, 252), traded in the less liquid half only (63-session dollar volume through t-1).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.77 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.82 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 14% / -6% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 5.3% |
| cost-model cost a year | 2.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.62% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.55 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.69 | 0.48 |
| residual Sharpe after momentum and reversal | 0.77 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.60 |
| rank IC x 100 | 0.02 | -0.02 |
| IC t-stat | 0.36 | -0.23 |
| P&L t-stat, gross, unsmoothed | 2.19 | 1.52 |
| Sharpe, gross, best-net half-life | 0.65 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | -0.13 |
| best-net half-life | 10 | 10 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.77 | **0.77** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.69 | 0.67 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.03 | 0.02 | 0.05 | -0.02 | 0.13 | -0.06 | -0.01 | -0.06 | 0.02 | -0.00 | 0.02 | -0.05 | 0.00 | 0.01 | 0.04 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | 0.69 | -1.55% | 2.38% | 18.9% |
| 2 | -0.17 | 0.77 | -0.26% | 1.20% | 9.6% |
| 5 | 0.04 | 0.76 | 0.06% | 0.86% | 6.8% |
| 10 | 0.05 | 0.65 | 0.08% | 0.67% | 5.3% |
| 20 | 0.03 | 0.54 | 0.04% | 0.53% | 4.2% |
| 40 | -0.00 | 0.45 | -0.00% | 0.43% | 3.4% |
| 60 | -0.01 | 0.42 | -0.01% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.08 | 0.07 | 0.05 | 0.04 | 0.05 | 0.04 | 0.07 | 0.08 | 0.05 | 0.05 | 0.02 | 0.03 | 0.01 | -0.03 | 0.02 | -0.03 | -0.05 | -0.05 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.19 | -1.34 | -0.51 | -2.61 | 0.10 | -0.60 |
| 2013 | -0.02 | -0.34 | -1.50 | -0.27 | -2.40 | -0.71 | -1.44 |
| 2014 | -0.00 | 0.68 | -0.50 | 0.47 | -1.62 | 0.82 | 0.09 |
| 2015 | 0.02 | -0.28 | -1.29 | 0.52 | -1.29 | -1.00 | -1.63 |
| 2016 | -0.02 | 2.26 | 1.29 | 2.17 | 0.41 | 1.82 | 1.18 |
| 2017 | -0.15 | 0.56 | -0.44 | 0.20 | -1.62 | 0.72 | 0.11 |
| 2018 | 0.29 | 3.37 | 2.45 | 3.82 | 2.13 | 2.76 | 2.15 |
| 2019 | -0.06 | 0.38 | -0.53 | -0.08 | -1.65 | 1.07 | 0.47 |
| 2020 | 0.41 | 0.37 | -0.34 | 0.02 | -1.26 | 0.31 | -0.15 |
| 2021 | -0.21 | 0.90 | 0.07 | 0.86 | -0.65 | 0.73 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.77

- Top 1% of name-days: 4% of the gross P&L (14% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.23% against 1.20%).
- Against the market: long side 0.40% a year (Sharpe 0.21), short side 0.79% (Sharpe 0.38; positive = its names lagged the market); long share 34%. Raw: long 8.28%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.15% | -0.11 | 0.64 |
| mid | 110% | 1.32% | 1.39 | 0.36 |
| high | 2% | 0.02% | 0.75 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.058% | 4.8% | 1806 |
| ESPR@2013-06-26 | ESPR | -0.057% | -4.7% | 1720 |
| OSTK@2004-01-02 | OSTK | 0.051% | 4.2% | 1506 |
| AMKR@2004-01-02 | AMKR | 0.050% | 4.2% | 1766 |
| MOV@2004-01-02 | MOV | 0.050% | 4.2% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.049% | -4.1% | 1869 |
| LAD@2004-01-02 | LAD | -0.046% | -3.9% | 2455 |
| ITCI@2014-01-31 | ITCI | -0.045% | -3.8% | 1513 |
| PJC@2004-01-02 | PIPR | -0.044% | -3.7% | 2517 |
| LSCC@2004-01-02 | LSCC | -0.044% | -3.7% | 1849 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00258 | 193.5% | -0.4997% | -4.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00201 | 120.1% | 0.2419% | 2.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00252 | 92.4% | -0.2329% | -1.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00260 | 87.7% | -0.2277% | -1.9% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00275 | 82.2% | 0.2257% | 1.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00223 | 96.0% | 0.2136% | 1.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00225 | 85.3% | 0.1919% | 1.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00254 | 74.1% | -0.1883% | -1.6% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00227 | -82.8% | 0.1882% | 1.6% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00160 | 112.4% | -0.1797% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 2% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.12% against 1.08%).
- Against the market: long side 0.24% a year (Sharpe 0.12), short side 0.84% (Sharpe 0.39; positive = its names lagged the market); long share 22%. Raw: long 8.12%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.08% | -0.06 | 0.64 |
| mid | 107% | 1.15% | 1.22 | 0.36 |
| high | 1% | 0.01% | 0.36 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | -0.063% | -5.8% | 1163 |
| SGMO@2004-01-02 | SGMO | 0.058% | 5.4% | 1608 |
| AMKR@2004-01-02 | AMKR | 0.052% | 4.8% | 1744 |
| ITCI@2014-01-31 | ITCI | -0.049% | -4.5% | 1393 |
| LAD@2004-01-02 | LAD | -0.048% | -4.4% | 1479 |
| MOV@2004-01-02 | MOV | 0.047% | 4.3% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.046% | 4.2% | 1304 |
| PARR@2014-07-22 | PARR | -0.044% | -4.1% | 546 |
| LSCC@2004-01-02 | LSCC | -0.042% | -3.9% | 1415 |
| TSE@2014-06-12 | TSE | 0.042% | 3.9% | 1015 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00259 | 193.5% | -0.5011% | -4.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00305 | 87.7% | -0.2675% | -2.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00184 | 120.1% | 0.2215% | 2.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00240 | 92.4% | -0.2215% | -2.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00249 | 82.2% | 0.2043% | 1.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00201 | 96.0% | 0.1925% | 1.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00220 | 85.3% | 0.1879% | 1.7% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00224 | -82.8% | 0.1851% | 1.7% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00240 | 74.1% | -0.1780% | -1.7% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00209 | -78.8% | -0.1646% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.06 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **54,098**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
