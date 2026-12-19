# r2_ps2_rev_three_leg__on5_ctrl

Control: the old rev_on_5d as written, minus the overnight log returns of t .. t-4 (the gap of t is known at the open).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.11 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 13% / -22% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.31 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.23 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -1.72% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / -0.44% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.42 |
| residual Sharpe after momentum and reversal | -0.11 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.45 |
| rank IC x 100 | 0.24 | 0.43 |
| IC t-stat | 2.31 | 2.83 |
| P&L t-stat, gross, unsmoothed | 0.73 | 1.44 |
| Sharpe, gross, best-net half-life | -0.21 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.50 |
| best-net half-life | 60 | 40 |
| style R² | 0.58 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **-0.11** | -0.05 | 0.26 | 0.24 |
| unsmoothed (h0) | 0.23 | -0.11 | -0.05 | 0.26 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.16 | -0.14 | -0.00 | 0.00 | -0.02 | -0.70 | -0.08 | -0.29 | -0.25 | 0.29 | 0.32 | 0.25 | 0.24 | -0.25 | 0.58 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.23 | 0.23 | -6.70% | 6.94% | 55.1% |
| 2 | -2.13 | -0.13 | -4.42% | 3.91% | 31.0% |
| 5 | -1.61 | -0.23 | -3.49% | 2.74% | 21.7% |
| 10 | -1.15 | -0.17 | -2.64% | 2.00% | 15.9% |
| 20 | -0.80 | -0.14 | -2.03% | 1.43% | 11.4% |
| 40 | -0.64 | -0.18 | -1.78% | 1.03% | 8.2% |
| 60 | -0.60 | -0.21 | -1.72% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.02 | -0.05 | -0.15 | -0.21 | -0.13 | -0.11 | -0.07 | 0.01 | 0.07 | -0.14 | -0.15 | -0.18 | -0.17 | -0.19 | 0.00 | 0.08 | 0.19 | 0.14 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.68 | -6.29 | -0.68 | -6.29 | 0.84 | 0.23 |
| 2013 | 0.22 | -1.36 | -7.42 | -1.36 | -7.42 | -0.75 | -1.38 |
| 2014 | 0.14 | -0.23 | -4.92 | -0.23 | -4.92 | 0.46 | -0.08 |
| 2015 | -0.09 | -0.96 | -4.70 | -0.96 | -4.70 | -1.17 | -1.49 |
| 2016 | 0.21 | 0.98 | -2.99 | 0.98 | -2.99 | 1.82 | 1.39 |
| 2017 | 0.31 | -0.48 | -5.01 | -0.48 | -5.01 | -0.69 | -1.19 |
| 2018 | 0.45 | 1.42 | -3.65 | 1.42 | -3.65 | 1.78 | 1.21 |
| 2019 | -0.24 | -0.79 | -5.29 | -0.79 | -5.29 | 1.21 | 0.69 |
| 2020 | 1.31 | 2.21 | 0.31 | 2.21 | 0.31 | -0.97 | -1.21 |
| 2021 | 0.10 | -0.43 | -3.14 | -0.43 | -3.14 | -2.17 | -2.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: -29% of the gross P&L (13% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.56% against 0.49%).
- Against the market: long side 0.34% a year (Sharpe 0.25), short side 0.16% (Sharpe 0.13; positive = its names lagged the market); long share 68%. Raw: long 8.21%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.13% | -0.13 | 0.34 |
| mid | 57% | 0.28% | 0.25 | 0.34 |
| high | 70% | 0.34% | 0.32 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | -0.043% | -8.8% | 1742 |
| IMMU@2004-01-02 |  | 0.039% | 7.9% | 922 |
| CODX@2017-07-12 | CODX | 0.038% | 7.9% | 442 |
| NVAX@2004-01-02 | NVAX | 0.037% | 7.5% | 985 |
| CLF@2004-01-02 | CLF | -0.033% | -6.7% | 2223 |
| DB@2004-01-02 | DB | -0.031% | -6.4% | 2517 |
| CONN@2004-01-02 | CONN | -0.029% | -5.9% | 1970 |
| STNG@2010-03-31 | STNG | -0.028% | -5.8% | 1512 |
| GME@2004-01-02 | GME | -0.028% | -5.7% | 2285 |
| TLRY@2018-07-19 | TLRY | -0.027% | -5.6% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00094 | 281.1% | 0.2646% | 5.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00241 | 103.9% | -0.2509% | -5.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00078 | 295.4% | 0.2311% | 4.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00124 | 172.2% | 0.2141% | 4.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00104 | 193.5% | -0.2004% | -4.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00073 | 230.9% | -0.1676% | -3.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00240 | 68.6% | -0.1644% | -3.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00135 | 120.1% | 0.1622% | 3.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00124 | 130.4% | 0.1620% | 3.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00108 | 145.0% | 0.1569% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.14 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **77,632**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
