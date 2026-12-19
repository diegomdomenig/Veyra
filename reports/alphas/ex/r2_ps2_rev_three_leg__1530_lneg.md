# r2_ps2_rev_three_leg__1530_lneg

lambda = -0.5: the overnight leg reverted too (d = t to 15:30).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.00** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.68 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.05 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 2.68 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 2.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 24.7% |
| cost-model cost a year | 8.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.16% / 1.58% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.70 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.76 | 0.35 |
| residual Sharpe after momentum and reversal | 0.68 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.73 |
| rank IC x 100 | 0.44 | 0.50 |
| IC t-stat | 2.68 | 2.55 |
| P&L t-stat, gross, unsmoothed | 2.17 | 1.16 |
| Sharpe, gross, best-net half-life | 0.91 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.00 |
| best-net half-life | 10 | 10 |
| style R² | 0.74 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.00 | **0.68** | -0.01 | 0.96 | 0.79 |
| unsmoothed (h0) | 0.76 | 0.33 | 0.02 | 0.61 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.37 | 0.09 | -0.10 | 0.07 | 0.26 | -0.19 | -0.79 | -0.01 | -0.27 | 0.11 | 0.24 | 0.13 | 0.15 | 0.01 | 0.74 | -1.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.29 | 0.76 | -8.30% | 10.80% | 85.7% |
| 2 | -0.57 | 1.00 | -2.31% | 6.10% | 48.4% |
| 5 | -0.09 | 0.99 | -0.37% | 4.23% | 33.5% |
| 10 | 0.09 | 0.91 | 0.38% | 3.11% | 24.7% |
| 20 | 0.06 | 0.68 | 0.26% | 2.28% | 18.1% |
| 40 | -0.08 | 0.37 | -0.34% | 1.69% | 13.4% |
| 60 | -0.17 | 0.21 | -0.76% | 1.44% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.09 | 0.03 | -0.01 | -0.15 | -0.07 | 0.00 | -0.09 | -0.20 | -0.16 | 0.03 | 0.19 | 0.10 | -0.02 | -0.12 | -0.06 | 0.02 | 0.01 | 0.02 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 2.29 | -1.27 | 1.12 | -5.51 | 2.33 | 0.80 |
| 2013 | 0.12 | 1.89 | -2.14 | 0.62 | -6.48 | 1.20 | -0.69 |
| 2014 | 0.29 | -0.09 | -2.46 | -0.27 | -4.88 | -0.46 | -1.53 |
| 2015 | 0.77 | 0.94 | -1.36 | 1.03 | -3.50 | -0.13 | -1.14 |
| 2016 | 0.70 | 1.14 | -1.23 | 1.92 | -2.09 | 1.40 | 0.17 |
| 2017 | 0.71 | 1.11 | -1.98 | 1.17 | -4.51 | 0.83 | -0.65 |
| 2018 | 0.50 | 1.94 | -0.94 | 2.06 | -3.39 | 0.76 | -0.65 |
| 2019 | 0.02 | -0.32 | -2.74 | -0.74 | -5.32 | 1.53 | 0.21 |
| 2020 | 1.18 | 2.16 | 1.48 | 1.58 | 0.25 | 1.77 | 1.40 |
| 2021 | 0.07 | 0.29 | -0.95 | -0.11 | -2.53 | 0.76 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.00

- Top 1% of name-days: 54% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 4.08% against 4.04%).
- Against the market: long side 2.18% a year (Sharpe 1.00), short side 1.85% (Sharpe 0.95; positive = its names lagged the market); long share 54%. Raw: long 10.06%, short -6.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.58% | 1.08 | 0.33 |
| mid | 38% | 1.52% | 0.95 | 0.34 |
| high | 23% | 0.94% | 0.59 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.077% | -1.9% | 2285 |
| AMC@2013-12-18 | AMC | -0.041% | -1.0% | 1491 |
| ICPT@2012-10-11 | ICPT | -0.038% | -0.9% | 2014 |
| SPPI@2004-01-02 | SPPI | 0.030% | 0.7% | 1592 |
| INSM@2004-01-02 | INSM | 0.029% | 0.7% | 2055 |
| HOLI@2008-08-01 | HOLI | 0.028% | 0.7% | 2390 |
| IPOA@2017-09-29 | SPCE | -0.028% | -0.7% | 545 |
| MBI@2004-01-02 | MBI | -0.028% | -0.7% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.027% | 0.7% | 2517 |
| GCO@2004-01-02 | GCO | 0.024% | 0.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00201 | 134.8% | -0.2709% | -0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00086 | 281.1% | -0.2415% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00225 | 95.2% | -0.2146% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00068 | 295.4% | 0.2013% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00130 | 140.1% | 0.1823% | 0.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00256 | 67.9% | -0.1738% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00110 | 145.0% | 0.1597% | 0.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00144 | 110.5% | 0.1592% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00171 | 92.7% | -0.1583% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00130 | 119.6% | 0.1555% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: 19% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.85% against 2.75%).
- Against the market: long side 1.11% a year (Sharpe 0.57), short side 1.64% (Sharpe 0.92; positive = its names lagged the market); long share 40%. Raw: long 9.00%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.92% | 1.41 | 0.33 |
| mid | 26% | 0.70% | 0.46 | 0.34 |
| high | 5% | 0.13% | 0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.092% | -3.4% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.042% | -1.5% | 2013 |
| AMC@2013-12-18 | AMC | -0.038% | -1.4% | 1491 |
| MBI@2004-01-02 | MBI | -0.038% | -1.4% | 2517 |
| OMER@2009-10-08 | OMER | -0.036% | -1.3% | 1742 |
| ASPS@2009-08-10 | ASPS | -0.029% | -1.1% | 2185 |
| STRP@2013-08-01 |  | -0.029% | -1.0% | 564 |
| ZAGG@2009-11-10 | ZAGG | 0.027% | 1.0% | 1087 |
| GGC@2004-01-02 |  | -0.027% | -1.0% | 1174 |
| MTRX@2004-01-02 | MTRX | 0.026% | 1.0% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00101 | 230.9% | -0.2332% | -0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2254% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00163 | 134.8% | -0.2204% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00064 | 295.4% | 0.1883% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00196 | 95.2% | -0.1867% | -0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00122 | 130.0% | -0.1585% | -0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00109 | 124.5% | 0.1362% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1357% | 0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00144 | 92.7% | -0.1335% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00069 | 193.5% | 0.1334% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.29 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **76,764**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
