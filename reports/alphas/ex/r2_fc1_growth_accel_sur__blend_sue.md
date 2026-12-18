# r2_fc1_growth_accel_sur__blend_sue

Mean of the centred ranks of the unscaled revenue acceleration and the revenue SUE (each held 60 sessions): growth surprise and its change together.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -75% / 12% / -15% |
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 2.27 |
| IC t-stat (Newey-West, 10 lags) | 6.75 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 6.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.58 |
| residual Sharpe after momentum and reversal | 0.66 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.60 |
| rank IC x 100 | 0.76 | 0.82 |
| IC t-stat | 6.75 | 6.48 |
| P&L t-stat, gross, unsmoothed | 2.24 | 1.79 |
| Sharpe, gross, best-net half-life | 0.57 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.22 |
| best-net half-life | 40 | 40 |
| style R² | 0.70 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.66** | 0.36 | 0.02 | 0.58 |
| unsmoothed (h0) | 0.73 | 0.66 | 0.36 | 0.02 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.15 | 0.18 | 0.03 | -0.03 | 0.04 | 0.71 | -0.07 | 0.44 | 0.12 | -0.41 | -0.41 | -0.28 | -0.29 | 0.49 | 0.70 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.73 | 0.37% | 0.95% | 7.6% |
| 2 | 0.19 | 0.60 | 0.41% | 0.66% | 5.2% |
| 5 | 0.21 | 0.55 | 0.48% | 0.54% | 4.3% |
| 10 | 0.25 | 0.54 | 0.59% | 0.44% | 3.5% |
| 20 | 0.32 | 0.58 | 0.82% | 0.40% | 3.1% |
| 40 | 0.35 | 0.57 | 0.93% | 0.35% | 2.8% |
| 60 | 0.34 | 0.55 | 0.95% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.74 | 0.74 | 0.74 | 0.74 | 0.74 | 0.73 | 0.71 | 0.70 | 0.68 | 0.70 | 0.69 | 0.68 | 0.66 | 0.66 | 0.66 | 0.66 | 0.66 | 0.67 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 1.21 | 0.36 | 1.21 | 0.36 | 1.84 | 1.47 |
| 2013 | 0.56 | 0.52 | -0.49 | 0.52 | -0.49 | -0.05 | -0.48 |
| 2014 | 0.56 | 1.25 | 0.27 | 1.25 | 0.27 | 2.22 | 1.81 |
| 2015 | 1.27 | 2.11 | 1.54 | 2.11 | 1.54 | 1.68 | 1.44 |
| 2016 | 0.05 | -1.25 | -1.84 | -1.25 | -1.84 | -1.44 | -1.66 |
| 2017 | 1.16 | 2.46 | 1.68 | 2.46 | 1.68 | 2.33 | 2.04 |
| 2018 | 1.10 | 1.82 | 1.03 | 1.82 | 1.03 | 0.80 | 0.49 |
| 2019 | 0.65 | 0.33 | -0.26 | 0.33 | -0.26 | -0.30 | -0.55 |
| 2020 | 0.79 | 0.31 | -0.01 | 0.31 | -0.01 | 0.33 | 0.19 |
| 2021 | 1.08 | 0.70 | 0.20 | 0.70 | 0.20 | 0.63 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: -75% of the gross P&L (12% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.60% against 1.57%).
- Against the market: long side 1.36% a year (Sharpe 0.97), short side 0.21% (Sharpe 0.19; positive = its names lagged the market); long share 86%. Raw: long 9.23%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.55% | 0.67 | 0.33 |
| mid | 51% | 0.81% | 0.83 | 0.33 |
| high | 14% | 0.21% | 0.20 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.075% | -4.8% | 2017 |
| TLRY@2018-07-19 | TLRY | -0.036% | -2.3% | 553 |
| ONCE@2015-01-30 |  | -0.032% | -2.0% | 900 |
| ATRO@2004-01-02 | ATRO | -0.031% | -2.0% | 1749 |
| TSLA@2010-06-29 | TSLA | 0.031% | 2.0% | 2373 |
| UNFI@2004-01-02 | UNFI | -0.031% | -2.0% | 2338 |
| MRO@2004-01-02 | MRO | 0.031% | 2.0% | 2293 |
| BE@2018-07-25 | BE | -0.030% | -1.9% | 489 |
| BBBY@2004-01-02 | BBBY | -0.030% | -1.9% | 2327 |
| BLNK@2018-02-14 | BLNK | -0.030% | -1.9% | 295 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00178 | 134.8% | -0.2396% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00144 | 140.1% | 0.2021% | 1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00191 | 103.9% | -0.1988% | -1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00196 | 98.0% | 0.1922% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 230.9% | 0.1864% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00099 | 168.1% | -0.1667% | -1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00140 | 114.4% | 0.1602% | 1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00159 | 97.6% | 0.1557% | 1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00167 | 92.7% | -0.1550% | -1.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00224 | 67.9% | -0.1524% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.83 | 0.80 |

## Trials

Trials in this window, every evaluation counted: **12,084**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
