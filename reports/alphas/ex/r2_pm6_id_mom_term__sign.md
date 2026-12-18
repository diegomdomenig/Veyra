# r2_pm6_id_mom_term__sign

Share of up minus down industry-relative intraday days, 12-1.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.53 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.66 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -123% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0087 |
| IC information ratio, annualised | 2.08 |
| IC t-stat (Newey-West, 10 lags) | 6.80 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0087 / 6.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.12% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.97% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | 0.20 |
| residual Sharpe after momentum and reversal | 0.53 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.38 |
| rank IC x 100 | 0.87 | 1.05 |
| IC t-stat | 6.80 | 5.86 |
| P&L t-stat, gross, unsmoothed | 1.65 | 0.60 |
| Sharpe, gross, best-net half-life | 0.59 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.53** | 0.52 | -0.02 | 0.69 |
| unsmoothed (h0) | 0.51 | 0.40 | 0.59 | -0.01 | 0.80 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.15 | 0.01 | 0.06 | -0.03 | -0.13 | 0.78 | 0.03 | 0.48 | 0.15 | -0.35 | -0.37 | -0.17 | -0.27 | 0.27 | 0.73 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.51 | 0.10% | 1.15% | 9.1% |
| 2 | 0.25 | 0.52 | 0.74% | 0.56% | 4.4% |
| 5 | 0.32 | 0.55 | 0.94% | 0.42% | 3.3% |
| 10 | 0.35 | 0.56 | 1.02% | 0.35% | 2.8% |
| 20 | 0.36 | 0.56 | 1.05% | 0.31% | 2.5% |
| 40 | 0.38 | 0.57 | 1.07% | 0.29% | 2.3% |
| 60 | 0.40 | 0.59 | 1.12% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.87 | 0.87 | 0.87 | 0.87 | 0.88 | 0.88 | 0.89 | 0.90 | 0.89 | 0.88 | 0.89 | 0.88 | 0.88 | 0.88 | 0.87 | 0.87 | 0.88 | 0.88 | 0.88 | 0.87 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.88 | 1.61 | 1.36 | 1.19 | 0.60 | 1.61 | 1.36 |
| 2013 | 0.60 | 1.02 | 0.74 | 0.77 | -0.02 | 1.02 | 0.74 |
| 2014 | 0.80 | 0.91 | 0.57 | 1.23 | 0.32 | 0.91 | 0.57 |
| 2015 | 1.61 | 1.62 | 1.44 | 1.70 | 1.27 | 1.62 | 1.44 |
| 2016 | 0.27 | -0.81 | -1.00 | -0.43 | -1.02 | -0.81 | -1.00 |
| 2017 | 0.89 | 1.15 | 0.90 | 1.09 | 0.48 | 1.15 | 0.90 |
| 2018 | 1.31 | 1.80 | 1.59 | 1.59 | 1.08 | 1.80 | 1.59 |
| 2019 | 0.41 | -0.81 | -0.97 | -0.64 | -1.06 | -0.81 | -0.97 |
| 2020 | 0.95 | 0.61 | 0.46 | -0.12 | -0.40 | 0.61 | 0.46 |
| 2021 | 1.01 | 0.23 | 0.07 | 0.17 | -0.26 | 0.23 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: -123% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.85% against 1.65%).
- Against the market: long side 0.68% a year (Sharpe 0.44), short side 0.97% (Sharpe 0.65; positive = its names lagged the market); long share 41%. Raw: long 8.55%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.67% | 0.63 | 0.33 |
| mid | 44% | 0.73% | 0.53 | 0.34 |
| high | 16% | 0.26% | 0.20 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.054% | -3.2% | 985 |
| AMC@2013-12-18 | AMC | -0.040% | -2.4% | 1491 |
| ENPH@2012-03-30 | ENPH | 0.038% | 2.3% | 989 |
| CLVS@2011-11-16 | CLVS | 0.036% | 2.2% | 1913 |
| GME@2004-01-02 | GME | -0.035% | -2.1% | 2285 |
| CTRN@2005-05-18 | CTRN | 0.034% | 2.1% | 2517 |
| RGEN@2004-01-02 | RGEN | 0.034% | 2.0% | 1911 |
| CVNA@2017-04-28 | CVNA | 0.032% | 1.9% | 903 |
| MPWR@2004-11-19 | MPWR | 0.030% | 1.8% | 2517 |
| ITMN@2004-01-02 |  | -0.029% | -1.8% | 691 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00152 | 145.0% | 0.2207% | 1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00200 | 95.2% | -0.1901% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 230.9% | -0.1779% | -1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00059 | 295.4% | -0.1744% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00083 | 199.7% | -0.1668% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00098 | 170.8% | -0.1665% | -1.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00178 | 85.8% | -0.1529% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00098 | 146.0% | -0.1437% | -0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00129 | 109.7% | -0.1418% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00068 | 193.5% | -0.1325% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: -139% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.64% against 1.50%).
- Against the market: long side 0.51% a year (Sharpe 0.33), short side 0.98% (Sharpe 0.62; positive = its names lagged the market); long share 34%. Raw: long 8.38%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.54% | 0.50 | 0.33 |
| mid | 55% | 0.82% | 0.61 | 0.34 |
| high | 9% | 0.14% | 0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.041% | -2.7% | 985 |
| ENPH@2012-03-30 | ENPH | 0.038% | 2.5% | 989 |
| CLVS@2011-11-16 | CLVS | 0.034% | 2.3% | 1913 |
| CTRN@2005-05-18 | CTRN | 0.034% | 2.3% | 2517 |
| AMC@2013-12-18 | AMC | -0.032% | -2.1% | 1491 |
| GME@2004-01-02 | GME | -0.031% | -2.1% | 2285 |
| RGEN@2004-01-02 | RGEN | 0.030% | 2.0% | 1911 |
| UNFI@2004-01-02 | UNFI | 0.028% | 1.9% | 2517 |
| SDRL@2010-04-15 | SDRL | 0.026% | 1.7% | 1151 |
| BLUE@2013-06-19 | BLUE | 0.026% | 1.7% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00073 | 295.4% | -0.2152% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00123 | 146.0% | -0.1796% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00068 | 230.9% | -0.1571% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00086 | 171.6% | -0.1475% | -1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00071 | 199.7% | -0.1416% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00095 | 145.0% | 0.1382% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00144 | 95.2% | -0.1371% | -0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00140 | 97.6% | -0.1366% | -0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00120 | 109.7% | -0.1317% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00138 | 85.8% | -0.1185% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.97 | 0.99 |

## Trials

Trials in this window, every evaluation counted: **4,720**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
