# r2_pm42_signed_volume_co__small

Main, less liquid half of the universe only (catalogue: stronger there).

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.34 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.12 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -397% / 12% / 34% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 3.05 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.14 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / -0.47% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.04 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.13 | -0.02 |
| residual Sharpe after momentum and reversal | -0.34 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.08 |
| rank IC x 100 | 0.26 | 0.34 |
| IC t-stat | 3.05 | 3.22 |
| P&L t-stat, gross, unsmoothed | 0.42 | -0.06 |
| Sharpe, gross, best-net half-life | 0.12 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.75 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **-0.34** | 0.58 | -0.01 | 0.72 |
| unsmoothed (h0) | 0.13 | -0.34 | 0.58 | -0.01 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.15 | 0.10 | -0.01 | 0.02 | -0.04 | 0.83 | -0.03 | 0.32 | 0.18 | -0.29 | -0.33 | -0.17 | -0.24 | 0.24 | 0.75 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.14 | 0.13 | -6.66% | 6.83% | 54.2% |
| 2 | -0.66 | 0.10 | -2.27% | 2.36% | 18.7% |
| 5 | -0.32 | 0.10 | -1.12% | 1.24% | 9.8% |
| 10 | -0.17 | 0.12 | -0.58% | 0.77% | 6.1% |
| 20 | -0.10 | 0.12 | -0.35% | 0.52% | 4.1% |
| 40 | -0.08 | 0.11 | -0.26% | 0.40% | 3.1% |
| 60 | -0.06 | 0.12 | -0.19% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.22 | 0.24 | 0.20 | 0.17 | 0.23 | 0.21 | 0.23 | 0.27 | 0.24 | 0.25 | 0.26 | 0.23 | 0.21 | 0.23 | 0.21 | 0.26 | 0.27 | 0.24 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -1.58 | -4.93 | -1.58 | -4.93 | -0.44 | -0.69 |
| 2013 | 0.08 | 0.02 | -3.46 | 0.02 | -3.46 | 0.47 | 0.19 |
| 2014 | 0.23 | 0.43 | -3.00 | 0.43 | -3.00 | -0.68 | -0.94 |
| 2015 | 0.76 | 1.02 | -0.85 | 1.02 | -0.85 | 1.03 | 0.88 |
| 2016 | -0.03 | -1.00 | -3.72 | -1.00 | -3.72 | -1.68 | -1.87 |
| 2017 | 0.19 | 1.23 | -1.34 | 1.23 | -1.34 | 0.75 | 0.55 |
| 2018 | 0.53 | 0.95 | -1.58 | 0.95 | -1.58 | 1.31 | 1.10 |
| 2019 | 0.07 | -0.85 | -3.31 | -0.85 | -3.31 | -1.14 | -1.33 |
| 2020 | 0.34 | -0.53 | -1.89 | -0.53 | -1.89 | -0.35 | -0.48 |
| 2021 | 0.72 | 1.61 | -0.66 | 1.61 | -0.66 | 1.95 | 1.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: -397% of the gross P&L (12% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.36% against 0.42%).
- Against the market: long side 0.90% a year (Sharpe 0.41), short side -0.46% (Sharpe -0.17; positive = its names lagged the market); long share 206%. Raw: long 8.76%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.03% | 0.01 | 0.65 |
| mid | 94% | 0.39% | 0.25 | 0.35 |
| high | -0% | -0.00% | -0.29 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.074% | 17.8% | 1089 |
| PRTA@2012-12-21 | PRTA | 0.066% | 15.8% | 1674 |
| ADPT@2014-06-25 | ADPT | 0.065% | 15.5% | 145 |
| CVI@2007-10-23 | CVI | -0.061% | -14.6% | 2157 |
| NKTR@2004-01-02 | NKTR | -0.059% | -14.2% | 1816 |
| KPTI@2013-11-06 | KPTI | 0.059% | 14.1% | 1381 |
| SGMS@2004-01-02 | SGMS | 0.057% | 13.7% | 1782 |
| GTN@2004-01-02 | GTN | -0.057% | -13.7% | 1787 |
| CATM@2007-12-11 |  | -0.057% | -13.6% | 2269 |
| AFFY@2006-12-15 | AFFY | 0.053% | 12.7% | 224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00322 | 172.2% | 0.5554% | 13.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00320 | 130.0% | -0.4159% | -10.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00224 | 145.0% | 0.3241% | 7.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00203 | 151.2% | -0.3075% | -7.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00321 | 83.0% | -0.2664% | -6.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00193 | 124.5% | 0.2406% | 5.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00248 | 96.0% | 0.2379% | 5.7% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00336 | 69.6% | 0.2341% | 5.6% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.00386 | -57.4% | 0.2213% | 5.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00232 | 92.8% | -0.2148% | -5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.29 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **36,640**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
