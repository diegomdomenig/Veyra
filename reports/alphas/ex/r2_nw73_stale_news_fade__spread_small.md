# r2_nw73_stale_news_fade__spread_small

Post-hoc: as __spread, small half only.

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 97% / 14% / 88% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.55 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.81 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -2.81 |
| annual return, net of 5 bps | 1.43% |
| daily turnover | 18.8% |
| cost-model cost a year | 24.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.68% / 2.34% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.67 |
| residual Sharpe after momentum and reversal | 0.65 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.62 |
| rank IC x 100 | 0.04 | 0.07 |
| IC t-stat | 0.55 | 1.04 |
| P&L t-stat, gross, unsmoothed | 1.81 | 2.04 |
| Sharpe, gross, best-net half-life | 0.57 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.25 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.65** | -0.07 | -0.18 | 0.01 |
| unsmoothed (h0) | 0.59 | 0.65 | -0.07 | -0.18 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.03 | -0.00 | -0.01 | 0.00 | 0.02 | -0.03 | 0.03 | -0.03 | 0.01 | 0.01 | 0.01 | 0.00 | -0.01 | -0.01 | 0.01 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.59 | -1.77% | 7.80% | 61.9% |
| 2 | -0.11 | 0.37 | -0.95% | 3.94% | 31.3% |
| 5 | 0.20 | 0.57 | 1.43% | 2.37% | 18.8% |
| 10 | -0.05 | 0.25 | -0.28% | 1.43% | 11.3% |
| 20 | -0.15 | 0.12 | -0.67% | 0.93% | 7.4% |
| 40 | -0.16 | 0.10 | -0.59% | 0.70% | 5.6% |
| 60 | -0.15 | 0.10 | -0.54% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.01 | -0.01 | -0.01 | -0.05 | 0.05 | 0.02 | 0.03 | 0.08 | 0.06 | 0.02 | 0.04 | 0.04 | 0.04 | -0.06 | -0.01 | 0.06 | 0.03 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 1.81 | 0.89 | 1.81 | 0.89 | 1.83 | 1.42 |
| 2013 | 0.27 | 0.31 | -0.58 | 0.31 | -0.58 | 0.63 | 0.09 |
| 2014 | -0.07 | 0.65 | -0.59 | 0.65 | -0.59 | -0.63 | -1.20 |
| 2015 | 0.09 | -0.43 | -1.39 | -0.43 | -1.39 | -0.37 | -0.90 |
| 2016 | 0.10 | 0.42 | -0.31 | 0.42 | -0.31 | 0.15 | -0.21 |
| 2017 | 0.10 | 1.66 | 0.99 | 1.66 | 0.99 | 0.42 | 0.12 |
| 2018 | -0.38 | -1.16 | -1.82 | -1.16 | -1.82 | 0.05 | -0.29 |
| 2019 | -0.54 | -0.41 | -1.02 | -0.41 | -1.02 | 1.90 | 1.66 |
| 2020 | 0.42 | 1.12 | 0.61 | 1.12 | 0.61 | 0.49 | 0.20 |
| 2021 | -0.21 | 1.07 | 0.31 | 1.07 | 0.31 | 0.80 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: 97% of the gross P&L (14% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 5.16% against 6.18%).
- Against the market: long side 3.47% a year (Sharpe 0.40), short side 2.73% (Sharpe 0.31; positive = its names lagged the market); long share 56%. Raw: long 7.55%, short -1.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.34% | 0.05 | 0.30 |
| mid | 72% | 4.48% | 0.59 | 0.30 |
| high | 22% | 1.37% | 0.34 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDUS@2014-06-06 | RDUS | 0.810% | 13.1% | 117 |
| ITEK@2015-02-18 | RCKT | 0.688% | 11.1% | 17 |
| HTI@2004-11-01 | HALO | 0.633% | 10.2% | 162 |
| CEMP@2012-02-03 | CEMP | 0.516% | 8.3% | 64 |
| OMER@2009-10-08 | OMER | 0.514% | 8.3% | 126 |
| OAS@2010-06-17 | OAS | 0.487% | 7.9% | 27 |
| RETA@2016-05-26 | RETA | 0.481% | 7.8% | 22 |
| RVNC@2014-02-06 | RVNC | 0.467% | 7.6% | 45 |
| ICPT@2012-10-11 | ICPT | 0.452% | 7.3% | 77 |
| ZYNE@2015-08-05 | ZYNE | 0.417% | 6.7% | 36 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.05834 | 83.4% | 4.8648% | 7.9% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.12109 | -35.5% | 4.2990% | 7.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.03490 | 121.7% | 4.2457% | 6.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.04133 | 99.8% | -4.1239% | -6.7% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.08941 | 45.9% | -4.1047% | -6.6% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.07834 | 52.1% | 4.0824% | 6.6% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.14975 | 26.4% | 3.9478% | 6.4% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | -0.07116 | 53.0% | -3.7702% | -6.1% |  |
| 2021-10-01 | OMER@2009-10-08 | OMER | -0.09859 | -38.1% | 3.7535% | 6.1% |  |
| 2016-07-08 | CCw@2015-06-19 | CC | -0.21963 | 17.1% | -3.7498% | -6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.16 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **84,275**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
