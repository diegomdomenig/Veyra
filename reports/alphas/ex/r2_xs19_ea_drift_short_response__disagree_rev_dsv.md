# r2_xs19_ea_drift_short_response__disagree_rev_dsv

As __disagree_rev with AS from the de-retailed ratio dsv.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.81 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.88 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 30% / 34% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 4.10 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 3.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.14 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.45 |
| annual return, net of 5 bps | 1.90% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.18% / 0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.68 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.72 | 0.51 |
| residual Sharpe after momentum and reversal | 0.81 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.66 |
| rank IC x 100 | 0.21 | 0.22 |
| IC t-stat | 4.10 | 3.73 |
| P&L t-stat, gross, unsmoothed | 2.14 | 1.57 |
| Sharpe, gross, best-net half-life | 0.87 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 | 0.45 |
| best-net half-life | 40 | 40 |
| style R² | 0.64 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.90 | **0.81** | 0.43 | 0.02 | 0.34 |
| unsmoothed (h0) | 0.72 | 0.57 | 0.43 | 0.04 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.09 | 0.27 | 0.04 | -0.05 | 0.14 | 0.60 | -0.06 | 0.49 | 0.01 | -0.42 | -0.41 | -0.32 | -0.32 | 0.53 | 0.64 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.72 | -0.49% | 3.15% | 25.0% |
| 2 | 0.28 | 0.85 | 1.04% | 1.92% | 15.3% |
| 5 | 0.45 | 0.90 | 1.51% | 1.25% | 9.9% |
| 10 | 0.53 | 0.87 | 1.66% | 0.81% | 6.4% |
| 20 | 0.61 | 0.88 | 1.85% | 0.56% | 4.5% |
| 40 | 0.64 | 0.87 | 1.90% | 0.42% | 3.3% |
| 60 | 0.64 | 0.85 | 1.87% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.21 | 0.26 | 0.24 | 0.26 | 0.27 | 0.24 | 0.21 | 0.22 | 0.20 | 0.19 | 0.17 | 0.16 | 0.15 | 0.16 | 0.18 | 0.21 | 0.18 | 0.19 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.88 | 0.27 | 0.49 | -0.45 | 1.27 | 0.94 |
| 2013 | -0.06 | -0.92 | -1.65 | -0.66 | -1.86 | -1.23 | -1.65 |
| 2014 | 0.06 | 1.49 | 0.78 | -0.11 | -1.22 | 1.98 | 1.62 |
| 2015 | 0.24 | 1.28 | 0.88 | 0.48 | -0.38 | 1.52 | 1.28 |
| 2016 | 0.14 | -1.44 | -1.90 | -2.03 | -2.89 | -1.58 | -1.81 |
| 2017 | 0.53 | 3.90 | 3.34 | 4.54 | 3.50 | 2.89 | 2.62 |
| 2018 | 0.20 | 2.70 | 2.10 | 1.51 | 0.37 | 2.22 | 1.95 |
| 2019 | 0.21 | -0.10 | -0.58 | -0.16 | -1.01 | -0.27 | -0.51 |
| 2020 | 0.40 | 1.24 | 0.98 | 2.10 | 1.59 | 1.34 | 1.20 |
| 2021 | 0.34 | 0.46 | 0.07 | 0.50 | -0.26 | 0.80 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.90

- Top 1% of name-days: 43% of the gross P&L (30% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.90% against 3.01%).
- Against the market: long side 2.31% a year (Sharpe 0.75), short side 0.70% (Sharpe 0.38; positive = its names lagged the market); long share 77%. Raw: long 10.17%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.70% | 0.50 | 0.28 |
| mid | 52% | 1.56% | 0.82 | 0.33 |
| high | 25% | 0.74% | 0.37 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RHAT@2004-01-02 |  | 0.179% | 6.0% | 1907 |
| LULU@2007-07-30 | LULU | 0.176% | 5.8% | 2517 |
| RAD@2004-01-02 | RAD | 0.157% | 5.2% | 1150 |
| BOX@2015-01-23 | BOX | 0.120% | 4.0% | 1403 |
| FTNT@2009-11-18 | FTNT | 0.112% | 3.7% | 2371 |
| PANW@2012-07-20 | PANW | 0.109% | 3.6% | 1910 |
| TIBX@2004-01-02 |  | 0.088% | 2.9% | 755 |
| ABMD@2004-01-02 | ABMD | 0.087% | 2.9% | 1992 |
| KMRT@2004-01-02 | SHLD | 0.085% | 2.8% | 1451 |
| NMBL@2013-12-13 |  | -0.084% | -2.8% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.04045 | 42.6% | 1.7229% | 5.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00955 | 98.0% | 0.9362% | 3.1% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.01861 | 43.4% | -0.8084% | -2.7% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.01649 | 45.4% | 0.7484% | 2.5% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | -0.01848 | -36.4% | 0.6727% | 2.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00743 | 85.3% | 0.6342% | 2.1% |  |
| 2015-04-27 | AKN@2004-11-24 | AKRX | 0.02798 | -22.0% | -0.6150% | -2.0% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.01039 | 44.0% | -0.4567% | -1.5% |  |
| 2014-07-28 | FDO@2004-01-02 | FDO | -0.01834 | 24.9% | -0.4559% | -1.5% |  |
| 2016-02-01 | CUDA@2013-11-06 | CUDA | 0.04014 | 11.1% | 0.4439% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: 35% of the gross P&L (22% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 2.79% against 2.91%).
- Against the market: long side 1.83% a year (Sharpe 0.49), short side 1.11% (Sharpe 0.42; positive = its names lagged the market); long share 62%. Raw: long 9.70%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.66% | 0.32 | 0.27 |
| mid | 58% | 1.69% | 0.68 | 0.32 |
| high | 19% | 0.56% | 0.22 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | -0.247% | -8.5% | 274 |
| LULU@2007-07-30 | LULU | 0.227% | 7.8% | 540 |
| HELE@2004-01-02 | HELE | 0.185% | 6.3% | 390 |
| COUP@2016-10-06 | COUP | 0.170% | 5.9% | 314 |
| RHAT@2004-01-02 | RHT | 0.144% | 4.9% | 420 |
| MLNX@2007-02-08 | MLNX | 0.144% | 4.9% | 510 |
| JBL@2004-01-02 | JBL | 0.136% | 4.7% | 663 |
| KFY@2004-01-02 | KFY | -0.130% | -4.5% | 618 |
| NMBL@2013-12-13 |  | -0.130% | -4.5% | 210 |
| WDAY@2012-10-12 | WDAY | 0.127% | 4.4% | 745 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-08 | PRGS@2004-01-02 | PRGS | -0.10426 | -13.8% | 1.4368% | 4.9% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.02763 | 42.6% | 1.1771% | 4.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.01113 | 98.0% | 1.0907% | 3.8% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.04311 | 24.8% | -1.0696% | -3.7% |  |
| 2012-07-24 | URI@2004-01-02 | URI | 0.09801 | -8.9% | -0.8680% | -3.0% |  |
| 2012-07-13 | RHAT@2004-01-02 | RHT | 0.21723 | 4.0% | 0.8606% | 3.0% |  |
| 2012-07-06 | RHAT@2004-01-02 | RHT | 0.12089 | -6.6% | -0.7957% | -2.7% |  |
| 2012-06-29 | RHAT@2004-01-02 | RHT | 0.10926 | 7.2% | 0.7881% | 2.7% |  |
| 2021-01-14 | BBBY@2004-01-02 | BBBY | -0.04152 | 18.8% | -0.7791% | -2.7% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.01792 | 43.4% | -0.7787% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.20 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **36,024**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
