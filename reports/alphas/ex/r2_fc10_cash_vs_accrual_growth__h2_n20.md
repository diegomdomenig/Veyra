# r2_fc10_cash_vs_accrual_growth__h2_n20

__h2_n50 with the count rule at 20 names (plateau check).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.49** |
| Sharpe, gross, unsmoothed | 1.45 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.44 / 1.39 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.51 / 1.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 31% / 40% |
| rank IC (1 session ahead), mean | 0.0255 |
| IC information ratio, annualised | 5.44 |
| IC t-stat (Newey-West, 10 lags) | 7.51 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0266 / 6.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.43 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -5.96 |
| annual return, net of 5 bps | 1.39% |
| daily turnover | 40.6% |
| cost-model cost a year | 43.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.15% / 2.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.49 | 1.51 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.45 | 1.51 |
| residual Sharpe after momentum and reversal | 1.44 | 1.47 |
| Sharpe, gross, returns clipped at ±30% | 1.51 | 1.51 |
| rank IC x 100 | 2.55 | 2.42 |
| IC t-stat | 7.51 | 7.03 |
| P&L t-stat, gross, unsmoothed | 4.43 | 4.74 |
| Sharpe, gross, best-net half-life | 1.49 | 1.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.29 |
| best-net half-life | 2 | 2 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.49 | **1.44** | 0.05 | 0.05 | 0.00 |
| unsmoothed (h0) | 1.45 | 1.39 | -0.00 | 0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | 0.07 | -0.05 | -0.00 | 0.00 | 0.03 | -0.08 | 0.02 | 0.02 | -0.04 | -0.06 | -0.07 | -0.09 | 0.08 | 0.03 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 1.45 | -0.92% | 7.70% | 61.1% |
| 2 | 0.31 | 1.49 | 1.39% | 5.12% | 40.6% |
| 5 | -0.33 | 0.80 | -1.32% | 4.35% | 34.5% |
| 10 | -0.66 | 0.53 | -2.02% | 3.41% | 27.1% |
| 20 | -0.80 | 0.50 | -1.49% | 2.17% | 17.2% |
| 40 | 0.14 | 0.59 | 0.23% | 0.48% | 3.8% |
| 60 | 0.14 | 0.56 | 0.24% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 2.55 | 1.10 | 0.45 | 0.31 | 0.55 | 0.07 | 0.05 | 0.17 | 0.50 | 1.08 | 0.66 | -0.07 | 0.09 | 0.05 | 0.28 | 0.51 | 0.02 | 0.24 | -0.12 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.30 | 2.73 | 1.24 | 2.84 | 0.10 | 2.73 | 1.24 |
| 2013 | 2.36 | 0.74 | -0.97 | 2.39 | -0.56 | 0.74 | -0.97 |
| 2014 | 1.89 | 0.01 | -1.79 | 0.55 | -1.85 | 0.01 | -1.79 |
| 2015 | 3.42 | 0.63 | -1.12 | 1.43 | -0.78 | 0.63 | -1.12 |
| 2016 | 3.46 | 3.44 | 2.01 | 3.26 | 1.55 | 3.44 | 2.01 |
| 2017 | 5.74 | 2.87 | 1.25 | 1.92 | -0.19 | 2.87 | 1.25 |
| 2018 | 3.37 | 1.68 | 0.36 | 2.43 | 0.94 | 1.68 | 0.36 |
| 2019 | 1.34 | 0.34 | -1.01 | -0.78 | -2.85 | 0.34 | -1.01 |
| 2020 | -0.02 | 1.67 | 1.09 | 1.16 | 0.27 | 1.67 | 1.09 |
| 2021 | 2.38 | 1.88 | 0.68 | 1.24 | -0.44 | 1.88 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.49

- Top 1% of name-days: 51% of the gross P&L (31% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 1.51 (return a year 6.69% against 6.66%).
- Against the market: long side 4.15% a year (Sharpe 0.98), short side 2.51% (Sharpe 0.68; positive = its names lagged the market); long share 62%. Raw: long 7.88%, short -1.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 3.23% | 1.11 | 0.17 |
| mid | 23% | 1.56% | 0.46 | 0.19 |
| high | 28% | 1.87% | 0.73 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 1.104% | 16.6% | 28 |
| ANF@2004-01-02 | ANF | 0.507% | 7.6% | 171 |
| PVH@2004-01-02 | PVH | 0.273% | 4.1% | 182 |
| FL@2004-01-02 | FL | 0.273% | 4.1% | 186 |
| DOMO@2018-06-29 | DOMO | 0.270% | 4.1% | 34 |
| OSTK@2004-01-02 | OSTK | 0.269% | 4.0% | 173 |
| GPS@2004-01-02 | GPS | -0.256% | -3.9% | 155 |
| LE@2014-04-07 | LE | -0.255% | -3.8% | 108 |
| DDS@2004-01-02 | DDS | 0.249% | 3.7% | 172 |
| MOV@2004-01-02 | MOV | 0.223% | 3.4% | 159 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-19 | BLNK@2018-02-14 | BLNK | 0.18382 | 24.1% | 4.4277% | 6.7% |  |
| 2020-11-20 | BLNK@2018-02-14 | BLNK | 0.18527 | 23.6% | 4.3741% | 6.6% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.04605 | 48.3% | 2.2242% | 3.3% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.04438 | 46.8% | -2.0782% | -3.1% |  |
| 2020-04-08 | HQY@2014-07-31 | HQY | -0.16414 | 10.5% | -1.7306% | -2.6% |  |
| 2018-10-24 | CE@2005-01-21 | CE | 0.25282 | -6.7% | -1.7000% | -2.6% |  |
| 2020-04-01 | SPLK@2012-04-19 | SPLK | -0.12540 | -13.1% | 1.6431% | 2.5% |  |
| 2017-03-29 | DDS@2004-01-02 | DDS | 0.22320 | 7.3% | 1.6272% | 2.4% |  |
| 2021-05-26 | SHLL@2019-04-22 | HYLN | -0.17122 | 8.4% | -1.4372% | -2.2% |  |
| 2020-01-31 | CRUS@2004-01-02 | CRUS | -0.17362 | -8.2% | 1.4292% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.45

- Top 1% of name-days: 48% of the gross P&L (25% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 1.46 (return a year 6.91% against 6.88%).
- Against the market: long side 3.93% a year (Sharpe 1.08), short side 2.95% (Sharpe 0.79; positive = its names lagged the market); long share 57%. Raw: long 3.87%, short 3.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 3.80% | 1.13 | 0.12 |
| mid | 37% | 2.58% | 0.86 | 0.13 |
| high | 7% | 0.51% | 0.20 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.302% | 4.4% | 47 |
| BLNK@2018-02-14 | BLNK | 0.291% | 4.2% | 8 |
| FLXN@2014-02-12 | FLXN | 0.291% | 4.2% | 38 |
| DOMO@2018-06-29 | DOMO | 0.291% | 4.2% | 10 |
| REGI@2012-01-19 | REGI | 0.280% | 4.1% | 66 |
| SCMP@2007-08-02 | SCMP | 0.275% | 4.0% | 18 |
| CTRN@2005-05-18 | CTRN | 0.263% | 3.8% | 28 |
| CRUS@2004-01-02 | CRUS | 0.255% | 3.7% | 60 |
| ZUO@2018-04-12 | ZUO | -0.237% | -3.4% | 14 |
| AVD@2004-01-02 | AVD | -0.224% | -3.3% | 56 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-17 | BLNK@2018-02-14 | BLNK | 0.19769 | 16.1% | 3.1786% | 4.6% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | 0.13941 | 20.8% | 2.9047% | 4.2% |  |
| 2020-03-11 | REGI@2012-01-19 | REGI | -0.19728 | -12.5% | 2.4567% | 3.6% |  |
| 2020-03-19 | STML@2013-01-29 | STML | 0.10148 | 22.9% | 2.3211% | 3.4% |  |
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.07109 | -32.2% | 2.2919% | 3.3% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.07138 | -29.9% | -2.1331% | -3.1% |  |
| 2020-03-12 | KRYS@2017-09-20 | KRYS | 0.08872 | -22.9% | -2.0296% | -3.0% |  |
| 2020-03-18 | STML@2013-01-29 | STML | 0.10053 | -19.6% | -1.9679% | -2.9% |  |
| 2020-03-16 | PLAB@2004-01-02 | PLAB | 0.15101 | -12.5% | -1.8821% | -2.7% |  |
| 2020-03-18 | TRMR@2013-06-27 | TLRA | -0.08686 | -20.7% | 1.7972% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 4.68 | 2.03 | 1.88 |

## Trials

Trials in this window, every evaluation counted: **50,164**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
