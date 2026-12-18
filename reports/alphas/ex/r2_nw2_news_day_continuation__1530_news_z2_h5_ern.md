# r2_nw2_news_day_continuation__1530_news_z2_h5_ern

[1530] as __1530_news_z2_h5 with earnings days included.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 17% / 17% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.51 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.86 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.02% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.56 |
| residual Sharpe after momentum and reversal | 0.94 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.63 |
| rank IC x 100 | 0.03 | 0.05 |
| IC t-stat | 0.51 | 0.79 |
| P&L t-stat, gross, unsmoothed | 1.96 | 1.82 |
| Sharpe, gross, best-net half-life | 0.31 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.94** | 0.08 | -0.64 | 0.12 |
| unsmoothed (h0) | 0.62 | 0.94 | 0.08 | -0.64 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.24 | -0.27 | 0.08 | 0.08 | -0.04 | -0.15 | 0.62 | 0.20 | 0.20 | 0.23 | -0.27 | -0.31 | -0.23 | -0.26 | 0.17 | 0.54 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.62 | -5.95% | 10.01% | 79.4% |
| 2 | -0.58 | 0.53 | -2.52% | 4.57% | 36.3% |
| 5 | -0.60 | 0.32 | -1.82% | 2.55% | 20.2% |
| 10 | -0.53 | 0.21 | -1.28% | 1.54% | 12.2% |
| 20 | -0.38 | 0.19 | -0.80% | 0.96% | 7.6% |
| 40 | -0.17 | 0.27 | -0.36% | 0.68% | 5.4% |
| 60 | -0.08 | 0.31 | -0.17% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.14 | 0.14 | 0.08 | 0.10 | 0.12 | 0.05 | 0.07 | 0.05 | 0.03 | 0.08 | 0.10 | 0.07 | 0.10 | 0.09 | 0.09 | 0.02 | -0.07 | -0.12 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.92 | -1.11 | 0.92 | -1.11 | 0.39 | -0.06 |
| 2013 | 0.26 | 3.59 | 1.45 | 3.59 | 1.45 | 1.37 | 0.82 |
| 2014 | -0.18 | 0.43 | -1.51 | 0.43 | -1.51 | 0.80 | 0.35 |
| 2015 | 0.37 | 0.84 | -0.74 | 0.84 | -0.74 | 1.27 | 0.86 |
| 2016 | -0.03 | -1.04 | -2.54 | -1.04 | -2.54 | -1.37 | -1.81 |
| 2017 | -0.01 | 1.29 | -0.14 | 1.29 | -0.14 | 1.58 | 1.18 |
| 2018 | -0.30 | -1.59 | -3.28 | -1.59 | -3.28 | 0.60 | 0.18 |
| 2019 | -0.03 | 0.98 | -0.62 | 0.98 | -0.62 | 0.20 | -0.22 |
| 2020 | 0.05 | 0.79 | -0.13 | 0.79 | -0.13 | -0.97 | -1.23 |
| 2021 | 0.12 | 0.77 | -0.56 | 0.77 | -0.56 | 0.58 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 42% of the gross P&L (17% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 4.69% against 4.30%).
- Against the market: long side 1.13% a year (Sharpe 0.22), short side 3.17% (Sharpe 0.61; positive = its names lagged the market); long share 26%. Raw: long 9.04%, short -4.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.34% | 0.35 | 0.26 |
| mid | 6% | 0.28% | 0.06 | 0.32 |
| high | 62% | 2.69% | 0.74 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HRTX@2014-01-23 | HRTX | -0.396% | -9.2% | 141 |
| RETA@2016-05-26 | RETA | 0.356% | 8.3% | 68 |
| AVII@2004-01-02 | SRPT | -0.315% | -7.3% | 295 |
| ICPT@2012-10-11 | ICPT | 0.265% | 6.2% | 204 |
| BBIO@2019-06-27 | BBIO | -0.249% | -5.8% | 12 |
| EBIX@2004-01-02 | EBIX | 0.244% | 5.7% | 191 |
| CYRX@2015-07-24 | CYRX | 0.223% | 5.2% | 35 |
| RTRX@2014-01-10 | TVTX | 0.205% | 4.8% | 137 |
| CSIQ@2006-11-09 | CSIQ | 0.202% | 4.7% | 221 |
| STX@2004-01-02 | STX | 0.189% | 4.4% | 277 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.06858 | -38.4% | -2.6327% | -6.1% |  |
| 2017-12-28 | WATT@2014-03-28 | WATT | 0.07483 | 33.2% | 2.4849% | 5.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.02102 | 99.8% | -2.0974% | -4.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.02479 | 73.9% | -1.8306% | -4.3% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.02533 | 72.0% | 1.8246% | 4.2% |  |
| 2021-12-28 | BBIO@2019-06-27 | BBIO | -0.09272 | 18.0% | -1.6703% | -3.9% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.05780 | 27.9% | 1.6150% | 3.8% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02422 | 57.0% | 1.3803% | 3.2% |  |
| 2015-09-17 | ITCI@2014-01-31 | ITCI | 0.06690 | 20.1% | 1.3479% | 3.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.01519 | -86.4% | -1.3118% | -3.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.05 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **25,594**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
