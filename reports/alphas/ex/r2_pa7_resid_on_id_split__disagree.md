# r2_pa7_resid_on_id_split__disagree

The intraday leg alone (5 sessions) only where the two 5-session sums have opposite signs (gated).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.14** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.85 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.13 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 13% / 8% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.07 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 10.9% |
| cost-model cost a year | 3.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.57% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.96 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.96 | 0.93 |
| residual Sharpe after momentum and reversal | 0.85 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.96 |
| rank IC x 100 | -0.00 | 0.01 |
| IC t-stat | -0.07 | 0.12 |
| P&L t-stat, gross, unsmoothed | 2.20 | 2.10 |
| Sharpe, gross, best-net half-life | 0.85 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.41 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.14 | **0.85** | -0.02 | 0.34 | 0.44 |
| unsmoothed (h0) | 0.96 | 0.55 | 0.01 | 0.47 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.30 | 0.02 | -0.15 | 0.10 | 0.25 | -0.23 | -0.50 | -0.06 | -0.19 | 0.13 | 0.22 | 0.17 | 0.16 | -0.01 | 0.41 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.63 | 0.96 | -8.52% | 10.52% | 83.5% |
| 2 | -1.35 | 1.12 | -2.69% | 4.68% | 37.2% |
| 5 | -0.54 | 1.14 | -1.03% | 2.94% | 23.3% |
| 10 | -0.16 | 1.07 | -0.29% | 2.01% | 16.0% |
| 20 | -0.05 | 0.85 | -0.10% | 1.37% | 10.9% |
| 40 | -0.16 | 0.51 | -0.29% | 0.96% | 7.6% |
| 60 | -0.28 | 0.30 | -0.50% | 0.79% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.05 | 0.09 | 0.06 | 0.00 | -0.01 | 0.02 | 0.06 | 0.06 | 0.08 | 0.11 | 0.08 | 0.11 | 0.11 | 0.02 | 0.09 | -0.03 | -0.06 | -0.04 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 1.00 | -1.61 | 1.12 | -6.84 | 2.05 | 0.85 |
| 2013 | 0.02 | 3.12 | -0.28 | 2.58 | -6.91 | 2.58 | 0.90 |
| 2014 | 0.05 | 1.00 | -1.24 | 0.44 | -6.10 | -0.36 | -1.50 |
| 2015 | -0.08 | 0.38 | -2.00 | 0.09 | -6.69 | -0.98 | -2.10 |
| 2016 | -0.26 | 0.74 | -1.53 | 0.17 | -6.26 | 0.93 | -0.21 |
| 2017 | 0.55 | 2.27 | -0.25 | 4.35 | -3.65 | 1.39 | 0.14 |
| 2018 | -0.08 | -1.55 | -3.99 | 0.00 | -6.97 | -2.33 | -3.40 |
| 2019 | -0.38 | 0.51 | -1.81 | -1.66 | -8.58 | 0.58 | -0.53 |
| 2020 | -0.04 | 1.48 | 0.70 | 1.88 | -0.13 | 1.56 | 1.10 |
| 2021 | 0.17 | 3.11 | 1.62 | 1.34 | -3.03 | 3.09 | 2.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.14

- Top 1% of name-days: 59% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 2.06% against 2.16%).
- Against the market: long side 1.44% a year (Sharpe 1.36), short side 0.72% (Sharpe 0.69; positive = its names lagged the market); long share 67%. Raw: long 9.32%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.62% | 0.60 | 0.34 |
| mid | 42% | 0.90% | 0.99 | 0.33 |
| high | 30% | 0.64% | 0.77 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.050% | 2.3% | 2199 |
| ZGNX@2010-11-23 | ZGNX | 0.042% | 1.9% | 1532 |
| TGI@2004-01-02 | TGI | 0.041% | 1.9% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.032% | 1.5% | 1551 |
| MGNX@2013-10-10 | MGNX | 0.031% | 1.4% | 1699 |
| BTE@2006-03-27 | BTE | -0.031% | -1.4% | 943 |
| ONCE@2015-01-30 |  | -0.030% | -1.4% | 941 |
| INSM@2004-01-02 | INSM | 0.029% | 1.4% | 1994 |
| UNFI@2004-01-02 | UNFI | -0.029% | -1.4% | 2517 |
| MTW@2004-01-02 | MTW | 0.029% | 1.3% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00167 | 172.2% | 0.2884% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00146 | 170.8% | 0.2485% | 1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00196 | 120.1% | -0.2349% | -1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00157 | 146.0% | 0.2297% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00164 | 130.0% | 0.2137% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00107 | 145.0% | 0.1545% | 0.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00180 | -85.4% | 0.1539% | 0.7% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1476% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00150 | 95.1% | -0.1424% | -0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00122 | 109.7% | 0.1337% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.96

- Top 1% of name-days: 75% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.16% against 2.25%).
- Against the market: long side 1.35% a year (Sharpe 0.99), short side 0.91% (Sharpe 0.70; positive = its names lagged the market); long share 60%. Raw: long 9.23%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.83% | 0.64 | 0.34 |
| mid | 43% | 0.97% | 0.84 | 0.33 |
| high | 20% | 0.45% | 0.47 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.049% | 2.2% | 1324 |
| UNFI@2004-01-02 | UNFI | -0.043% | -1.9% | 1314 |
| WATT@2014-03-28 | WATT | 0.038% | 1.7% | 334 |
| CWEI@2004-01-02 | CWEI | -0.036% | -1.6% | 724 |
| ITCI@2014-01-31 | ITCI | 0.036% | 1.6% | 809 |
| AMBA@2012-10-10 | AMBA | -0.034% | -1.5% | 1075 |
| MOH@2004-01-02 | MOH | 0.034% | 1.5% | 1307 |
| MGNX@2013-10-10 | MGNX | 0.034% | 1.5% | 868 |
| ONCE@2015-01-30 |  | -0.033% | -1.5% | 479 |
| SLW@2005-07-06 | WPM | -0.033% | -1.5% | 1354 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00153 | 193.5% | 0.2953% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00160 | 170.8% | 0.2731% | 1.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00232 | 109.7% | 0.2545% | 1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00196 | 120.1% | -0.2357% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00156 | 146.0% | 0.2280% | 1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00130 | 168.1% | 0.2190% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 230.9% | 0.2181% | 1.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00252 | -85.4% | 0.2152% | 1.0% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00208 | 95.1% | -0.1977% | -0.9% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00212 | -82.8% | -0.1752% | -0.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.08 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **21,856**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
