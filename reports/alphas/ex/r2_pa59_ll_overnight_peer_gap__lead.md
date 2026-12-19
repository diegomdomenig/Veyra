# r2_pa59_ll_overnight_peer_gap__lead

PA59 (ON-t) with PA57's industry leaders (top 30% of an sic2 by dollar volume, leave-one-out) as the peers.

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 4.06 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 4.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.04 |
| Sharpe, net, traded one session later | -1.09 |
| Sharpe, net of the cost model ($100M) | -2.29 |
| annual return, net of 5 bps | -2.45% |
| daily turnover | 13.0% |
| cost-model cost a year | 4.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.28% / -0.28% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.32 |
| residual Sharpe after momentum and reversal | 0.49 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.34 |
| rank IC x 100 | 0.38 | 0.39 |
| IC t-stat | 4.06 | 3.56 |
| P&L t-stat, gross, unsmoothed | 1.36 | 0.96 |
| Sharpe, gross, best-net half-life | -0.23 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.01 | -0.71 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.49** | -0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.49 | 0.49 | -0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.12 | -0.17 | -0.02 | 0.05 | -0.07 | -0.66 | -0.10 | -0.34 | -0.20 | 0.29 | 0.32 | 0.25 | 0.27 | -0.28 | 0.53 | -1.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.04 | 0.49 | -15.95% | 16.56% | 131.4% |
| 2 | -5.02 | 0.14 | -9.43% | 9.44% | 74.9% |
| 5 | -3.43 | -0.12 | -6.62% | 6.14% | 48.7% |
| 10 | -2.44 | -0.20 | -4.92% | 4.26% | 33.8% |
| 20 | -1.70 | -0.24 | -3.69% | 2.91% | 23.1% |
| 40 | -1.20 | -0.25 | -2.83% | 2.00% | 15.9% |
| 60 | -1.01 | -0.23 | -2.45% | 1.63% | 13.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.02 | -0.03 | 0.08 | -0.13 | -0.09 | -0.18 | -0.17 | -0.07 | -0.01 | -0.13 | -0.08 | 0.11 | 0.06 | -0.26 | -0.14 | -0.16 | 0.02 | -0.03 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | -0.43 | -15.12 | -0.43 | -15.12 | 0.81 | -0.52 |
| 2013 | 0.18 | -1.56 | -18.23 | -1.56 | -18.23 | -0.79 | -2.13 |
| 2014 | 0.80 | 1.05 | -12.74 | 1.05 | -12.74 | 0.72 | -0.41 |
| 2015 | 0.86 | 1.12 | -10.19 | 1.12 | -10.19 | -1.13 | -1.82 |
| 2016 | 0.72 | 1.98 | -9.24 | 1.98 | -9.24 | 1.58 | 0.63 |
| 2017 | 0.69 | 2.64 | -10.23 | 2.64 | -10.23 | -0.05 | -1.13 |
| 2018 | 0.13 | 0.28 | -12.13 | 0.28 | -12.13 | 1.72 | 0.61 |
| 2019 | 0.16 | 0.65 | -10.64 | 0.65 | -10.64 | 0.59 | -0.36 |
| 2020 | 0.49 | 0.09 | -4.66 | 0.09 | -4.66 | -1.68 | -2.12 |
| 2021 | -0.21 | -0.17 | -8.42 | -0.17 | -8.42 | -1.19 | -1.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: -72% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.88% against 0.86%).
- Against the market: long side 0.68% a year (Sharpe 0.68), short side 0.17% (Sharpe 0.16; positive = its names lagged the market); long share 80%. Raw: long 8.57%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.22% | 0.21 | 0.34 |
| mid | 52% | 0.45% | 0.45 | 0.32 |
| high | 23% | 0.20% | 0.22 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | -0.040% | -4.6% | 2517 |
| ACAD@2004-05-27 | ACAD | -0.039% | -4.5% | 2113 |
| ZGNX@2010-11-23 | ZGNX | 0.037% | 4.3% | 1448 |
| IMMU@2004-01-02 | IMMU | 0.034% | 3.9% | 778 |
| GIII@2004-01-02 | GIII | 0.033% | 3.8% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.032% | 3.7% | 1742 |
| WATT@2014-03-28 | WATT | 0.031% | 3.6% | 543 |
| TRUP@2014-07-18 | TRUP | -0.031% | -3.6% | 820 |
| WPXw@2011-12-12 |  | -0.029% | -3.4% | 1828 |
| OMER@2009-10-08 | OMER | -0.028% | -3.3% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00165 | 172.2% | 0.2838% | 3.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00195 | 124.5% | 0.2427% | 2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00118 | 170.8% | -0.2023% | -2.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00160 | 99.8% | 0.1596% | 1.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00137 | 108.0% | 0.1476% | 1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00046 | 295.4% | -0.1363% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00074 | 168.1% | 0.1247% | 1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00100 | 120.1% | 0.1199% | 1.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00111 | 106.0% | -0.1173% | -1.4% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00156 | 70.0% | -0.1092% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.30 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **87,999**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
