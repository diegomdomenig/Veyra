# r2_pm6_id_mom_term__sign_w378

Up/down-day balance of the industry-relative intraday return, 18-1.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -140% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0086 |
| IC information ratio, annualised | 2.17 |
| IC t-stat (Newey-West, 10 lags) | 6.80 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0086 / 6.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.53 | 0.22 |
| residual Sharpe after momentum and reversal | 0.51 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.38 |
| rank IC x 100 | 0.86 | 1.09 |
| IC t-stat | 6.80 | 6.06 |
| P&L t-stat, gross, unsmoothed | 1.63 | 0.65 |
| Sharpe, gross, best-net half-life | 0.59 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.70 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.51** | 0.42 | -0.03 | 0.54 |
| unsmoothed (h0) | 0.53 | 0.41 | 0.51 | -0.01 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | -0.01 | 0.10 | -0.04 | -0.15 | 0.68 | 0.06 | 0.57 | 0.12 | -0.36 | -0.37 | -0.17 | -0.29 | 0.28 | 0.70 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.53 | 0.30% | 0.93% | 7.4% |
| 2 | 0.28 | 0.54 | 0.79% | 0.48% | 3.8% |
| 5 | 0.33 | 0.55 | 0.92% | 0.37% | 2.9% |
| 10 | 0.34 | 0.55 | 0.94% | 0.32% | 2.5% |
| 20 | 0.34 | 0.54 | 0.94% | 0.29% | 2.3% |
| 40 | 0.36 | 0.56 | 0.96% | 0.27% | 2.2% |
| 60 | 0.39 | 0.59 | 1.01% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.86 | 0.86 | 0.87 | 0.87 | 0.87 | 0.86 | 0.88 | 0.89 | 0.88 | 0.87 | 0.88 | 0.87 | 0.87 | 0.87 | 0.87 | 0.87 | 0.87 | 0.87 | 0.87 | 0.85 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.85 | 1.20 | 0.94 | 1.04 | 0.51 | 1.20 | 0.94 |
| 2013 | 0.59 | 0.94 | 0.68 | 0.74 | 0.12 | 0.94 | 0.68 |
| 2014 | 0.73 | 1.10 | 0.76 | 1.27 | 0.48 | 1.10 | 0.76 |
| 2015 | 1.38 | 1.82 | 1.59 | 1.69 | 1.26 | 1.82 | 1.59 |
| 2016 | 0.14 | -1.04 | -1.23 | -0.93 | -1.38 | -1.04 | -1.23 |
| 2017 | 0.93 | 1.40 | 1.13 | 1.23 | 0.66 | 1.40 | 1.13 |
| 2018 | 1.33 | 2.03 | 1.81 | 1.98 | 1.52 | 2.03 | 1.81 |
| 2019 | 0.46 | -0.90 | -1.07 | -0.70 | -1.06 | -0.90 | -1.07 |
| 2020 | 1.16 | 0.96 | 0.81 | 0.33 | 0.05 | 0.96 | 0.81 |
| 2021 | 1.06 | 0.01 | -0.15 | 0.15 | -0.20 | 0.01 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: -140% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.75% against 1.53%).
- Against the market: long side 0.81% a year (Sharpe 0.56), short side 0.71% (Sharpe 0.51; positive = its names lagged the market); long share 53%. Raw: long 8.68%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.65% | 0.63 | 0.33 |
| mid | 45% | 0.68% | 0.52 | 0.34 |
| high | 13% | 0.20% | 0.16 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.061% | -4.0% | 985 |
| ITMN@2004-01-02 |  | -0.046% | -3.0% | 691 |
| CLVS@2011-11-16 | CLVS | 0.041% | 2.6% | 1913 |
| ENPH@2012-03-30 | ENPH | 0.040% | 2.6% | 989 |
| AMC@2013-12-18 | AMC | -0.038% | -2.5% | 1491 |
| IMMU@2004-01-02 |  | 0.037% | 2.4% | 926 |
| GME@2004-01-02 | GME | -0.036% | -2.4% | 2285 |
| MPWR@2004-11-19 | MPWR | 0.036% | 2.3% | 2517 |
| APPY@2007-08-28 | RIOT | -0.035% | -2.3% | 439 |
| CVNA@2017-04-28 | CVNA | 0.034% | 2.2% | 871 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00205 | 145.0% | 0.2969% | 1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00164 | 170.8% | -0.2805% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00100 | 230.9% | -0.2310% | -1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00209 | 95.2% | -0.1986% | -1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00092 | 199.7% | -0.1839% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00088 | 193.5% | -0.1696% | -1.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00144 | 109.7% | -0.1575% | -1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00113 | 108.0% | 0.1221% | 0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00095 | 124.5% | 0.1186% | 0.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00121 | 92.5% | -0.1115% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: -150% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.67% against 1.48%).
- Against the market: long side 0.65% a year (Sharpe 0.44), short side 0.82% (Sharpe 0.54; positive = its names lagged the market); long share 44%. Raw: long 8.52%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.61% | 0.57 | 0.33 |
| mid | 46% | 0.68% | 0.50 | 0.34 |
| high | 13% | 0.20% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.047% | -3.2% | 985 |
| ENPH@2012-03-30 | ENPH | 0.044% | 3.0% | 989 |
| GME@2004-01-02 | GME | -0.038% | -2.6% | 2285 |
| AMC@2013-12-18 | AMC | -0.038% | -2.5% | 1491 |
| CTRN@2005-05-18 | CTRN | 0.037% | 2.5% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.036% | 2.4% | 1913 |
| RGEN@2004-01-02 | RGEN | 0.034% | 2.3% | 1911 |
| MPWR@2004-11-19 | MPWR | 0.032% | 2.1% | 2517 |
| CREE@2004-01-02 | WOLF | 0.030% | 2.0% | 2517 |
| TEAM@2015-12-10 | TEAM | 0.029% | 2.0% | 1218 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00184 | 145.0% | 0.2670% | 1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00088 | 230.9% | -0.2032% | -1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00200 | 95.2% | -0.1901% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00106 | 170.8% | -0.1806% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00089 | 199.7% | -0.1787% | -1.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00135 | 109.7% | -0.1476% | -1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00134 | 97.6% | -0.1310% | -0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00104 | 124.5% | 0.1301% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00082 | 146.0% | -0.1194% | -0.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00141 | 83.0% | -0.1169% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | 0.86 | 1.05 |

## Trials

Trials in this window, every evaluation counted: **5,924**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
