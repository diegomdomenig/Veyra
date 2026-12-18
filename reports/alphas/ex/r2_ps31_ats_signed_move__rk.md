# r2_ps31_ats_signed_move__rk

PS31 main with g = 3 R(tsz) (rank shape, as the trade-size-split variants).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 127% / 12% / 34% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.83 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.25 |
| Sharpe, net, traded one session later | -1.03 |
| Sharpe, net of the cost model ($100M) | -2.43 |
| annual return, net of 5 bps | -1.38% |
| daily turnover | 11.7% |
| cost-model cost a year | 4.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / -0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.37 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.44 | 0.33 |
| residual Sharpe after momentum and reversal | 0.40 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.18 |
| rank IC x 100 | -0.02 | -0.07 |
| IC t-stat | -0.52 | -1.31 |
| P&L t-stat, gross, unsmoothed | 1.32 | 1.04 |
| Sharpe, gross, best-net half-life | 0.21 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.83 | -0.48 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.40** | 0.02 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.44 | 0.40 | 0.02 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.05 | 0.38 | -0.03 | -0.07 | 0.20 | 0.37 | -0.09 | 0.14 | 0.08 | -0.19 | -0.10 | -0.25 | -0.13 | 0.20 | 0.30 | -1.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.25 | 0.44 | -10.71% | 10.96% | 87.0% |
| 2 | -4.94 | 0.36 | -6.07% | 6.26% | 49.7% |
| 5 | -3.33 | 0.27 | -4.25% | 4.35% | 34.5% |
| 10 | -2.44 | 0.18 | -3.21% | 3.20% | 25.4% |
| 20 | -1.75 | 0.10 | -2.44% | 2.34% | 18.6% |
| 40 | -1.14 | 0.14 | -1.76% | 1.73% | 13.7% |
| 60 | -0.83 | 0.21 | -1.38% | 1.48% | 11.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.08 | -0.04 | -0.06 | -0.02 | -0.03 | -0.04 | -0.04 | -0.08 | -0.01 | -0.05 | -0.02 | -0.08 | -0.06 | -0.08 | -0.01 | 0.03 | 0.01 | -0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | -1.16 | -13.98 | -1.16 | -13.98 | -1.16 | -2.24 |
| 2013 | 0.10 | 0.68 | -12.17 | 0.68 | -12.17 | 0.12 | -1.36 |
| 2014 | -0.15 | -0.73 | -11.72 | -0.73 | -11.72 | -0.28 | -1.44 |
| 2015 | -0.11 | 0.01 | -10.71 | 0.01 | -10.71 | -0.54 | -1.87 |
| 2016 | 0.20 | 1.78 | -7.61 | 1.78 | -7.61 | 0.89 | -0.25 |
| 2017 | 0.22 | 1.99 | -9.98 | 1.99 | -9.98 | 0.68 | -0.60 |
| 2018 | 0.06 | 0.68 | -11.45 | 0.68 | -11.45 | 0.93 | -0.19 |
| 2019 | -0.21 | -0.48 | -11.68 | -0.48 | -11.68 | -0.64 | -1.78 |
| 2020 | 0.04 | 0.69 | -5.02 | 0.69 | -5.02 | 0.19 | -0.59 |
| 2021 | -0.09 | 0.52 | -8.19 | 0.52 | -8.19 | 1.30 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: 127% of the gross P&L (12% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.28% against 0.51%).
- Against the market: long side 0.29% a year (Sharpe 0.40), short side 0.21% (Sharpe 0.33; positive = its names lagged the market); long share 58%. Raw: long 8.18%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.02% | -0.02 | 0.35 |
| mid | 53% | 0.27% | 0.37 | 0.33 |
| high | 51% | 0.26% | 0.42 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.042% | -8.3% | 1593 |
| PBYI@2012-10-19 | PBYI | 0.039% | 7.8% | 1949 |
| ICPT@2012-10-11 | ICPT | 0.033% | 6.5% | 2011 |
| RETA@2016-05-26 | RETA | 0.032% | 6.3% | 835 |
| AAOI@2013-09-26 | AAOI | 0.032% | 6.2% | 1551 |
| BLUE@2013-06-19 | BLUE | 0.029% | 5.7% | 1866 |
| FLXN@2014-02-12 |  | 0.027% | 5.4% | 1229 |
| HTI@2004-11-01 | HALO | 0.025% | 4.9% | 2517 |
| CONN@2004-01-02 | CONN | -0.023% | -4.6% | 1968 |
| RTRX@2014-01-10 | TVTX | 0.023% | 4.6% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00080 | 295.4% | 0.2355% | 4.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00083 | 281.1% | 0.2344% | 4.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00108 | 193.5% | -0.2096% | -4.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 230.9% | 0.1793% | 3.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00086 | 168.1% | -0.1452% | -2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00080 | 172.2% | 0.1382% | 2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00091 | 146.0% | 0.1328% | 2.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00085 | 124.5% | 0.1064% | 2.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00075 | 140.1% | -0.1054% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00077 | 134.8% | 0.1042% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.06 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **27,470**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
