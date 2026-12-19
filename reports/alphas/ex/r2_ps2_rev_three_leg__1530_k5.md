# r2_ps2_rev_three_leg__1530_k5

The three-leg score over the 5 newest days (d = t to 15:30).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.08** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.73 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.09 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.64 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.37 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 19.2% |
| cost-model cost a year | 5.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.58% / 1.41% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.68 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.84 | 0.44 |
| residual Sharpe after momentum and reversal | 0.73 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.68 |
| rank IC x 100 | 0.22 | 0.20 |
| IC t-stat | 1.64 | 1.20 |
| P&L t-stat, gross, unsmoothed | 2.37 | 1.39 |
| Sharpe, gross, best-net half-life | 1.00 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.07 |
| best-net half-life | 10 | 20 |
| style R² | 0.62 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.08 | **0.73** | 0.03 | 0.67 | 0.67 |
| unsmoothed (h0) | 0.84 | 0.38 | 0.06 | 0.57 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.33 | 0.10 | -0.12 | 0.08 | 0.30 | -0.03 | -0.73 | 0.03 | -0.19 | 0.04 | 0.17 | 0.09 | 0.11 | 0.06 | 0.62 | -1.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.21 | 0.84 | -6.96% | 9.36% | 74.3% |
| 2 | -0.54 | 1.05 | -1.70% | 4.78% | 38.0% |
| 5 | -0.07 | 1.08 | -0.21% | 3.28% | 26.1% |
| 10 | 0.11 | 1.00 | 0.32% | 2.41% | 19.2% |
| 20 | 0.09 | 0.77 | 0.26% | 1.76% | 14.0% |
| 40 | -0.04 | 0.49 | -0.11% | 1.30% | 10.3% |
| 60 | -0.12 | 0.35 | -0.33% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | -0.04 | 0.07 | 0.08 | 0.04 | 0.06 | 0.06 | -0.03 | -0.08 | -0.09 | 0.16 | 0.21 | 0.13 | 0.10 | 0.11 | 0.03 | 0.04 | -0.09 | -0.12 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.55 | -0.58 | 1.95 | -4.26 | 1.83 | 0.34 |
| 2013 | 0.19 | 2.58 | -0.29 | 2.03 | -5.20 | 2.06 | -0.03 |
| 2014 | -0.06 | 0.12 | -1.40 | -0.18 | -4.80 | -0.25 | -1.35 |
| 2015 | 0.52 | 1.33 | -0.35 | 1.80 | -2.56 | 0.79 | -0.48 |
| 2016 | 0.31 | 0.71 | -0.90 | 1.34 | -3.05 | 0.57 | -0.59 |
| 2017 | 0.37 | 1.64 | -0.48 | 0.98 | -4.63 | 1.39 | -0.21 |
| 2018 | 0.28 | 0.20 | -1.78 | 1.78 | -3.87 | -0.36 | -1.75 |
| 2019 | -0.03 | 1.07 | -0.67 | -0.76 | -5.37 | 1.61 | 0.32 |
| 2020 | 0.20 | 1.41 | 0.90 | 1.15 | -0.18 | 1.34 | 0.94 |
| 2021 | 0.23 | 1.97 | 1.01 | 0.66 | -1.77 | 2.13 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.08

- Top 1% of name-days: 62% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 3.23% against 3.32%).
- Against the market: long side 1.72% a year (Sharpe 1.00), short side 1.60% (Sharpe 1.09; positive = its names lagged the market); long share 52%. Raw: long 9.59%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.21% | 0.96 | 0.33 |
| mid | 40% | 1.33% | 1.08 | 0.34 |
| high | 23% | 0.78% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.035% | 1.1% | 2055 |
| TGI@2004-01-02 | TGI | 0.034% | 1.0% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.031% | 0.9% | 2517 |
| X@2004-01-02 | X | -0.031% | -0.9% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.029% | -0.9% | 2517 |
| TRGP@2010-12-07 | TRGP | -0.027% | -0.8% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.027% | -0.8% | 2014 |
| INHX@2004-06-04 |  | 0.026% | 0.8% | 39 |
| UCTT@2004-03-25 | UCTT | 0.026% | 0.8% | 1196 |
| BZH@2004-01-02 | BZH | 0.026% | 0.8% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00114 | 281.1% | -0.3199% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00183 | 140.1% | 0.2567% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00141 | 170.8% | 0.2407% | 0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00159 | 103.9% | 0.1656% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00084 | 193.5% | 0.1634% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00142 | 109.7% | 0.1554% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1542% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00124 | 119.6% | 0.1486% | 0.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00121 | 120.1% | -0.1456% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00089 | 145.0% | 0.1293% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.84

- Top 1% of name-days: 41% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.62% against 2.64%).
- Against the market: long side 1.22% a year (Sharpe 0.71), short side 1.42% (Sharpe 0.93; positive = its names lagged the market); long share 46%. Raw: long 9.10%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 1.73% | 1.32 | 0.33 |
| mid | 29% | 0.77% | 0.58 | 0.34 |
| high | 5% | 0.14% | 0.12 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.045% | -1.7% | 984 |
| IMMU@2004-01-02 |  | -0.041% | -1.5% | 920 |
| GME@2004-01-02 | GME | -0.039% | -1.5% | 2285 |
| MBI@2004-01-02 | MBI | -0.036% | -1.4% | 2517 |
| WTW@2004-01-02 | WW | -0.033% | -1.3% | 2411 |
| ICPT@2012-10-11 | ICPT | -0.032% | -1.2% | 2013 |
| GES@2004-01-02 | GES | 0.029% | 1.1% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.028% | 1.1% | 1911 |
| RAD@2004-01-02 | RAD | -0.028% | -1.1% | 1488 |
| AER@2006-11-21 | AER | -0.028% | -1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00084 | 281.1% | -0.2349% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00163 | 134.8% | -0.2197% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00089 | 193.5% | 0.1731% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00123 | 109.7% | 0.1354% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00043 | 295.4% | 0.1283% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00126 | 99.8% | -0.1262% | -0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00063 | 199.7% | 0.1261% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00069 | 171.6% | -0.1191% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00124 | 95.2% | 0.1183% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00095 | 121.7% | 0.1151% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.16 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **76,694**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
