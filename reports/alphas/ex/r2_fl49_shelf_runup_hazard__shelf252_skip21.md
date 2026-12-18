# r2_fl49_shelf_runup_hazard__shelf252_skip21

FL49 shelf filer: -1 for a firm with a non-automatic shelf (S-3, F-3, known by 15:30) known on rows t-251 .. t-21 (entered 21 sessions after the shelf), whether or not it has sold from it since; others 0, sessions with none NaN.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -86% / 33% / -37% |
| rank IC (1 session ahead), mean | -0.0061 |
| IC information ratio, annualised | -0.79 |
| IC t-stat (Newey-West, 10 lags) | -2.53 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0189 / -4.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.36 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.92% |
| daily turnover | 3.4% |
| cost-model cost a year | 2.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 2.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.53 |
| residual Sharpe after momentum and reversal | 0.81 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.73 |
| rank IC x 100 | -0.61 | -0.02 |
| IC t-stat | -2.53 | -0.14 |
| P&L t-stat, gross, unsmoothed | 2.36 | 1.64 |
| Sharpe, gross, best-net half-life | 0.72 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.41 |
| best-net half-life | 2 | 0 |
| style R² | 0.22 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.81** | -0.19 | 0.05 | 0.06 |
| unsmoothed (h0) | 0.74 | 0.81 | -0.19 | 0.05 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | -0.30 | 0.09 | 0.04 | -0.18 | -0.26 | -0.04 | -0.08 | 0.09 | 0.09 | 0.18 | 0.36 | 0.22 | -0.12 | 0.22 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.53 | 0.74 | 1.93% | 0.51% | 4.1% |
| 2 | 0.53 | 0.72 | 1.92% | 0.43% | 3.4% |
| 5 | 0.53 | 0.71 | 1.90% | 0.41% | 3.2% |
| 10 | 0.52 | 0.70 | 1.86% | 0.39% | 3.1% |
| 20 | 0.51 | 0.69 | 1.79% | 0.38% | 3.0% |
| 40 | 0.47 | 0.66 | 1.59% | 0.37% | 2.9% |
| 60 | 0.44 | 0.63 | 1.46% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.61 | -0.61 | -0.62 | -0.61 | -0.62 | -0.60 | -0.59 | -0.57 | -0.56 | -0.57 | -0.58 | -0.57 | -0.58 | -0.57 | -0.56 | -0.56 | -0.57 | -0.57 | -0.57 | -0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.04 | 0.83 | 0.54 | 0.83 | 0.54 | 0.76 | 0.50 |
| 2013 | -0.25 | 0.67 | 0.40 | 0.67 | 0.40 | 0.63 | 0.39 |
| 2014 | -1.17 | -1.09 | -1.28 | -1.09 | -1.28 | -1.16 | -1.33 |
| 2015 | -0.71 | 2.11 | 1.89 | 2.11 | 1.89 | 2.11 | 1.92 |
| 2016 | 0.18 | 1.99 | 1.75 | 1.99 | 1.75 | 2.02 | 1.80 |
| 2017 | -0.80 | 0.43 | 0.20 | 0.43 | 0.20 | 0.41 | 0.20 |
| 2018 | -0.21 | 1.25 | 1.03 | 1.25 | 1.03 | 1.25 | 1.05 |
| 2019 | -0.27 | 0.56 | 0.37 | 0.56 | 0.37 | 0.61 | 0.44 |
| 2020 | -0.34 | -0.04 | -0.22 | -0.04 | -0.22 | -0.15 | -0.31 |
| 2021 | -1.53 | 1.40 | 1.20 | 1.40 | 1.20 | 1.42 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: -86% of the gross P&L (33% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 3.17% against 2.69%).
- Against the market: long side 0.44% a year (Sharpe 0.18), short side 2.24% (Sharpe 0.49; positive = its names lagged the market); long share 17%. Raw: long 8.31%, short -5.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 2.09% | 0.67 | 0.50 |
| mid | 31% | 0.83% | 0.34 | 0.29 |
| high | -8% | -0.22% | -0.17 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.187% | -6.9% | 1909 |
| ITCI@2014-01-31 | ITCI | -0.178% | -6.6% | 1553 |
| MGNX@2013-10-10 | MGNX | -0.169% | -6.3% | 1700 |
| NVAX@2004-01-02 | NVAX | -0.152% | -5.6% | 985 |
| STRP@2013-08-01 |  | -0.146% | -5.4% | 523 |
| RCPT@2013-05-09 |  | -0.141% | -5.2% | 295 |
| ITMN@2004-01-02 |  | -0.132% | -4.9% | 691 |
| LBIO@2015-02-26 | IOVA | -0.118% | -4.4% | 904 |
| CARA@2014-01-31 | CARA | 0.118% | 4.4% | 1340 |
| RCAP@2013-06-05 | RCAP | 0.117% | 4.3% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00759 | 295.4% | -2.2414% | -8.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00681 | 230.9% | -1.5717% | -5.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00762 | 193.5% | -1.4745% | -5.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00738 | 145.0% | -1.0695% | -4.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00641 | 151.2% | -0.9696% | -3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00542 | 170.8% | -0.9262% | -3.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00793 | 84.4% | -0.6685% | -2.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00702 | 92.5% | -0.6495% | -2.4% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00796 | 79.9% | -0.6361% | -2.4% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00798 | -74.4% | 0.5931% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.51 | -0.70 |

## Trials

Trials in this window, every evaluation counted: **51,270**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
