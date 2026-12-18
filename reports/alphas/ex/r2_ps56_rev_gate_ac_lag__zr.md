# r2_ps56_rev_gate_ac_lag__zr

PS56 main with rho measured on clip(x/sigma, +-3): robust to single jumps.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.40 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.32 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 13% / 13% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.99 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.66 |
| Sharpe, net, traded one session later | -1.80 |
| Sharpe, net of the cost model ($100M) | -4.92 |
| annual return, net of 5 bps | -2.64% |
| daily turnover | 18.8% |
| cost-model cost a year | 7.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / -0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.20 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | 0.20 |
| residual Sharpe after momentum and reversal | 0.40 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.21 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 0.99 | 0.94 |
| P&L t-stat, gross, unsmoothed | 0.66 | 0.60 |
| Sharpe, gross, best-net half-life | -0.01 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.78 | -1.71 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.32 | **0.40** | -0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.24 | 0.33 | -0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | -0.07 | 0.03 | 0.04 | -0.00 | -0.27 | -0.02 | -0.05 | -0.06 | 0.09 | 0.06 | 0.03 | 0.03 | -0.03 | 0.09 | -1.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -13.96 | 0.24 | -15.83% | 15.85% | 125.8% |
| 2 | -7.66 | 0.32 | -10.21% | 10.39% | 82.5% |
| 5 | -5.46 | 0.13 | -7.26% | 7.19% | 57.0% |
| 10 | -4.11 | 0.08 | -5.39% | 5.25% | 41.6% |
| 20 | -3.03 | 0.01 | -4.03% | 3.80% | 30.1% |
| 40 | -2.21 | -0.05 | -3.10% | 2.78% | 22.1% |
| 60 | -1.78 | -0.01 | -2.64% | 2.37% | 18.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.10 | 0.05 | -0.04 | -0.17 | -0.06 | -0.03 | -0.01 | -0.05 | -0.05 | -0.01 | 0.06 | 0.05 | -0.02 | -0.08 | 0.00 | -0.12 | 0.06 | 0.06 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 3.06 | -7.93 | 1.66 | -17.83 | 1.80 | 0.22 |
| 2013 | 0.26 | 0.63 | -10.77 | 1.29 | -19.05 | 0.98 | -1.24 |
| 2014 | 0.06 | 0.18 | -10.22 | -0.39 | -18.55 | 0.22 | -1.50 |
| 2015 | -0.26 | -0.25 | -9.81 | -0.46 | -16.22 | -0.27 | -2.42 |
| 2016 | 0.18 | 0.43 | -8.44 | 1.42 | -14.28 | -0.14 | -2.40 |
| 2017 | -0.26 | -2.37 | -13.01 | -1.44 | -19.25 | -1.59 | -3.50 |
| 2018 | 0.20 | 0.96 | -9.51 | 1.44 | -15.69 | -1.00 | -3.26 |
| 2019 | -0.08 | -0.06 | -9.54 | 0.31 | -16.80 | -0.87 | -2.72 |
| 2020 | 0.30 | 0.57 | -3.95 | -0.08 | -8.04 | -0.74 | -2.12 |
| 2021 | -0.11 | 0.25 | -5.61 | -0.34 | -11.77 | 0.98 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.32

- Top 1% of name-days: 8% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.42% against 0.43%).
- Against the market: long side 0.29% a year (Sharpe 0.38), short side 0.15% (Sharpe 0.18; positive = its names lagged the market); long share 66%. Raw: long 8.16%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | 0.50% | 0.64 | 0.34 |
| mid | -37% | -0.16% | -0.20 | 0.33 |
| high | 20% | 0.09% | 0.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.037% | -8.6% | 1742 |
| VSTO@2015-02-10 | VSTO | 0.034% | 7.9% | 1491 |
| GCO@2004-01-02 | GCO | 0.032% | 7.6% | 2517 |
| AIMT@2015-08-06 |  | -0.031% | -7.4% | 937 |
| NLNK@2011-11-11 | NLNK | 0.030% | 7.0% | 1049 |
| GME@2004-01-02 | GME | 0.030% | 6.9% | 2285 |
| SPR@2006-11-21 | SPR | -0.029% | -6.9% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.029% | 6.8% | 1740 |
| NVAX@2004-01-02 | NVAX | -0.029% | -6.8% | 985 |
| INSP@2004-01-02 | BCOR | 0.029% | 6.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00194 | 134.8% | 0.2620% | 6.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00145 | 171.6% | -0.2487% | -5.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00115 | 199.7% | 0.2297% | 5.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00075 | 281.1% | 0.2100% | 4.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00186 | 92.7% | 0.1728% | 4.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00248 | 67.9% | 0.1680% | 3.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00107 | 145.0% | 0.1544% | 3.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00180 | 84.4% | -0.1518% | -3.6% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00204 | -64.9% | 0.1322% | 3.1% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00179 | 72.0% | -0.1286% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -37% of the gross P&L (11% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.27% against 0.27%).
- Against the market: long side -0.04% a year (Sharpe -0.06), short side 0.31% (Sharpe 0.47; positive = its names lagged the market); long share -15%. Raw: long 7.84%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 121% | 0.33% | 0.49 | 0.34 |
| mid | -63% | -0.17% | -0.25 | 0.33 |
| high | 42% | 0.11% | 0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.034% | 12.6% | 2285 |
| MGNX@2013-10-10 | MGNX | -0.033% | -12.2% | 1742 |
| CRS@2004-01-02 | CRS | -0.028% | -10.4% | 2517 |
| LCI@2004-01-02 | LCI | 0.027% | 9.9% | 1639 |
| ABX@2004-01-02 | GOLD | -0.024% | -8.8% | 2517 |
| SKYW@2004-01-02 | SKYW | -0.023% | -8.6% | 2517 |
| TRGP@2010-12-07 | TRGP | -0.023% | -8.6% | 2517 |
| VRX@2004-01-02 | BHC | 0.023% | 8.5% | 2517 |
| SYNA@2004-01-02 | SYNA | 0.023% | 8.5% | 2517 |
| IRBT@2005-11-09 | IRBT | -0.023% | -8.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00104 | 193.5% | -0.2012% | -7.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00069 | 281.1% | 0.1952% | 7.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00070 | 230.9% | -0.1616% | -6.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00091 | 171.6% | -0.1554% | -5.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00083 | 172.2% | 0.1434% | 5.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1411% | 5.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00141 | 92.7% | 0.1309% | 4.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00093 | 134.8% | 0.1250% | 4.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00169 | 67.9% | 0.1147% | 4.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00087 | 130.0% | -0.1125% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.06 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **66,145**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
