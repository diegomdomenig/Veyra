# r2_fc1_growth_accel_sur__acc2

Two-quarter revenue acceleration G4(rev) - G4(rev)[2], unscaled; held 60 sessions from the release (a sustained change, less base noise).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.92 |
| IC t-stat (Newey-West, 10 lags) | 6.04 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0049 / 6.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.67 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.55 |
| residual Sharpe after momentum and reversal | 0.79 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.60 |
| rank IC x 100 | 0.49 | 0.53 |
| IC t-stat | 6.04 | 5.40 |
| P&L t-stat, gross, unsmoothed | 2.67 | 1.83 |
| Sharpe, gross, best-net half-life | 0.72 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.11 |
| best-net half-life | 40 | 20 |
| style R² | 0.40 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.79** | 0.22 | -0.03 | 0.33 |
| unsmoothed (h0) | 0.81 | 0.79 | 0.22 | -0.03 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.13 | 0.01 | -0.02 | 0.01 | -0.07 | 0.57 | 0.02 | 0.09 | 0.19 | -0.20 | -0.21 | -0.10 | -0.06 | 0.16 | 0.40 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.81 | 0.22% | 0.93% | 7.4% |
| 2 | 0.11 | 0.61 | 0.19% | 0.63% | 5.0% |
| 5 | 0.18 | 0.59 | 0.32% | 0.50% | 4.0% |
| 10 | 0.26 | 0.63 | 0.48% | 0.41% | 3.3% |
| 20 | 0.38 | 0.72 | 0.71% | 0.38% | 3.0% |
| 40 | 0.40 | 0.72 | 0.77% | 0.35% | 2.8% |
| 60 | 0.39 | 0.69 | 0.78% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.47 | 0.47 | 0.46 | 0.46 | 0.47 | 0.47 | 0.46 | 0.45 | 0.44 | 0.45 | 0.44 | 0.43 | 0.43 | 0.43 | 0.42 | 0.40 | 0.41 | 0.42 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 3.13 | 2.21 | 3.13 | 2.21 | 2.83 | 2.43 |
| 2013 | 0.46 | 0.79 | -0.42 | 0.79 | -0.42 | 0.68 | 0.21 |
| 2014 | 0.63 | 2.06 | 0.97 | 2.06 | 0.97 | 2.57 | 2.08 |
| 2015 | 0.84 | 1.81 | 1.04 | 1.81 | 1.04 | 1.28 | 0.98 |
| 2016 | 0.38 | -0.40 | -1.36 | -0.40 | -1.36 | -0.17 | -0.54 |
| 2017 | 0.42 | 2.32 | 1.43 | 2.32 | 1.43 | 1.77 | 1.40 |
| 2018 | 0.24 | 0.32 | -0.64 | 0.32 | -0.64 | -1.51 | -1.96 |
| 2019 | 0.39 | 0.56 | -0.19 | 0.56 | -0.19 | 0.08 | -0.24 |
| 2020 | 0.35 | -0.20 | -0.56 | -0.20 | -0.56 | -0.08 | -0.28 |
| 2021 | 0.48 | 0.77 | 0.12 | 0.77 | 0.12 | 1.28 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: -39% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.45% against 1.41%).
- Against the market: long side 1.09% a year (Sharpe 0.84), short side 0.31% (Sharpe 0.27; positive = its names lagged the market); long share 78%. Raw: long 8.96%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.41% | 0.47 | 0.34 |
| mid | 42% | 0.59% | 0.69 | 0.34 |
| high | 29% | 0.41% | 0.49 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CEMP@2012-02-03 | CEMP | -0.049% | -3.5% | 434 |
| NVAX@2004-01-02 | NVAX | 0.046% | 3.3% | 882 |
| SRNE@2013-10-25 | SRNE | 0.044% | 3.1% | 800 |
| IMMU@2004-01-02 |  | 0.040% | 2.9% | 859 |
| NLNK@2011-11-11 | NLNK | 0.039% | 2.8% | 716 |
| PTCT@2013-06-20 | PTCT | -0.039% | -2.8% | 1631 |
| ZONA@2004-01-02 | RPRX | 0.037% | 2.6% | 595 |
| MGNX@2013-10-10 | MGNX | 0.035% | 2.5% | 1568 |
| EXAS@2004-01-02 | EXAS | -0.035% | -2.5% | 1820 |
| UNFI@2004-01-02 | UNFI | -0.035% | -2.5% | 2338 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00142 | 230.9% | 0.3286% | 2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00244 | 130.4% | 0.3184% | 2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00141 | 172.2% | 0.2421% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00140 | 170.8% | 0.2395% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00139 | 151.2% | 0.2101% | 1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00192 | 98.0% | 0.1877% | 1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00104 | 168.1% | -0.1751% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00131 | 130.0% | -0.1705% | -1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00129 | 120.1% | -0.1549% | -1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00130 | 112.2% | -0.1455% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.53 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **55,820**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
