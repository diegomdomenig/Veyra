# r2_ps2_rev_three_leg__k1

The three-leg score on the newest day only (close panel, d = t-1).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.07** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.74 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.10 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 13% / -1% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.67 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.09 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -1.79 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 19.5% |
| cost-model cost a year | 7.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.87% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.72 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.59 | 0.29 |
| residual Sharpe after momentum and reversal | 0.74 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.73 |
| rank IC x 100 | -0.08 | -0.07 |
| IC t-stat | -0.67 | -0.46 |
| P&L t-stat, gross, unsmoothed | 1.53 | 0.87 |
| Sharpe, gross, best-net half-life | 0.56 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.08 |
| best-net half-life | 40 | 60 |
| style R² | 0.56 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.07 | **0.74** | -0.00 | 0.70 | 0.67 |
| unsmoothed (h0) | 0.59 | 0.14 | 0.04 | 0.38 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.33 | 0.04 | -0.13 | 0.07 | 0.29 | -0.40 | -0.51 | -0.16 | -0.25 | 0.20 | 0.29 | 0.20 | 0.21 | -0.07 | 0.56 | -1.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.18 | 0.59 | -15.51% | 16.73% | 132.8% |
| 2 | -2.22 | 1.02 | -6.86% | 9.77% | 77.5% |
| 5 | -1.09 | 1.07 | -3.43% | 6.56% | 52.0% |
| 10 | -0.58 | 1.01 | -1.82% | 4.72% | 37.4% |
| 20 | -0.37 | 0.81 | -1.13% | 3.38% | 26.8% |
| 40 | -0.31 | 0.56 | -0.96% | 2.46% | 19.5% |
| 60 | -0.33 | 0.40 | -1.05% | 2.07% | 16.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | 0.01 | 0.08 | -0.13 | -0.02 | 0.16 | -0.00 | 0.05 | -0.28 | -0.02 | 0.20 | 0.04 | 0.09 | 0.05 | 0.01 | 0.12 | 0.01 | 0.05 | -0.10 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 1.50 | -2.23 | 2.66 | -8.62 | 1.13 | 0.18 |
| 2013 | -0.14 | 2.91 | -2.45 | 1.34 | -12.91 | 1.23 | -0.45 |
| 2014 | -0.49 | -0.04 | -3.03 | -1.45 | -11.44 | -0.54 | -1.60 |
| 2015 | 0.11 | 1.51 | -1.66 | 0.92 | -7.33 | -0.62 | -1.68 |
| 2016 | -0.48 | 0.24 | -2.97 | -0.08 | -8.41 | 0.60 | -0.75 |
| 2017 | 0.30 | 1.93 | -1.96 | 1.37 | -9.90 | 1.01 | -0.29 |
| 2018 | 0.38 | 0.37 | -3.25 | 2.18 | -7.81 | -1.61 | -2.65 |
| 2019 | -0.63 | 0.53 | -2.84 | -1.93 | -12.57 | 0.94 | -0.13 |
| 2020 | 0.02 | 1.60 | 0.67 | 1.05 | -2.07 | 1.07 | 0.63 |
| 2021 | -0.40 | 1.76 | -0.11 | 0.48 | -4.97 | 2.05 | 1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.07

- Top 1% of name-days: 69% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 3.35% against 3.37%).
- Against the market: long side 1.78% a year (Sharpe 1.00), short side 1.61% (Sharpe 1.07; positive = its names lagged the market); long share 53%. Raw: long 9.64%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.84% | 0.65 | 0.34 |
| mid | 44% | 1.48% | 1.15 | 0.33 |
| high | 31% | 1.05% | 0.79 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.068% | -2.0% | 2328 |
| INSM@2004-01-02 | INSM | 0.036% | 1.1% | 2055 |
| BZH@2004-01-02 | BZH | 0.035% | 1.0% | 2307 |
| WATT@2014-03-28 | WATT | 0.031% | 0.9% | 669 |
| UNFI@2004-01-02 | UNFI | -0.030% | -0.9% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.029% | 0.9% | 1742 |
| SIG@2004-11-16 | SIG | 0.029% | 0.8% | 2517 |
| BTE@2006-03-27 | BTE | -0.028% | -0.8% | 984 |
| AMC@2013-12-18 | AMC | -0.028% | -0.8% | 1491 |
| AXSM@2015-11-19 | AXSM | -0.028% | -0.8% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00288 | 199.7% | -0.5758% | -1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00118 | 281.1% | -0.3330% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00154 | 171.6% | 0.2638% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00136 | 140.1% | 0.1904% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00087 | 193.5% | 0.1682% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00136 | 120.1% | -0.1637% | -0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00093 | 170.8% | 0.1591% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00167 | 95.1% | -0.1583% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00130 | 119.6% | 0.1558% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00141 | 109.7% | 0.1549% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: 76% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.43% against 1.48%).
- Against the market: long side 0.70% a year (Sharpe 0.50), short side 0.78% (Sharpe 0.63; positive = its names lagged the market); long share 47%. Raw: long 8.58%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.12% | 0.11 | 0.34 |
| mid | 57% | 0.84% | 0.69 | 0.34 |
| high | 35% | 0.52% | 0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LCI@2004-01-02 | LCI | 0.029% | 1.9% | 1639 |
| CHRS@2014-11-06 | CHRS | 0.028% | 1.9% | 1491 |
| MODI@2004-01-02 | MOD | 0.028% | 1.9% | 2075 |
| CCXI@2012-02-08 | CCXI | 0.027% | 1.9% | 482 |
| EGHT@2004-01-02 | EGHT | 0.026% | 1.8% | 2307 |
| VRX@2004-01-02 | BHC | 0.026% | 1.7% | 2517 |
| CRBP@2015-04-16 | CRBP | 0.025% | 1.7% | 859 |
| RGEN@2004-01-02 | RGEN | 0.024% | 1.7% | 1911 |
| FLXN@2014-02-12 |  | 0.024% | 1.6% | 1231 |
| WTW@2004-01-02 | WW | -0.023% | -1.6% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2494% | -1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00106 | 168.1% | 0.1775% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1765% | 1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00117 | 134.8% | 0.1583% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1491% | -1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00104 | 124.5% | 0.1294% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 130.4% | -0.1291% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00075 | 171.6% | 0.1282% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00129 | 92.7% | -0.1197% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00098 | 120.1% | -0.1176% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.01 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **75,728**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
