# r2_pr58_liq_shock__dv126_xpx

As __dv63_xpx with a 126-session current window (plateau).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.80 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.35 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.39 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.73% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.77 |
| residual Sharpe after momentum and reversal | 0.89 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.70 |
| rank IC x 100 | 0.09 | -0.08 |
| IC t-stat | 1.35 | -0.95 |
| P&L t-stat, gross, unsmoothed | 2.39 | 2.29 |
| Sharpe, gross, best-net half-life | 0.76 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.40 |
| best-net half-life | 40 | 10 |
| style R² | 0.17 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.89** | -0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.79 | 0.89 | -0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.08 | 0.16 | -0.00 | -0.03 | 0.26 | 0.05 | 0.04 | 0.02 | 0.14 | 0.07 | 0.01 | -0.10 | -0.01 | 0.02 | 0.17 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.79 | 0.30% | 0.52% | 4.1% |
| 2 | 0.27 | 0.75 | 0.36% | 0.40% | 3.2% |
| 5 | 0.27 | 0.73 | 0.36% | 0.36% | 2.9% |
| 10 | 0.28 | 0.73 | 0.37% | 0.34% | 2.7% |
| 20 | 0.31 | 0.74 | 0.40% | 0.32% | 2.5% |
| 40 | 0.34 | 0.76 | 0.45% | 0.31% | 2.4% |
| 60 | 0.32 | 0.73 | 0.43% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.08 | 0.09 | 0.08 | 0.08 | 0.09 | 0.09 | 0.10 | 0.10 | 0.09 | 0.10 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.66 | -0.06 | 0.66 | -0.06 | 0.34 | -0.15 |
| 2013 | 0.05 | 0.28 | -0.42 | 0.28 | -0.42 | 0.60 | 0.13 |
| 2014 | 0.19 | 1.24 | 0.62 | 1.24 | 0.62 | 1.03 | 0.61 |
| 2015 | -0.20 | -0.48 | -0.99 | -0.48 | -0.99 | -1.14 | -1.55 |
| 2016 | 0.08 | 1.02 | 0.32 | 1.02 | 0.32 | 1.60 | 1.10 |
| 2017 | 0.15 | 0.50 | -0.16 | 0.50 | -0.16 | -0.26 | -0.67 |
| 2018 | -0.06 | 0.90 | 0.24 | 0.90 | 0.24 | 0.95 | 0.50 |
| 2019 | 0.23 | 0.80 | 0.19 | 0.80 | 0.19 | 1.65 | 1.22 |
| 2020 | 0.10 | 1.58 | 1.11 | 1.58 | 1.11 | 2.01 | 1.59 |
| 2021 | 0.28 | 1.16 | 0.77 | 1.16 | 0.77 | 0.75 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 22% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.05% against 1.08%).
- Against the market: long side 0.46% a year (Sharpe 0.58), short side 0.66% (Sharpe 0.71; positive = its names lagged the market); long share 41%. Raw: long 8.29%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.25% | -0.18 | 0.36 |
| mid | 61% | 0.65% | 0.67 | 0.34 |
| high | 62% | 0.67% | 0.77 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WRLD@2004-01-02 | WRLD | -0.039% | -3.6% | 2517 |
| GME@2004-01-02 | GME | 0.037% | 3.5% | 2285 |
| NFLX@2004-01-02 | NFLX | -0.036% | -3.3% | 2517 |
| MNK@2013-07-01 | MNK | 0.033% | 3.1% | 1251 |
| MGNX@2013-10-10 | MGNX | -0.033% | -3.0% | 1742 |
| STMP@2004-01-02 |  | -0.031% | -2.9% | 2475 |
| CCXI@2012-02-08 | CCXI | 0.029% | 2.7% | 483 |
| AEGR@2010-10-22 | AEGR | 0.029% | 2.7% | 817 |
| ZONA@2004-01-02 | RPRX | 0.028% | 2.6% | 674 |
| IMGN@2004-01-02 | IMGN | 0.028% | 2.6% | 1508 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00125 | 230.9% | -0.2876% | -2.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00140 | 168.1% | -0.2358% | -2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00075 | 281.1% | 0.2105% | 2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00136 | 151.2% | -0.2056% | -1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00091 | 170.8% | -0.1551% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00080 | 193.5% | 0.1542% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1532% | 1.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00132 | 109.7% | -0.1450% | -1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00080 | 172.2% | 0.1382% | 1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00079 | 146.0% | -0.1152% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | -0.03 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **37,760**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
