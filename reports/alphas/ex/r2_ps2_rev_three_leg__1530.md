# r2_ps2_rev_three_leg__1530

Sum over the 3 newest days (d = t to 15:30) of 2^(-j/2) (0.5 a - b - 2c): a = overnight, b = open -> VWAP, c = VWAP -> close legs in sigma units.

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.07** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.73 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.09 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.64 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 16.9% |
| cost-model cost a year | 5.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 1.14% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.64 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.72 | 0.26 |
| residual Sharpe after momentum and reversal | 0.73 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.65 |
| rank IC x 100 | 0.22 | 0.16 |
| IC t-stat | 1.64 | 0.97 |
| P&L t-stat, gross, unsmoothed | 2.13 | 0.87 |
| Sharpe, gross, best-net half-life | 0.79 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | -0.02 |
| best-net half-life | 20 | 40 |
| style R² | 0.58 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.07 | **0.73** | 0.02 | 0.71 | 0.67 |
| unsmoothed (h0) | 0.72 | 0.28 | 0.05 | 0.49 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.34 | 0.10 | -0.14 | 0.08 | 0.30 | -0.17 | -0.67 | -0.03 | -0.23 | 0.10 | 0.22 | 0.13 | 0.14 | 0.02 | 0.58 | -1.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.81 | 0.72 | -8.61% | 10.56% | 83.8% |
| 2 | -0.86 | 1.03 | -2.80% | 5.89% | 46.7% |
| 5 | -0.26 | 1.07 | -0.85% | 4.04% | 32.0% |
| 10 | -0.03 | 1.00 | -0.09% | 2.94% | 23.4% |
| 20 | -0.00 | 0.79 | -0.01% | 2.13% | 16.9% |
| 40 | -0.10 | 0.51 | -0.28% | 1.56% | 12.4% |
| 60 | -0.17 | 0.36 | -0.49% | 1.32% | 10.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | -0.03 | 0.01 | 0.01 | 0.01 | 0.09 | 0.14 | -0.06 | -0.17 | -0.15 | 0.12 | 0.19 | 0.11 | 0.07 | 0.11 | 0.04 | 0.06 | -0.03 | -0.03 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 1.81 | -0.73 | 2.05 | -5.08 | 2.04 | 0.88 |
| 2013 | 0.06 | 2.86 | -0.56 | 1.55 | -6.46 | 1.77 | 0.05 |
| 2014 | -0.13 | 0.00 | -1.80 | -0.58 | -5.90 | -0.60 | -1.51 |
| 2015 | 0.47 | 1.49 | -0.51 | 1.48 | -3.46 | 0.16 | -0.92 |
| 2016 | 0.39 | 0.81 | -1.11 | 1.54 | -3.36 | 0.39 | -0.64 |
| 2017 | 0.35 | 1.62 | -0.88 | 0.85 | -5.54 | 0.83 | -0.52 |
| 2018 | 0.34 | 0.46 | -1.89 | 1.99 | -4.29 | -0.96 | -2.07 |
| 2019 | 0.10 | 0.85 | -1.21 | -0.70 | -5.93 | 1.46 | 0.35 |
| 2020 | 0.18 | 1.44 | 0.86 | 0.93 | -0.62 | 1.29 | 0.91 |
| 2021 | 0.11 | 1.66 | 0.55 | 0.36 | -2.41 | 1.85 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.07

- Top 1% of name-days: 62% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 3.36% against 3.44%).
- Against the market: long side 1.77% a year (Sharpe 0.98), short side 1.67% (Sharpe 1.10; positive = its names lagged the market); long share 52%. Raw: long 9.64%, short -6.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.28% | 0.96 | 0.33 |
| mid | 40% | 1.39% | 1.10 | 0.34 |
| high | 23% | 0.78% | 0.58 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.034% | 1.0% | 2055 |
| TGI@2004-01-02 | TGI | 0.033% | 1.0% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.032% | -0.9% | 2014 |
| GLNG@2004-01-02 | GLNG | 0.032% | 0.9% | 2517 |
| BZH@2004-01-02 | BZH | 0.030% | 0.9% | 2307 |
| UNFI@2004-01-02 | UNFI | -0.029% | -0.9% | 2517 |
| X@2004-01-02 | X | -0.028% | -0.8% | 2517 |
| SIG@2004-11-16 | SIG | 0.027% | 0.8% | 2517 |
| INHX@2004-06-04 |  | 0.027% | 0.8% | 39 |
| ELY@2004-01-02 | ELY | 0.026% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00133 | 281.1% | -0.3732% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00189 | 140.1% | 0.2648% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00132 | 170.8% | 0.2259% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00100 | 193.5% | 0.1943% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00158 | 103.9% | 0.1645% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00134 | 119.6% | 0.1603% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00138 | 109.7% | 0.1513% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1405% | 0.4% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00341 | -41.2% | -0.1403% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00081 | 171.6% | 0.1390% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: 33% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.21% against 2.20%).
- Against the market: long side 1.01% a year (Sharpe 0.60), short side 1.19% (Sharpe 0.80; positive = its names lagged the market); long share 46%. Raw: long 8.89%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 1.64% | 1.28 | 0.33 |
| mid | 25% | 0.55% | 0.41 | 0.34 |
| high | 0% | 0.01% | 0.01 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -2.5% | 2285 |
| NVAX@2004-01-02 | NVAX | -0.039% | -1.8% | 984 |
| IMMU@2004-01-02 |  | -0.038% | -1.7% | 920 |
| MBI@2004-01-02 | MBI | -0.034% | -1.5% | 2517 |
| GES@2004-01-02 | GES | 0.030% | 1.4% | 2517 |
| WTW@2004-01-02 | WW | -0.030% | -1.4% | 2411 |
| ICPT@2012-10-11 | ICPT | -0.030% | -1.3% | 2013 |
| AER@2006-11-21 | AER | -0.028% | -1.3% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.026% | 1.2% | 1911 |
| RAD@2004-01-02 | RAD | -0.026% | -1.2% | 1488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2321% | -1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00156 | 134.8% | -0.2109% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00083 | 193.5% | 0.1614% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1447% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00138 | 95.2% | 0.1319% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00065 | 199.7% | 0.1291% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00127 | 99.8% | -0.1271% | -0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00094 | 124.5% | 0.1173% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00066 | 171.6% | -0.1133% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 130.4% | -0.1084% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.13 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **76,568**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
