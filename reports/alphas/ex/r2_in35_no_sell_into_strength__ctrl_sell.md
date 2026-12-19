# r2_in35_no_sell_into_strength__ctrl_sell

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) failed: such a sale known in the last 40 sessions; control: the momentum-matched names whose insiders did sell; score +1 while all hold, for at most 40 sessions of a run, 0 elsewhere.

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.25** |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.11 / -0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / -0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 223% / 20% / 152% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.02 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.50 | -0.73 |
| residual Sharpe after momentum and reversal | 0.11 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.06 |
| rank IC x 100 | 0.00 | -0.38 |
| IC t-stat | 0.00 | -1.86 |
| P&L t-stat, gross, unsmoothed | -1.44 | -2.12 |
| Sharpe, gross, best-net half-life | 0.25 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.14 |
| best-net half-life | 60 | 40 |
| style R² | 0.50 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.25 | **0.11** | 0.32 | -0.06 | 0.45 |
| unsmoothed (h0) | -0.50 | -0.44 | 0.13 | -0.14 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | 0.07 | 0.07 | -0.05 | -0.17 | 0.63 | 0.08 | 0.36 | 0.10 | -0.27 | -0.29 | -0.24 | -0.26 | 0.19 | 0.50 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | -0.50 | -3.39% | 2.31% | 18.3% |
| 2 | -0.90 | -0.22 | -1.77% | 1.20% | 9.5% |
| 5 | -0.65 | -0.12 | -1.34% | 0.93% | 7.4% |
| 10 | -0.42 | 0.01 | -0.96% | 0.78% | 6.2% |
| 20 | -0.11 | 0.20 | -0.25% | 0.49% | 3.9% |
| 40 | -0.06 | 0.22 | -0.14% | 0.38% | 3.0% |
| 60 | -0.01 | 0.25 | -0.02% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.17 | -0.14 | -0.02 | 0.04 | -0.02 | -0.03 | 0.03 | -0.17 | -0.18 | -0.09 | -0.18 | -0.43 | -0.25 | -0.31 | 0.00 | -0.30 | -0.25 | -0.09 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.63 | 1.36 | 1.01 | 0.09 | -1.50 | 1.36 | 1.01 |
| 2013 | 0.69 | -0.88 | -1.21 | -1.33 | -2.84 | -0.88 | -1.21 |
| 2014 | -0.09 | -0.87 | -1.26 | -0.74 | -3.06 | -0.87 | -1.26 |
| 2015 | -1.01 | 2.67 | 2.41 | 2.16 | 0.68 | 2.67 | 2.41 |
| 2016 | -0.05 | -0.94 | -1.28 | -0.37 | -1.50 | -0.94 | -1.28 |
| 2017 | 0.18 | 0.66 | 0.33 | -1.67 | -3.21 | 0.66 | 0.33 |
| 2018 | -0.41 | 0.49 | 0.23 | 0.26 | -1.24 | 0.49 | 0.23 |
| 2019 | -1.41 | -0.74 | -0.99 | -2.63 | -4.05 | -0.74 | -0.99 |
| 2020 | 0.78 | 0.14 | -0.09 | -1.19 | -1.77 | 0.14 | -0.09 |
| 2021 | 1.47 | 0.19 | 0.01 | 0.15 | -0.62 | 0.19 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.25

- Top 1% of name-days: 223% of the gross P&L (20% of the absolute contributions); top 10 names: 152%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.61% against 0.55%).
- Against the market: long side 0.53% a year (Sharpe 0.19), short side 0.02% (Sharpe 0.02; positive = its names lagged the market); long share 96%. Raw: long 8.27%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 102% | 0.56% | 0.73 | 0.23 |
| mid | 11% | 0.06% | 0.06 | 0.32 |
| high | -13% | -0.07% | -0.05 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PNFP@2004-01-02 | PNFP | 0.102% | 18.6% | 2511 |
| CASH@2005-01-12 | CASH | 0.096% | 17.3% | 1252 |
| ALGN@2004-01-02 | ALGN | 0.092% | 16.7% | 2511 |
| TEX@2004-01-02 | TEX | 0.091% | 16.6% | 2511 |
| NANO@2004-01-02 | ONTO | 0.087% | 15.8% | 1711 |
| MKTX@2004-11-05 | MKTX | 0.083% | 15.0% | 2511 |
| WWE@2004-01-02 | WWE | 0.077% | 13.9% | 2511 |
| SCST@2004-01-02 | SAIA | 0.074% | 13.5% | 2511 |
| TYL@2004-01-02 | TYL | 0.069% | 12.5% | 2511 |
| MANH@2004-01-02 | MANH | 0.066% | 11.9% | 2511 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-10 | TTD@2016-09-21 | TTD | 0.01962 | -26.0% | -0.5097% | -9.3% |  |
| 2021-03-09 | SFIX@2017-11-17 | SFIX | 0.01239 | -28.2% | -0.3487% | -6.3% |  |
| 2021-02-26 | TPIC@2016-07-22 | TPIC | 0.01495 | -22.0% | -0.3297% | -6.0% |  |
| 2020-12-14 | TTGT@2007-05-17 | TTGT | 0.02003 | -16.4% | -0.3282% | -6.0% |  |
| 2021-04-29 | COHU@2004-01-02 | COHU | 0.01934 | -16.9% | -0.3276% | -6.0% |  |
| 2021-02-24 | ITRI@2004-01-02 | ITRI | 0.01758 | 18.5% | 0.3259% | 5.9% |  |
| 2013-09-18 | AFOP@2004-01-02 | AFOP | 0.02130 | 13.6% | 0.2895% | 5.3% |  |
| 2021-03-09 | TPIC@2016-07-22 | TPIC | 0.01474 | 18.2% | 0.2689% | 4.9% |  |
| 2021-03-09 | ITRI@2004-01-02 | ITRI | 0.01720 | -15.6% | -0.2689% | -4.9% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.00458 | 55.9% | 0.2563% | 4.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.50

- Top 1% of name-days: -105% of the gross P&L (34% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe -0.52 (return a year -0.98% against -0.96%).
- Against the market: long side -1.51% a year (Sharpe -0.58), short side 0.55% (Sharpe 0.42; positive = its names lagged the market); long share 157%. Raw: long 2.57%, short -3.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | 0.06% | 0.08 | 0.12 |
| mid | 13% | -0.12% | -0.12 | 0.15 |
| high | 94% | -0.90% | -0.66 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANAC@2010-11-24 | ANAC | 0.138% | -14.4% | 362 |
| QDEL@2004-01-02 | QDEL | 0.071% | -7.4% | 1203 |
| CLR@2007-05-15 | CLR | 0.062% | -6.5% | 1203 |
| PZZA@2004-01-02 | PZZA | -0.060% | 6.2% | 1203 |
| TDSC@2004-01-02 | DDD | 0.058% | -6.1% | 1195 |
| ASF@2004-01-02 | NSP | 0.057% | -6.0% | 1203 |
| ROST@2004-01-02 | ROST | 0.055% | -5.7% | 1203 |
| VICR@2004-01-02 | VICR | 0.050% | -5.3% | 331 |
| TPX@2004-01-02 | TPX | -0.049% | 5.2% | 1203 |
| MTH@2004-01-02 | MTH | 0.048% | -5.0% | 1203 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.01542 | 55.9% | 0.8624% | -9.0% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | 0.01298 | -48.9% | -0.6342% | 6.6% |  |
| 2015-10-23 | SKX@2004-01-02 | SKX | 0.01434 | -31.5% | -0.4517% | 4.7% |  |
| 2016-09-28 | TPX@2004-01-02 | TPX | 0.01973 | -22.4% | -0.4421% | 4.6% |  |
| 2020-06-15 | QDEL@2004-01-02 | QDEL | 0.02008 | 18.4% | 0.3698% | -3.9% |  |
| 2021-11-18 | AEHR@2004-01-02 | AEHR | 0.02122 | -15.7% | -0.3322% | 3.5% |  |
| 2020-12-14 | TTGT@2007-05-17 | TTGT | 0.02003 | -16.4% | -0.3282% | 3.4% |  |
| 2019-09-16 | OSTK@2004-01-02 | OSTK | 0.01198 | -20.8% | -0.2488% | 2.6% |  |
| 2015-10-30 | UVE@2007-04-30 | UVE | 0.02294 | -10.6% | -0.2442% | 2.6% |  |
| 2016-12-02 | XXIA@2004-01-02 | XXIA | 0.01653 | 14.8% | 0.2440% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.02 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **74,195**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
