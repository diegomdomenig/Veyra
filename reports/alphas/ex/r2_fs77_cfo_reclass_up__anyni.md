# r2_fs77_cfo_reclass_up__anyni

As the main score without the net-income condition: every cash-flow recast, restatements included.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.34 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.33 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 215% / 38% / 174% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 1.03 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0030 / -1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.48% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.31 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.15 | 0.25 |
| residual Sharpe after momentum and reversal | 0.34 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.34 |
| rank IC x 100 | 0.16 | 0.23 |
| IC t-stat | 1.03 | 1.59 |
| P&L t-stat, gross, unsmoothed | 0.47 | 0.76 |
| Sharpe, gross, best-net half-life | 0.30 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.30 | **0.34** | -0.07 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.15 | 0.19 | -0.06 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.07 | 0.07 | -0.04 | 0.01 | 0.07 | -0.05 | 0.03 | -0.01 | -0.06 | 0.11 | 0.06 | 0.07 | -0.04 | -0.08 | 0.04 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.15 | -0.26% | 0.43% | 3.4% |
| 2 | -0.05 | 0.17 | -0.15% | 0.37% | 3.0% |
| 5 | 0.00 | 0.22 | 0.01% | 0.35% | 2.8% |
| 10 | 0.02 | 0.24 | 0.06% | 0.34% | 2.7% |
| 20 | 0.04 | 0.25 | 0.12% | 0.33% | 2.6% |
| 40 | 0.08 | 0.30 | 0.23% | 0.32% | 2.5% |
| 60 | 0.02 | 0.24 | 0.06% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.16 | 0.15 | 0.15 | 0.14 | 0.13 | 0.15 | 0.15 | 0.16 | 0.17 | 0.18 | 0.17 | 0.19 | 0.17 | 0.14 | 0.13 | 0.13 | 0.17 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.98 | -1.25 | -0.50 | -0.84 | -0.98 | -1.25 |
| 2013 | 0.40 | 2.88 | 2.58 | 2.70 | 2.35 | 2.88 | 2.58 |
| 2014 | 0.09 | 0.90 | 0.60 | 0.83 | 0.46 | 0.90 | 0.60 |
| 2015 | 0.16 | -1.17 | -1.41 | -1.03 | -1.30 | -1.17 | -1.41 |
| 2016 | -0.02 | 1.54 | 1.30 | 1.53 | 1.25 | 1.54 | 1.30 |
| 2017 | 1.01 | 0.86 | 0.55 | 0.08 | -0.29 | 0.86 | 0.55 |
| 2018 | 0.48 | -1.60 | -1.84 | -1.20 | -1.48 | -1.60 | -1.84 |
| 2019 | -0.56 | 0.89 | 0.71 | 0.35 | 0.17 | 0.89 | 0.71 |
| 2020 | 0.10 | -0.12 | -0.28 | -0.28 | -0.47 | -0.12 | -0.28 |
| 2021 | -0.10 | 0.51 | 0.33 | 0.08 | -0.11 | 0.51 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.30

- Top 1% of name-days: 215% of the gross P&L (38% of the absolute contributions); top 10 names: 174%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.85% against 0.79%).
- Against the market: long side 0.32% a year (Sharpe 0.14), short side 0.48% (Sharpe 0.22; positive = its names lagged the market); long share 40%. Raw: long 8.19%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 136% | 1.07% | 0.60 | 0.31 |
| mid | -19% | -0.15% | -0.09 | 0.31 |
| high | -17% | -0.13% | -0.08 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.333% | 42.1% | 1878 |
| RH@2012-11-02 | RH | 0.270% | 34.2% | 2004 |
| DVN@2004-01-02 | DVN | 0.244% | 30.9% | 2466 |
| AMD@2004-01-02 | AMD | 0.238% | 30.1% | 1481 |
| RUN@2015-08-05 | RUN | -0.220% | -27.8% | 1249 |
| BE@2018-07-25 | BE | 0.183% | 23.2% | 547 |
| PETD@2004-01-02 | PDCE | 0.167% | 21.1% | 2424 |
| BCEI@2011-12-15 |  | 0.160% | 20.2% | 1350 |
| PZZA@2004-01-02 | PZZA | -0.160% | -20.2% | 2466 |
| TOWR@2010-10-15 |  | 0.156% | 19.8% | 788 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.02530 | 69.6% | 1.7618% | 22.3% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.01886 | -33.7% | 0.6358% | 8.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00412 | 145.0% | -0.5966% | -7.6% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02350 | -24.7% | 0.5808% | 7.4% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01230 | 46.3% | -0.5699% | -7.2% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01450 | 38.8% | -0.5622% | -7.1% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01410 | -39.7% | 0.5594% | 7.1% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.01280 | 42.9% | -0.5493% | -7.0% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.02282 | -23.2% | 0.5301% | 6.7% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.01632 | -31.0% | 0.5066% | 6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: 351% of the gross P&L (40% of the absolute contributions); top 10 names: 236%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.46% against 0.41%).
- Against the market: long side -0.21% a year (Sharpe -0.09), short side 0.62% (Sharpe 0.29; positive = its names lagged the market); long share -49%. Raw: long 7.19%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 231% | 0.94% | 0.52 | 0.30 |
| mid | -12% | -0.05% | -0.03 | 0.31 |
| high | -119% | -0.48% | -0.29 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | 0.287% | 70.2% | 547 |
| UNT@2004-01-02 | UNT | 0.278% | 68.0% | 1798 |
| RH@2012-11-02 | RH | 0.267% | 65.2% | 1924 |
| PZZA@2004-01-02 | PZZA | -0.218% | -53.4% | 2386 |
| PETD@2004-01-02 | PDCE | 0.215% | 52.7% | 2344 |
| RUN@2015-08-05 | RUN | -0.199% | -48.8% | 1169 |
| IRTC@2016-10-20 | IRTC | -0.198% | -48.3% | 917 |
| AMD@2004-01-02 | AMD | 0.191% | 46.8% | 1401 |
| LC@2014-12-11 | LC | 0.181% | 44.4% | 819 |
| GPI@2004-01-02 | GPI | 0.161% | 39.4% | 2357 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.02450 | 69.6% | 1.7057% | 41.8% |  |
| 2018-05-10 | MDCA@2004-01-02 | MDCA | 0.02186 | -29.2% | -0.6381% | -15.6% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.01644 | -33.7% | 0.5541% | 13.6% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01194 | 46.3% | -0.5536% | -13.6% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.01300 | -42.5% | -0.5523% | -13.5% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02127 | -24.7% | 0.5257% | 12.9% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.01196 | 42.9% | -0.5134% | -12.6% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01292 | -39.7% | 0.5124% | 12.6% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01228 | 38.8% | -0.4762% | -11.7% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.01268 | -37.4% | -0.4740% | -11.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.07 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **31,236**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
