# r2_pa7_resid_on_id_split__tri_on

The overnight leg alone at the kernel horizon: the 60-session kernel of the overnight residual (follow).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.01 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.09 / -0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 280% / 14% / -205% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.80 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.94 |
| Sharpe, net, traded one session later | -0.88 |
| Sharpe, net of the cost model ($100M) | -1.78 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 6.5% |
| cost-model cost a year | 2.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / 0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | 0.01 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | -0.43 | -0.28 |
| residual Sharpe after momentum and reversal | 0.01 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | -0.01 |
| rank IC x 100 | -0.05 | -0.03 |
| IC t-stat | -0.80 | -0.50 |
| P&L t-stat, gross, unsmoothed | -1.48 | -1.01 |
| Sharpe, gross, best-net half-life | -0.10 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 | -0.76 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.07 | **0.01** | 0.03 | -0.05 | 0.04 |
| unsmoothed (h0) | -0.43 | -0.19 | -0.02 | -0.09 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.14 | 0.01 | 0.00 | -0.05 | -0.09 | 0.11 | 0.11 | 0.02 | 0.17 | -0.06 | -0.11 | -0.05 | -0.07 | 0.02 | 0.08 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.11 | -0.43 | -3.64% | 2.89% | 22.9% |
| 2 | -1.96 | -0.38 | -2.22% | 1.54% | 12.2% |
| 5 | -1.56 | -0.27 | -1.76% | 1.21% | 9.6% |
| 10 | -1.31 | -0.17 | -1.50% | 1.06% | 8.4% |
| 20 | -1.13 | -0.11 | -1.33% | 0.94% | 7.5% |
| 40 | -0.94 | -0.07 | -1.20% | 0.86% | 6.8% |
| 60 | -0.88 | -0.10 | -1.20% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.00 | -0.01 | 0.01 | 0.06 | 0.07 | 0.07 | 0.08 | 0.10 | 0.13 | 0.13 | 0.14 | 0.15 | 0.17 | 0.15 | 0.13 | 0.11 | 0.12 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.34 | 0.03 | -1.12 | -1.71 | -5.10 | 0.07 | -0.98 |
| 2013 | -0.33 | 2.21 | 0.94 | -0.71 | -4.38 | 2.29 | 1.18 |
| 2014 | -0.33 | -0.38 | -1.35 | -2.08 | -5.79 | -0.50 | -1.32 |
| 2015 | 0.03 | 1.34 | 0.29 | 0.13 | -2.84 | 0.98 | 0.04 |
| 2016 | -0.15 | 0.51 | -0.43 | -1.67 | -4.68 | 0.74 | -0.12 |
| 2017 | 0.28 | -0.38 | -1.28 | 1.00 | -2.06 | -0.18 | -0.97 |
| 2018 | 0.09 | 0.15 | -0.79 | -1.03 | -4.21 | -0.07 | -0.91 |
| 2019 | 0.50 | -0.57 | -1.42 | 1.81 | -0.68 | -0.93 | -1.71 |
| 2020 | -0.05 | -0.94 | -1.58 | -0.66 | -2.32 | -0.88 | -1.47 |
| 2021 | -0.18 | -0.95 | -1.65 | -0.41 | -3.00 | -0.85 | -1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.07

- Top 1% of name-days: 280% of the gross P&L (14% of the absolute contributions); top 10 names: -205%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.11% against -0.09%).
- Against the market: long side -0.11% a year (Sharpe -0.14), short side 0.04% (Sharpe 0.05; positive = its names lagged the market); long share 151%. Raw: long 7.75%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -303% | 0.26% | 0.32 | 0.35 |
| mid | 331% | -0.29% | -0.36 | 0.33 |
| high | 72% | -0.06% | -0.08 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.063% | -72.9% | 2221 |
| PBYI@2012-10-19 | PBYI | -0.038% | 43.9% | 1902 |
| FOLD@2007-05-31 | FOLD | -0.030% | 34.8% | 1714 |
| SSRI@2004-01-02 | SSRM | 0.027% | -31.4% | 2322 |
| CLB@2004-01-02 | CLB | 0.026% | -30.7% | 2517 |
| ASF@2004-01-02 | NSP | 0.026% | -30.4% | 2517 |
| VTIQ@2018-06-11 | NKLA | 0.026% | -29.7% | 175 |
| IRTC@2016-10-20 | IRTC | 0.025% | -29.6% | 999 |
| PTLA@2013-05-22 |  | 0.025% | -29.6% | 1377 |
| MUR@2004-01-02 | MUR | 0.025% | -29.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00153 | 295.4% | -0.4518% | 52.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00171 | 172.2% | 0.2952% | -34.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00204 | 103.9% | 0.2125% | -24.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00102 | 193.5% | 0.1983% | -23.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00092 | 170.8% | 0.1573% | -18.3% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | 0.00290 | -53.9% | -0.1561% | 18.2% |  |
| 2017-06-05 | LOXO@2014-08-01 | LOXO | 0.00325 | 43.2% | 0.1403% | -16.3% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00280 | 47.8% | -0.1337% | 15.6% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | 0.00255 | 50.8% | 0.1297% | -15.1% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00181 | -68.8% | -0.1246% | 14.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.43

- Top 1% of name-days: 27% of the gross P&L (11% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe -0.54 (return a year -0.61% against -0.50%).
- Against the market: long side -0.19% a year (Sharpe -0.28), short side -0.32% (Sharpe -0.48; positive = its names lagged the market); long share 37%. Raw: long 7.69%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | -0.13% | -0.17 | 0.34 |
| mid | 26% | -0.13% | -0.16 | 0.33 |
| high | 47% | -0.24% | -0.35 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.034% | -6.8% | 2254 |
| LL@2007-11-09 | LL | -0.033% | 6.6% | 2075 |
| WATT@2014-03-28 | WATT | 0.031% | -6.1% | 620 |
| MTSI@2012-03-15 | MTSI | -0.028% | 5.6% | 1671 |
| RDC@2004-01-02 |  | 0.028% | -5.6% | 1832 |
| TSRO@2012-06-28 | TSRO | -0.028% | 5.5% | 1315 |
| AMHC@2004-01-02 | TVTY | 0.027% | -5.3% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.025% | -4.9% | 1545 |
| WPXw@2011-12-12 | WPX | 0.024% | -4.8% | 1756 |
| PETS@2004-01-23 | PETS | -0.024% | 4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00100 | 193.5% | 0.1940% | -3.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00126 | 146.0% | 0.1833% | -3.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00073 | 230.9% | 0.1675% | -3.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00094 | 171.6% | -0.1610% | 3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00091 | 168.1% | 0.1538% | -3.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00105 | 120.1% | -0.1260% | 2.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00095 | 130.0% | 0.1239% | -2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00081 | 151.2% | -0.1219% | 2.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00104 | 112.4% | 0.1164% | -2.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00113 | 96.0% | 0.1082% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.05 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **21,590**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
