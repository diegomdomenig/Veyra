# r2_fc1_growth_accel_sur__acc2_blend_sue

Mean of the centred ranks of __acc2 and the revenue SUE (each held 60 sessions).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -57% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0083 |
| IC information ratio, annualised | 2.39 |
| IC t-stat (Newey-West, 10 lags) | 7.26 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0083 / 7.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.21% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / 0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.55 |
| residual Sharpe after momentum and reversal | 0.81 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.61 |
| rank IC x 100 | 0.83 | 0.89 |
| IC t-stat | 7.26 | 6.76 |
| P&L t-stat, gross, unsmoothed | 2.55 | 1.79 |
| Sharpe, gross, best-net half-life | 0.73 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.28 |
| best-net half-life | 20 | 20 |
| style R² | 0.67 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.81** | 0.41 | 0.00 | 0.63 |
| unsmoothed (h0) | 0.79 | 0.81 | 0.41 | 0.00 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.16 | 0.16 | 0.01 | -0.02 | 0.02 | 0.71 | -0.05 | 0.39 | 0.14 | -0.39 | -0.38 | -0.25 | -0.25 | 0.45 | 0.67 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.79 | 0.69% | 0.92% | 7.3% |
| 2 | 0.32 | 0.68 | 0.76% | 0.61% | 4.8% |
| 5 | 0.39 | 0.69 | 0.93% | 0.48% | 3.8% |
| 10 | 0.44 | 0.70 | 1.07% | 0.39% | 3.1% |
| 20 | 0.49 | 0.73 | 1.21% | 0.35% | 2.8% |
| 40 | 0.47 | 0.69 | 1.22% | 0.32% | 2.6% |
| 60 | 0.45 | 0.67 | 1.21% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.83 | 0.83 | 0.83 | 0.83 | 0.83 | 0.84 | 0.83 | 0.81 | 0.79 | 0.78 | 0.79 | 0.79 | 0.78 | 0.77 | 0.76 | 0.75 | 0.75 | 0.75 | 0.77 | 0.74 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | 2.24 | 1.46 | 2.24 | 1.46 | 2.19 | 1.80 |
| 2013 | 0.44 | -0.08 | -1.09 | -0.08 | -1.09 | -0.07 | -0.52 |
| 2014 | 0.85 | 2.09 | 1.14 | 2.09 | 1.14 | 2.45 | 2.00 |
| 2015 | 1.32 | 1.81 | 1.30 | 1.81 | 1.30 | 1.71 | 1.47 |
| 2016 | 0.08 | -1.44 | -2.01 | -1.44 | -2.01 | -1.24 | -1.50 |
| 2017 | 1.29 | 3.31 | 2.57 | 3.31 | 2.57 | 2.90 | 2.58 |
| 2018 | 1.00 | 1.76 | 1.01 | 1.76 | 1.01 | 0.87 | 0.52 |
| 2019 | 0.66 | 0.20 | -0.33 | 0.20 | -0.33 | -0.11 | -0.37 |
| 2020 | 0.93 | 0.30 | 0.05 | 0.30 | 0.05 | 0.43 | 0.28 |
| 2021 | 1.04 | 0.87 | 0.33 | 0.87 | 0.33 | 0.73 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: -57% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.99% against 1.86%).
- Against the market: long side 1.51% a year (Sharpe 0.98), short side 0.35% (Sharpe 0.30; positive = its names lagged the market); long share 81%. Raw: long 9.38%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.55% | 0.60 | 0.32 |
| mid | 52% | 0.98% | 0.92 | 0.33 |
| high | 18% | 0.34% | 0.30 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.089% | -4.8% | 2017 |
| CEMP@2012-02-03 | CEMP | -0.040% | -2.1% | 434 |
| SGMS@2004-01-02 | SGMS | -0.039% | -2.1% | 2247 |
| UNFI@2004-01-02 | UNFI | -0.038% | -2.0% | 2338 |
| ZGNX@2010-11-23 | ZGNX | 0.035% | 1.9% | 824 |
| SRNE@2013-10-25 | SRNE | 0.032% | 1.7% | 800 |
| RUBI@2014-04-02 | MGNI | 0.031% | 1.7% | 842 |
| GPAC@2015-10-29 | PRPL | 0.031% | 1.6% | 413 |
| IMMU@2004-01-02 |  | 0.030% | 1.6% | 859 |
| PCYC@2004-01-02 |  | 0.030% | 1.6% | 693 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00265 | 103.9% | -0.2754% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00155 | 172.2% | 0.2676% | 1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00192 | 134.8% | -0.2583% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 230.9% | 0.2004% | 1.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00195 | 98.0% | 0.1909% | 1.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00260 | 67.9% | -0.1762% | -0.9% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00282 | -60.0% | 0.1690% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00129 | 130.4% | 0.1677% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00178 | 92.7% | -0.1654% | -0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00095 | 168.1% | -0.1601% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.90 | 0.87 |

## Trials

Trials in this window, every evaluation counted: **55,862**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
