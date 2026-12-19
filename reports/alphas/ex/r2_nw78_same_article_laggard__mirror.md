# r2_nw78_same_article_laggard__mirror

Mirror (variant d): the leader of each event scores -z_lead / 2 (fade the mover), the laggard nothing.

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.29** |
| Sharpe, gross, unsmoothed | -0.56 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.21 / -0.61 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.29 / -0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 44% / -21% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0359 / -0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.77 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 8.8% |
| cost-model cost a year | 3.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.20% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.30 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.56 | -0.46 |
| residual Sharpe after momentum and reversal | 0.21 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.32 |
| rank IC x 100 | 0.01 | 0.13 |
| IC t-stat | 0.04 | 0.86 |
| P&L t-stat, gross, unsmoothed | -1.77 | -1.47 |
| Sharpe, gross, best-net half-life | 0.29 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.29 | **0.21** | -0.08 | 0.15 | 0.04 |
| unsmoothed (h0) | -0.56 | -0.61 | -0.01 | 0.17 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.07 | -0.05 | -0.04 | 0.01 | 0.05 | -0.10 | -0.15 | -0.01 | -0.04 | 0.03 | 0.06 | 0.08 | 0.09 | 0.00 | 0.05 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.51 | -0.56 | -15.81% | 9.72% | 77.1% |
| 2 | -0.77 | -0.06 | -5.61% | 4.89% | 38.8% |
| 5 | -0.46 | 0.12 | -2.44% | 2.85% | 22.6% |
| 10 | -0.21 | 0.28 | -0.87% | 1.78% | 14.2% |
| 20 | -0.10 | 0.29 | -0.35% | 1.11% | 8.8% |
| 40 | -0.15 | 0.18 | -0.45% | 0.74% | 5.9% |
| 60 | -0.18 | 0.12 | -0.52% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.03 | -0.21 | 0.05 | 0.31 | 0.31 | 0.17 | 0.32 | 0.28 | 0.06 | 0.06 | 0.08 | 0.02 | -0.07 | -0.01 | -0.08 | -0.23 | -0.54 | -0.66 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.13 | -0.71 | -1.17 | -1.20 | -2.15 | -0.71 | -1.17 |
| 2013 | 0.22 | 0.62 | 0.03 | 0.35 | -1.45 | 0.62 | 0.03 |
| 2014 | -0.30 | 0.69 | 0.19 | -0.60 | -1.58 | 0.69 | 0.19 |
| 2015 | 0.11 | -0.73 | -1.12 | -1.39 | -2.51 | -0.73 | -1.12 |
| 2016 | 0.50 | -0.29 | -0.74 | -0.77 | -1.51 | -0.29 | -0.74 |
| 2017 | 0.34 | 1.76 | 1.33 | 0.46 | -0.49 | 1.76 | 1.33 |
| 2018 | -0.89 | 0.17 | -0.21 | 0.31 | -1.03 | 0.17 | -0.21 |
| 2019 | -0.44 | 1.26 | 0.83 | -0.67 | -1.99 | 1.26 | 0.83 |
| 2020 | -0.28 | 0.15 | -0.15 | -0.01 | -0.87 | 0.15 | -0.15 |
| 2021 | -0.27 | 0.32 | 0.03 | -1.39 | -2.07 | 0.32 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.29

- Top 1% of name-days: 36% of the gross P&L (44% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.94% against 1.01%).
- Against the market: long side 0.84% a year (Sharpe 0.31), short side 0.20% (Sharpe 0.06; positive = its names lagged the market); long share 81%. Raw: long 8.68%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 1.01% | 0.64 | 0.18 |
| mid | 44% | 0.45% | 0.22 | 0.25 |
| high | -44% | -0.45% | -0.15 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.437% | 43.4% | 2285 |
| AMC@2013-12-18 | AMC | -0.285% | -28.3% | 1491 |
| AAPL@2004-01-02 | AAPL | -0.218% | -21.6% | 2517 |
| OPK@2007-06-13 | OPK | -0.180% | -17.9% | 1321 |
| JCP@2004-01-02 | JCP | 0.176% | 17.5% | 1385 |
| CCw@2015-06-19 | CC | -0.160% | -15.8% | 1385 |
| DLPH@2017-12-05 |  | 0.153% | 15.2% | 482 |
| WLL@2004-01-02 | WLL | -0.143% | -14.2% | 2077 |
| QCOM@2004-01-02 | QCOM | 0.140% | 13.9% | 2517 |
| CRSP@2016-10-19 | CRSP | -0.130% | -12.9% | 967 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.02417 | 95.2% | -2.3019% | -22.8% |  |
| 2021-03-04 | VUZI@2015-01-28 | VUZI | -0.08737 | -22.9% | 2.0010% | 19.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.01273 | -92.8% | -1.1806% | -11.7% | yes |
| 2021-03-08 | VUZI@2015-01-28 | VUZI | -0.08100 | -14.2% | 1.1514% | 11.4% |  |
| 2021-03-11 | VUZI@2015-01-28 | VUZI | -0.05308 | 20.5% | -1.0885% | -10.8% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.01412 | 74.3% | -1.0494% | -10.4% |  |
| 2021-03-09 | VUZI@2015-01-28 | VUZI | -0.06994 | 14.9% | -1.0419% | -10.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01338 | 73.9% | -0.9879% | -9.8% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.01285 | -68.8% | 0.8839% | 8.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00638 | 134.8% | 0.8606% | 8.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.56

- Top 1% of name-days: 83% of the gross P&L (54% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe -0.58 (return a year -5.17% against -5.85%).
- Against the market: long side -1.31% a year (Sharpe -0.20), short side -4.51% (Sharpe -0.49; positive = its names lagged the market); long share 23%. Raw: long 6.67%, short -12.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | 1.19% | 0.28 | 0.23 |
| mid | -35% | 2.04% | 0.39 | 0.25 |
| high | 155% | -9.07% | -1.02 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -1.470% | 25.1% | 2213 |
| AMC@2013-12-18 | AMC | -1.118% | 19.1% | 1419 |
| SGMO@2004-01-02 | SGMO | 0.921% | -15.7% | 1791 |
| UAUA@2006-02-02 | UAL | -0.846% | 14.5% | 2383 |
| URBN@2004-01-02 | URBN | -0.669% | 11.4% | 2383 |
| RIG@2004-01-02 | RIG | 0.562% | -9.6% | 1847 |
| AMZN@2004-01-02 | AMZN | 0.549% | -9.4% | 2383 |
| RIMM@2004-01-02 | BB | -0.543% | 9.3% | 2190 |
| TSLA@2010-06-29 | TSLA | -0.541% | 9.2% | 2383 |
| BA@2004-01-02 | BA | -0.500% | 8.6% | 2383 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.16211 | 73.9% | -11.9723% | 20.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.08184 | 95.2% | -7.7930% | 13.3% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | -0.17823 | -38.4% | 6.8424% | -11.7% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.12826 | 53.0% | 6.7952% | -11.6% |  |
| 2012-08-21 | URBN@2004-01-02 | URBN | -0.36734 | 18.2% | -6.6939% | 11.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.07345 | -60.0% | 4.4072% | -7.5% |  |
| 2012-09-24 | QSC@2004-01-02 | QCOR | 0.11398 | -36.7% | -4.1802% | 7.2% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.08010 | -51.9% | 4.1531% | -7.1% |  |
| 2014-09-18 | VHC@2007-12-26 | VHC | 0.13294 | -29.5% | -3.9253% | 6.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.05876 | -55.0% | -3.2318% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.22 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **86,319**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
