# r2_ow23_forced_vs_chosen_selling__mf

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers only (ADV; Coval-Stafford's sample).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.53 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.47 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 21% / 1% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.59% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.54 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.54 |
| residual Sharpe after momentum and reversal | 0.53 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.54 |
| rank IC x 100 | 0.04 | 0.08 |
| IC t-stat | 0.54 | 1.12 |
| P&L t-stat, gross, unsmoothed | 1.68 | 1.79 |
| Sharpe, gross, best-net half-life | 0.51 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.13 |
| best-net half-life | 20 | 60 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.51 | **0.53** | -0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.51 | 0.51 | -0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | -0.13 | -0.03 | 0.05 | -0.05 | -0.02 | 0.06 | -0.11 | 0.06 | 0.08 | 0.05 | 0.08 | 0.07 | -0.08 | 0.04 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.51 | -0.19% | 0.88% | 7.0% |
| 2 | -0.00 | 0.49 | -0.00% | 0.65% | 5.1% |
| 5 | 0.05 | 0.49 | 0.08% | 0.56% | 4.4% |
| 10 | 0.09 | 0.51 | 0.15% | 0.49% | 3.9% |
| 20 | 0.10 | 0.51 | 0.16% | 0.43% | 3.4% |
| 40 | 0.05 | 0.45 | 0.09% | 0.37% | 2.9% |
| 60 | 0.06 | 0.45 | 0.09% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | 0.01 | -0.01 | 0.05 | 0.05 | 0.05 | 0.06 | 0.06 | 0.05 | 0.06 | 0.08 | 0.09 | 0.09 | 0.11 | 0.10 | 0.10 | 0.08 | 0.09 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.06 | -0.58 | 0.11 | -0.65 | 0.09 | -0.40 |
| 2013 | 0.20 | 1.12 | 0.63 | 0.83 | 0.04 | 1.27 | 0.80 |
| 2014 | 0.11 | 0.96 | 0.36 | 0.80 | -0.09 | 0.89 | 0.34 |
| 2015 | -0.44 | 0.38 | -0.10 | -0.26 | -0.96 | 0.51 | 0.04 |
| 2016 | 0.35 | -0.22 | -0.72 | 0.91 | 0.20 | -0.55 | -1.02 |
| 2017 | 0.42 | 1.60 | 1.15 | 1.41 | 0.78 | 1.68 | 1.23 |
| 2018 | -0.05 | -0.33 | -0.77 | 0.54 | -0.11 | -0.57 | -0.99 |
| 2019 | -0.03 | 1.04 | 0.65 | 1.16 | 0.59 | 0.96 | 0.56 |
| 2020 | 0.42 | -0.68 | -1.07 | -1.37 | -1.89 | -0.41 | -0.79 |
| 2021 | -0.52 | 1.40 | 1.11 | 1.39 | 0.98 | 1.29 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.51

- Top 1% of name-days: 50% of the gross P&L (21% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.78% against 0.89%).
- Against the market: long side 0.15% a year (Sharpe 0.12), short side 0.73% (Sharpe 0.51; positive = its names lagged the market); long share 17%. Raw: long 8.02%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 0.78% | 0.61 | 0.33 |
| mid | 6% | 0.05% | 0.04 | 0.36 |
| high | 7% | 0.06% | 0.07 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.067% | 7.5% | 1595 |
| GPAC@2015-10-29 | PRPL | 0.058% | 6.5% | 442 |
| CCXI@2012-02-08 | CCXI | -0.055% | -6.1% | 483 |
| TWP@2004-01-02 | TREX | -0.052% | -5.8% | 2517 |
| ABX@2004-01-02 | GOLD | -0.051% | -5.7% | 2517 |
| SUM@2015-03-12 | SUM | -0.051% | -5.7% | 1471 |
| QLYS@2012-09-28 | QLYS | -0.050% | -5.6% | 1762 |
| MGNX@2013-10-10 | MGNX | 0.049% | 5.5% | 1742 |
| REXX@2007-07-25 | REXX | 0.048% | 5.4% | 839 |
| CWEI@2004-01-02 |  | 0.047% | 5.3% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00378 | 193.5% | 0.7305% | 8.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00184 | 230.9% | 0.4241% | 4.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00347 | 96.0% | -0.3335% | -3.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00209 | 145.0% | 0.3036% | 3.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00301 | 95.9% | -0.2890% | -3.2% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00409 | 68.1% | -0.2783% | -3.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00303 | 83.4% | -0.2526% | -2.8% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00351 | 71.6% | 0.2511% | 2.8% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00365 | -68.8% | -0.2510% | -2.8% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00406 | -61.8% | 0.2509% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 55% of the gross P&L (22% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.85% against 0.95%).
- Against the market: long side 0.04% a year (Sharpe 0.03), short side 0.89% (Sharpe 0.61; positive = its names lagged the market); long share 5%. Raw: long 7.91%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 0.75% | 0.57 | 0.33 |
| mid | 20% | 0.19% | 0.13 | 0.36 |
| high | 0% | 0.00% | 0.00 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | -0.084% | -8.8% | 1913 |
| ITCI@2014-01-31 | ITCI | 0.081% | 8.5% | 1595 |
| AIMT@2015-08-06 |  | -0.067% | -7.0% | 945 |
| HOME@2016-08-04 |  | -0.059% | -6.2% | 670 |
| AM@2014-11-05 | AM | -0.057% | -6.0% | 589 |
| CCXI@2012-02-08 | CCXI | -0.056% | -5.9% | 483 |
| QLYS@2012-09-28 | QLYS | -0.054% | -5.7% | 1762 |
| NTLA@2016-05-06 | NTLA | -0.052% | -5.5% | 1048 |
| PRTY@2015-04-16 | PRTY | 0.052% | 5.5% | 776 |
| LXU@2004-01-02 | LXU | 0.051% | 5.3% | 1592 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00380 | 193.5% | 0.7360% | 7.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00404 | 171.6% | -0.6927% | -7.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00330 | 145.0% | 0.4780% | 5.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00186 | 230.9% | 0.4284% | 4.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00357 | 96.0% | -0.3423% | -3.6% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00396 | 83.4% | -0.3305% | -3.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00297 | 92.5% | 0.2747% | 2.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00399 | 68.1% | -0.2718% | -2.9% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00379 | -69.6% | -0.2639% | -2.8% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00422 | -61.8% | 0.2608% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.01 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **23,550**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
