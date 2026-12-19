# r2_pa60_ll_dimson_multilag__ctrl_l1_1530

Control: the 15:30 lag-1 term alone, b_1 x the aggregate's return from the close of t-1 to 15:30 of t (industry + cluster, b_1 from the lags 1-4 fit).

Family PX-A, catalogue idea PA60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.18 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 13% / 11% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 4.34 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 4.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -12.87 |
| Sharpe, net, traded one session later | -1.49 |
| Sharpe, net of the cost model ($100M) | -4.06 |
| annual return, net of 5 bps | -1.94% |
| daily turnover | 17.3% |
| cost-model cost a year | 6.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / -0.47% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 1.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.15 | 1.10 |
| residual Sharpe after momentum and reversal | 1.11 | 1.11 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 1.15 |
| rank IC x 100 | 0.23 | 0.28 |
| IC t-stat | 4.34 | 4.57 |
| P&L t-stat, gross, unsmoothed | 3.93 | 3.63 |
| Sharpe, gross, best-net half-life | 0.29 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.20 | -1.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.15 | **1.11** | 0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 1.15 | 1.11 | 0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | -0.00 | 0.01 | 0.01 | 0.00 | 0.16 | 0.08 | 0.05 | 0.05 | -0.12 | -0.10 | -0.07 | -0.07 | 0.04 | 0.04 | -1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.87 | 1.15 | -15.42% | 16.53% | 131.2% |
| 2 | -6.78 | 1.05 | -8.90% | 10.03% | 79.6% |
| 5 | -4.37 | 0.88 | -5.84% | 6.77% | 53.8% |
| 10 | -3.03 | 0.75 | -4.12% | 4.90% | 38.9% |
| 20 | -2.04 | 0.60 | -2.90% | 3.50% | 27.8% |
| 40 | -1.46 | 0.37 | -2.24% | 2.56% | 20.3% |
| 60 | -1.20 | 0.29 | -1.94% | 2.17% | 17.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.11 | 0.00 | -0.00 | 0.02 | -0.07 | -0.01 | 0.03 | 0.05 | 0.01 | -0.03 | 0.07 | -0.01 | -0.07 | 0.03 | 0.11 | 0.12 | 0.06 | -0.06 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 2.10 | -15.60 | 2.10 | -15.60 | 0.44 | -1.34 |
| 2013 | 0.23 | 1.67 | -18.17 | 1.67 | -18.17 | 1.61 | -0.64 |
| 2014 | 0.38 | 0.75 | -15.39 | 0.75 | -15.39 | -1.21 | -2.30 |
| 2015 | 0.11 | 1.92 | -12.12 | 1.92 | -12.12 | 0.51 | -0.85 |
| 2016 | 0.15 | 0.99 | -12.65 | 0.99 | -12.65 | 0.28 | -1.22 |
| 2017 | 0.38 | 1.06 | -15.31 | 1.06 | -15.31 | -0.01 | -1.67 |
| 2018 | 0.22 | 1.56 | -14.54 | 1.56 | -14.54 | 0.43 | -1.47 |
| 2019 | -0.03 | 0.19 | -14.33 | 0.19 | -14.33 | 1.66 | -0.05 |
| 2020 | 0.24 | 1.25 | -7.58 | 1.25 | -7.58 | 0.42 | -0.75 |
| 2021 | 0.23 | 0.61 | -12.97 | 0.61 | -12.97 | 0.05 | -1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.15

- Top 1% of name-days: 32% of the gross P&L (13% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 1.36% against 1.37%).
- Against the market: long side 1.06% a year (Sharpe 1.22), short side 0.30% (Sharpe 0.36; positive = its names lagged the market); long share 78%. Raw: long 8.94%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.83% | 1.00 | 0.33 |
| mid | 23% | 0.31% | 0.38 | 0.32 |
| high | 16% | 0.22% | 0.32 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.046% | 3.3% | 1251 |
| SNHY@2004-01-02 | HLIO | 0.036% | 2.6% | 2475 |
| ARVN@2018-09-27 | ARVN | 0.035% | 2.6% | 339 |
| PTEN@2004-01-02 | PTEN | -0.034% | -2.5% | 2075 |
| RDFN@2017-07-28 | RDFN | 0.034% | 2.5% | 682 |
| LE@2014-04-07 | LE | 0.033% | 2.4% | 1564 |
| HZNP@2011-07-28 | HZNP | 0.032% | 2.3% | 1833 |
| TLRY@2018-07-19 | TLRY | -0.031% | -2.3% | 450 |
| REGI@2012-01-19 | REGI | -0.031% | -2.3% | 1964 |
| SWN@2004-01-02 | SWN | 0.031% | 2.2% | 1635 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00168 | 168.1% | -0.2817% | -2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00085 | 295.4% | -0.2522% | -1.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00200 | 95.1% | 0.1898% | 1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00154 | 114.4% | 0.1764% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00095 | 170.8% | -0.1628% | -1.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00188 | -84.5% | -0.1590% | -1.2% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00120 | 119.6% | 0.1431% | 1.0% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00229 | -61.3% | -0.1404% | -1.0% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | 0.00233 | 58.6% | 0.1363% | 1.0% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.00291 | 46.3% | 0.1347% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.22 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **90,477**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
