# r2_fs77_cfo_reclass_up__cnt

Count of events instead of size: -1 per upward, +0.25 per downward recast in the last 252 sessions (clipped +-3).

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.75 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.69 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 154% / 41% / 55% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.13 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.38% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.88% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.82 |
| best-gross half-life | 40 | 5 |
| Sharpe, gross, unsmoothed | 0.64 | 0.78 |
| residual Sharpe after momentum and reversal | 0.75 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.80 |
| rank IC x 100 | 0.02 | 0.20 |
| IC t-stat | 0.13 | 1.44 |
| P&L t-stat, gross, unsmoothed | 2.16 | 2.55 |
| Sharpe, gross, best-net half-life | 0.73 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.65 |
| best-net half-life | 40 | 5 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.73 | **0.75** | -0.05 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.64 | 0.65 | -0.05 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | 0.00 | -0.05 | 0.05 | 0.02 | -0.05 | 0.01 | -0.03 | 0.01 | 0.08 | 0.04 | 0.08 | -0.02 | -0.09 | 0.02 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.40 | 0.64 | 1.08% | 0.43% | 3.4% |
| 2 | 0.45 | 0.67 | 1.22% | 0.37% | 2.9% |
| 5 | 0.49 | 0.71 | 1.36% | 0.35% | 2.8% |
| 10 | 0.50 | 0.71 | 1.38% | 0.34% | 2.7% |
| 20 | 0.51 | 0.72 | 1.40% | 0.32% | 2.6% |
| 40 | 0.52 | 0.73 | 1.38% | 0.32% | 2.5% |
| 60 | 0.44 | 0.65 | 1.15% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.03 | 0.04 | 0.04 | 0.04 | 0.05 | 0.04 | 0.07 | 0.06 | 0.08 | 0.09 | 0.10 | 0.09 | 0.12 | 0.10 | 0.09 | 0.08 | 0.07 | 0.12 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | -0.80 | -1.03 | -0.36 | -0.65 | -0.80 | -1.03 |
| 2013 | 0.08 | 3.76 | 3.49 | 3.47 | 3.16 | 3.76 | 3.49 |
| 2014 | 0.24 | 1.23 | 0.96 | 1.54 | 1.20 | 1.23 | 0.96 |
| 2015 | 0.05 | -0.52 | -0.75 | -0.31 | -0.57 | -0.52 | -0.75 |
| 2016 | 0.12 | 1.33 | 1.09 | 1.40 | 1.13 | 1.33 | 1.09 |
| 2017 | 1.04 | 1.40 | 1.09 | 0.60 | 0.24 | 1.40 | 1.09 |
| 2018 | 0.74 | -1.02 | -1.27 | -0.81 | -1.09 | -1.02 | -1.27 |
| 2019 | -1.07 | 0.53 | 0.35 | -0.02 | -0.19 | 0.53 | 0.35 |
| 2020 | -0.17 | 0.35 | 0.19 | 0.12 | -0.07 | 0.35 | 0.19 |
| 2021 | -0.74 | 1.91 | 1.72 | 1.61 | 1.40 | 1.91 | 1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.73

- Top 1% of name-days: 154% of the gross P&L (41% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.82% against 1.94%).
- Against the market: long side 1.08% a year (Sharpe 0.50), short side 0.88% (Sharpe 0.40; positive = its names lagged the market); long share 55%. Raw: long 8.96%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 1.55% | 0.84 | 0.31 |
| mid | 18% | 0.36% | 0.21 | 0.31 |
| high | 2% | 0.04% | 0.02 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.414% | 21.3% | 1877 |
| AMD@2004-01-02 | AMD | 0.302% | 15.6% | 1480 |
| RUN@2015-08-05 | RUN | -0.289% | -14.9% | 1248 |
| PETD@2004-01-02 | PDCE | 0.247% | 12.7% | 2423 |
| CWH@2016-10-07 | CWH | 0.206% | 10.6% | 1018 |
| PZZA@2004-01-02 | PZZA | -0.197% | -10.1% | 2465 |
| BCEI@2011-12-15 |  | 0.196% | 10.1% | 1349 |
| LC@2014-12-11 | LC | 0.186% | 9.6% | 819 |
| MUR@2004-01-02 | MUR | 0.173% | 8.9% | 2465 |
| CREE@2004-01-02 | WOLF | -0.162% | -8.3% | 2465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02336 | -33.7% | 0.7875% | 4.1% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03159 | -24.7% | 0.7807% | 4.0% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02047 | -37.4% | 0.7655% | 3.9% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01972 | 38.8% | -0.7645% | -3.9% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01844 | -39.7% | 0.7314% | 3.8% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01453 | 47.8% | 0.6947% | 3.6% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.02950 | -23.2% | 0.6854% | 3.5% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01678 | -39.9% | -0.6693% | -3.5% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02128 | -31.0% | 0.6605% | 3.4% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.01919 | -33.2% | -0.6364% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: 144% of the gross P&L (43% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.67% against 1.75%).
- Against the market: long side 0.56% a year (Sharpe 0.25), short side 1.21% (Sharpe 0.53; positive = its names lagged the market); long share 32%. Raw: long 7.96%, short -6.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 1.62% | 0.88 | 0.31 |
| mid | 20% | 0.34% | 0.19 | 0.30 |
| high | -12% | -0.22% | -0.13 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.350% | 20.1% | 1797 |
| LC@2014-12-11 | LC | 0.320% | 18.3% | 819 |
| PETD@2004-01-02 | PDCE | 0.309% | 17.7% | 2343 |
| RUN@2015-08-05 | RUN | -0.263% | -15.0% | 1168 |
| AMD@2004-01-02 | AMD | 0.249% | 14.2% | 1400 |
| PZZA@2004-01-02 | PZZA | -0.236% | -13.5% | 2385 |
| TSLA@2010-06-29 | TSLA | 0.188% | 10.8% | 2346 |
| EBIX@2004-01-02 | EBIX | 0.187% | 10.7% | 2333 |
| SI@2019-11-07 | SI | 0.179% | 10.3% | 232 |
| EXAS@2004-01-02 | EXAS | 0.178% | 10.2% | 2337 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.01830 | -42.5% | -0.7778% | -4.5% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02119 | -33.7% | 0.7141% | 4.1% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02832 | -24.7% | 0.6999% | 4.0% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.01849 | -37.4% | 0.6913% | 4.0% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01391 | 47.8% | 0.6651% | 3.8% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.01806 | 35.8% | 0.6462% | 3.7% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01640 | 38.8% | -0.6358% | -3.6% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01580 | -39.9% | -0.6303% | -3.6% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01583 | -39.7% | 0.6280% | 3.6% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01311 | 46.3% | -0.6078% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.02 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **31,306**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
