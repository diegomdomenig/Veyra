# r2_fs77_cfo_reclass_up__mask16

As the main score, the mask also covering fiscal years starting in 2016 (early adopters of ASU 2016-09).

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.58 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.56 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 150% / 43% / 76% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 2.3% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 1.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.68 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | 0.41 | 0.55 |
| residual Sharpe after momentum and reversal | 0.58 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.70 |
| rank IC x 100 | -0.05 | 0.06 |
| IC t-stat | -0.29 | 0.40 |
| P&L t-stat, gross, unsmoothed | 1.29 | 1.70 |
| Sharpe, gross, best-net half-life | 0.57 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.53 |
| best-net half-life | 20 | 10 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.57 | **0.58** | -0.05 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.41 | 0.41 | -0.04 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.01 | -0.05 | 0.06 | 0.02 | -0.06 | 0.01 | -0.06 | 0.01 | 0.08 | 0.04 | 0.10 | -0.01 | -0.09 | 0.03 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.41 | 0.53% | 0.38% | 3.0% |
| 2 | 0.30 | 0.49 | 0.80% | 0.33% | 2.6% |
| 5 | 0.35 | 0.54 | 0.95% | 0.31% | 2.5% |
| 10 | 0.38 | 0.56 | 1.03% | 0.30% | 2.4% |
| 20 | 0.38 | 0.57 | 1.05% | 0.29% | 2.3% |
| 40 | 0.38 | 0.57 | 1.03% | 0.29% | 2.3% |
| 60 | 0.29 | 0.48 | 0.77% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.03 | -0.02 | -0.04 | -0.03 | -0.05 | -0.03 | 0.00 | 0.01 | 0.03 | 0.03 | 0.03 | 0.03 | 0.07 | 0.01 | -0.01 | -0.01 | -0.02 | 0.03 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.36 | -1.12 | -1.37 | -0.79 | -1.10 | -0.99 | -1.25 |
| 2013 | -0.02 | 3.58 | 3.31 | 3.22 | 2.91 | 3.50 | 3.24 |
| 2014 | 0.22 | 1.11 | 0.84 | 1.38 | 1.03 | 1.05 | 0.77 |
| 2015 | 0.04 | -0.53 | -0.77 | -0.32 | -0.58 | -0.55 | -0.78 |
| 2016 | 0.72 | 0.79 | 0.60 | 0.88 | 0.67 | 1.06 | 0.87 |
| 2017 | 1.29 | -0.28 | -0.46 | -1.78 | -1.97 | -0.81 | -0.98 |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | -1.08 | 0.30 | 0.15 | -0.02 | -0.20 | 0.25 | 0.10 |
| 2020 | -0.04 | 0.30 | 0.14 | -0.01 | -0.21 | 0.26 | 0.10 |
| 2021 | -0.87 | 1.93 | 1.73 | 1.60 | 1.39 | 2.06 | 1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.57

- Top 1% of name-days: 150% of the gross P&L (43% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.47% against 1.53%).
- Against the market: long side 0.49% a year (Sharpe 0.23), short side 1.05% (Sharpe 0.48; positive = its names lagged the market); long share 32%. Raw: long 7.77%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 1.42% | 0.74 | 0.29 |
| mid | 6% | 0.09% | 0.05 | 0.27 |
| high | 1% | 0.01% | 0.01 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.415% | 27.2% | 1539 |
| DVN@2004-01-02 | DVN | 0.336% | 22.0% | 2127 |
| AMD@2004-01-02 | AMD | 0.299% | 19.6% | 1142 |
| RUN@2015-08-05 | RUN | -0.287% | -18.8% | 910 |
| PETD@2004-01-02 | PDCE | 0.230% | 15.1% | 2085 |
| AAOI@2013-09-26 | AAOI | -0.223% | -14.6% | 1163 |
| CWH@2016-10-07 | CWH | 0.216% | 14.2% | 668 |
| PZZA@2004-01-02 | PZZA | -0.196% | -12.9% | 2127 |
| BCEI@2011-12-15 |  | 0.186% | 12.2% | 1349 |
| FMC@2004-01-02 | FMC | 0.184% | 12.0% | 2127 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02335 | -33.7% | 0.7872% | 5.2% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02017 | 38.8% | -0.7818% | -5.1% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03155 | -24.7% | 0.7796% | 5.1% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01866 | -39.7% | 0.7403% | 4.9% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.01225 | -59.5% | -0.7294% | -4.8% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.02960 | -23.2% | 0.6876% | 4.5% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02163 | -31.0% | 0.6714% | 4.4% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01380 | 47.8% | 0.6597% | 4.3% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01641 | -39.9% | -0.6546% | -4.3% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.01940 | -33.2% | -0.6433% | -4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 153% of the gross P&L (45% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.14% against 1.12%).
- Against the market: long side 0.11% a year (Sharpe 0.05), short side 1.03% (Sharpe 0.46; positive = its names lagged the market); long share 10%. Raw: long 7.08%, short -5.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 137% | 1.53% | 0.79 | 0.28 |
| mid | -13% | -0.14% | -0.08 | 0.26 |
| high | -24% | -0.27% | -0.17 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.353% | 31.5% | 1459 |
| PETD@2004-01-02 | PDCE | 0.289% | 25.8% | 2005 |
| RUN@2015-08-05 | RUN | -0.266% | -23.8% | 830 |
| LC@2014-12-11 | LC | 0.261% | 23.3% | 708 |
| AMD@2004-01-02 | AMD | 0.249% | 22.2% | 1062 |
| PZZA@2004-01-02 | PZZA | -0.233% | -20.8% | 2047 |
| AAOI@2013-09-26 | AAOI | -0.212% | -19.0% | 1083 |
| X@2004-01-02 | X | -0.194% | -17.4% | 2047 |
| TSLA@2010-06-29 | TSLA | 0.185% | 16.5% | 2008 |
| EBIX@2004-01-02 | EBIX | 0.181% | 16.2% | 1995 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.01383 | -59.5% | -0.8231% | -7.4% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02118 | -33.7% | 0.7139% | 6.4% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.01680 | -42.5% | -0.7139% | -6.4% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02830 | -24.7% | 0.6993% | 6.3% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01665 | -39.7% | 0.6604% | 5.9% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01353 | 47.8% | 0.6468% | 5.8% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.01752 | 35.8% | 0.6269% | 5.6% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01595 | 38.8% | -0.6183% | -5.5% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01549 | -39.9% | -0.6179% | -5.5% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.01647 | -37.4% | -0.6161% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.06 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **31,796**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
