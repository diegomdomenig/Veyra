# r2_ps31_ats_signed_move

Sum over the last 3 days (to t-1) of 2^-j z clip(tsz, +-1.5): follow a move made in larger trades than usual (dollars per trade from the daily bar against its 63-session median, cross-sectional median removed), fade one made in smaller trades (catalogue main, k = 3).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 163% / 12% / 42% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.70 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.74 |
| Sharpe, net, traded one session later | -0.88 |
| Sharpe, net of the cost model ($100M) | -2.25 |
| annual return, net of 5 bps | -1.22% |
| daily turnover | 11.6% |
| cost-model cost a year | 4.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.40 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.38 | 0.27 |
| residual Sharpe after momentum and reversal | 0.36 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.19 |
| rank IC x 100 | -0.03 | -0.08 |
| IC t-stat | -0.70 | -1.66 |
| P&L t-stat, gross, unsmoothed | 1.14 | 0.87 |
| Sharpe, gross, best-net half-life | 0.28 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.36** | 0.02 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.38 | 0.36 | 0.02 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | 0.37 | -0.03 | -0.08 | 0.18 | 0.44 | -0.06 | 0.17 | 0.11 | -0.22 | -0.15 | -0.27 | -0.16 | 0.21 | 0.35 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.74 | 0.38 | -10.37% | 10.56% | 83.8% |
| 2 | -4.70 | 0.36 | -5.95% | 6.15% | 48.8% |
| 5 | -3.15 | 0.29 | -4.16% | 4.29% | 34.0% |
| 10 | -2.30 | 0.21 | -3.13% | 3.16% | 25.1% |
| 20 | -1.61 | 0.15 | -2.34% | 2.31% | 18.3% |
| 40 | -1.00 | 0.21 | -1.63% | 1.71% | 13.6% |
| 60 | -0.70 | 0.28 | -1.22% | 1.46% | 11.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.07 | -0.02 | -0.04 | -0.02 | -0.04 | -0.04 | -0.03 | -0.07 | -0.02 | -0.06 | -0.02 | -0.09 | -0.07 | -0.09 | -0.02 | 0.03 | 0.03 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -1.23 | -13.37 | -1.23 | -13.37 | -1.09 | -2.09 |
| 2013 | 0.06 | 0.33 | -11.83 | 0.33 | -11.83 | 0.19 | -1.25 |
| 2014 | -0.14 | -0.50 | -11.27 | -0.50 | -11.27 | -0.12 | -1.31 |
| 2015 | -0.17 | -0.22 | -10.55 | -0.22 | -10.55 | -0.21 | -1.53 |
| 2016 | 0.17 | 1.51 | -7.39 | 1.51 | -7.39 | 0.60 | -0.51 |
| 2017 | 0.19 | 1.89 | -9.60 | 1.89 | -9.60 | 0.73 | -0.45 |
| 2018 | 0.03 | 0.57 | -11.11 | 0.57 | -11.11 | 1.24 | 0.21 |
| 2019 | -0.18 | -0.22 | -10.99 | -0.22 | -10.99 | -0.63 | -1.68 |
| 2020 | 0.02 | 0.56 | -4.68 | 0.56 | -4.68 | 0.28 | -0.43 |
| 2021 | -0.05 | 0.67 | -7.38 | 0.67 | -7.38 | 1.24 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 163% of the gross P&L (12% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.20% against 0.45%).
- Against the market: long side 0.27% a year (Sharpe 0.35), short side 0.18% (Sharpe 0.27; positive = its names lagged the market); long share 61%. Raw: long 8.16%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.02% | -0.02 | 0.35 |
| mid | 45% | 0.20% | 0.28 | 0.34 |
| high | 59% | 0.26% | 0.43 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.043% | 9.6% | 1949 |
| ITCI@2014-01-31 | ITCI | -0.041% | -9.1% | 1593 |
| RETA@2016-05-26 | RETA | 0.034% | 7.5% | 835 |
| AAOI@2013-09-26 | AAOI | 0.032% | 7.2% | 1551 |
| ICPT@2012-10-11 | ICPT | 0.032% | 7.1% | 2011 |
| BLUE@2013-06-19 | BLUE | 0.030% | 6.7% | 1866 |
| ESPR@2013-06-26 | ESPR | 0.029% | 6.4% | 1760 |
| NKTR@2004-01-02 | NKTR | 0.027% | 5.9% | 2514 |
| FLXN@2014-02-12 |  | 0.026% | 5.9% | 1229 |
| SEAS@2013-04-19 | SEAS | -0.024% | -5.3% | 1930 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00080 | 295.4% | 0.2375% | 5.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00102 | 230.9% | 0.2352% | 5.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00080 | 281.1% | 0.2243% | 5.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2074% | -4.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00089 | 172.2% | 0.1540% | 3.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00079 | 168.1% | -0.1333% | -3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00086 | 146.0% | 0.1251% | 2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00086 | 134.8% | 0.1155% | 2.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00088 | 124.5% | 0.1093% | 2.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00075 | 140.1% | -0.1054% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.08 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **26,798**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
