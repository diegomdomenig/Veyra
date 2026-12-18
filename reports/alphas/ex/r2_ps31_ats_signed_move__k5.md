# r2_ps31_ats_signed_move__k5

PS31 main with k = 5.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 144% / 12% / 26% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.73 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.13 |
| Sharpe, net, traded one session later | -0.78 |
| Sharpe, net of the cost model ($100M) | -1.90 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 10.4% |
| cost-model cost a year | 3.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.00% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.39 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.40 | 0.32 |
| residual Sharpe after momentum and reversal | 0.41 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.15 |
| rank IC x 100 | -0.03 | -0.09 |
| IC t-stat | -0.73 | -1.68 |
| P&L t-stat, gross, unsmoothed | 1.24 | 1.06 |
| Sharpe, gross, best-net half-life | 0.28 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.41** | 0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.41 | 0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | 0.36 | -0.02 | -0.07 | 0.15 | 0.47 | -0.03 | 0.20 | 0.13 | -0.23 | -0.15 | -0.29 | -0.16 | 0.22 | 0.37 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.13 | 0.40 | -9.70% | 9.94% | 78.8% |
| 2 | -4.16 | 0.32 | -5.28% | 5.43% | 43.1% |
| 5 | -2.83 | 0.22 | -3.73% | 3.78% | 30.0% |
| 10 | -2.09 | 0.15 | -2.84% | 2.79% | 22.2% |
| 20 | -1.47 | 0.10 | -2.15% | 2.05% | 16.2% |
| 40 | -0.87 | 0.20 | -1.44% | 1.52% | 12.1% |
| 60 | -0.58 | 0.28 | -1.04% | 1.30% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.07 | -0.03 | -0.03 | -0.04 | -0.05 | -0.03 | -0.04 | -0.08 | -0.03 | -0.06 | -0.04 | -0.09 | -0.06 | -0.08 | -0.03 | 0.02 | 0.04 | 0.00 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.70 | -12.16 | -0.70 | -12.16 | -0.42 | -1.57 |
| 2013 | 0.06 | 0.21 | -11.43 | 0.21 | -11.43 | 0.27 | -1.02 |
| 2014 | -0.19 | -0.74 | -11.00 | -0.74 | -11.00 | 0.44 | -0.30 |
| 2015 | -0.14 | -0.09 | -9.86 | -0.09 | -9.86 | 0.02 | -1.20 |
| 2016 | 0.17 | 1.62 | -6.56 | 1.62 | -6.56 | 0.40 | -0.60 |
| 2017 | 0.18 | 1.97 | -8.87 | 1.97 | -8.87 | 0.37 | -0.66 |
| 2018 | 0.03 | 0.56 | -10.13 | 0.56 | -10.13 | 1.03 | 0.10 |
| 2019 | -0.20 | -0.33 | -10.29 | -0.33 | -10.29 | -0.93 | -1.83 |
| 2020 | 0.01 | 0.57 | -4.38 | 0.57 | -4.38 | 0.13 | -0.50 |
| 2021 | -0.05 | 0.59 | -6.92 | 0.59 | -6.92 | 1.10 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 144% of the gross P&L (12% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.21% against 0.48%).
- Against the market: long side 0.27% a year (Sharpe 0.34), short side 0.21% (Sharpe 0.33; positive = its names lagged the market); long share 56%. Raw: long 8.15%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.09% | 0.13 | 0.35 |
| mid | 38% | 0.18% | 0.25 | 0.34 |
| high | 42% | 0.20% | 0.33 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.039% | 8.1% | 1947 |
| ITCI@2014-01-31 | ITCI | -0.034% | -7.1% | 1591 |
| AAOI@2013-09-26 | AAOI | 0.033% | 6.8% | 1549 |
| RETA@2016-05-26 | RETA | 0.032% | 6.7% | 833 |
| BLUE@2013-06-19 | BLUE | 0.029% | 5.9% | 1864 |
| ICPT@2012-10-11 | ICPT | 0.028% | 5.8% | 2009 |
| RRC@2004-01-02 | RRC | -0.027% | -5.5% | 2326 |
| FLXN@2014-02-12 |  | 0.027% | 5.5% | 1227 |
| UNT@2004-01-02 | UNT | -0.026% | -5.4% | 1929 |
| NKTR@2004-01-02 | NKTR | 0.026% | 5.4% | 2512 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 230.9% | 0.2302% | 4.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00078 | 281.1% | 0.2199% | 4.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00073 | 295.4% | 0.2162% | 4.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00108 | 193.5% | -0.2086% | -4.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00096 | 172.2% | 0.1661% | 3.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00079 | 168.1% | -0.1322% | -2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00088 | 146.0% | 0.1283% | 2.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00088 | 134.8% | 0.1182% | 2.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00093 | 124.5% | 0.1156% | 2.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00109 | 99.8% | -0.1085% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.07 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **27,232**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
