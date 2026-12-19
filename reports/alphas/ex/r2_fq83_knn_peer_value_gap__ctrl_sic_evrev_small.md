# r2_fq83_knn_peer_value_gap__ctrl_sic_evrev_small

Control (doubt test of __evrev_small): median ln(EV / revenue) of the 2-digit SIC industry less the firm's own, outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 12% / 16% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 5.4% |
| cost-model cost a year | 3.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.89% / -0.12% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.44 |
| residual Sharpe after momentum and reversal | 0.73 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.42 |
| rank IC x 100 | 0.06 | 0.05 |
| IC t-stat | 0.57 | 0.39 |
| P&L t-stat, gross, unsmoothed | 1.13 | 1.29 |
| Sharpe, gross, best-net half-life | 0.39 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.27 |
| best-net half-life | 0 | 0 |
| style R² | 0.68 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.73** | -0.58 | -0.00 | 0.33 |
| unsmoothed (h0) | 0.39 | 0.73 | -0.58 | -0.00 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.07 | -0.41 | 0.01 | 0.02 | -0.18 | -0.54 | 0.01 | -0.46 | 0.08 | 0.37 | 0.48 | 0.55 | 0.49 | -0.38 | 0.68 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.39 | 0.84% | 0.68% | 5.4% |
| 2 | 0.18 | 0.33 | 0.82% | 0.44% | 3.5% |
| 5 | 0.14 | 0.28 | 0.64% | 0.38% | 3.1% |
| 10 | 0.10 | 0.24 | 0.46% | 0.36% | 2.8% |
| 20 | 0.06 | 0.19 | 0.28% | 0.34% | 2.7% |
| 40 | 0.03 | 0.16 | 0.12% | 0.33% | 2.6% |
| 60 | -0.00 | 0.13 | -0.02% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.04 | 0.03 | 0.04 | 0.03 | 0.04 | 0.01 | 0.01 | 0.00 | 0.00 | 0.01 | -0.00 | -0.00 | -0.00 | -0.01 | -0.02 | -0.02 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 2.00 | 1.62 | 2.00 | 1.62 | 2.00 | 1.62 |
| 2013 | 0.42 | 1.04 | 0.69 | 1.04 | 0.69 | 1.04 | 0.69 |
| 2014 | 0.20 | 0.96 | 0.69 | 0.96 | 0.69 | 0.96 | 0.69 |
| 2015 | -0.20 | -0.51 | -0.69 | -0.51 | -0.69 | -0.51 | -0.69 |
| 2016 | 0.58 | 2.13 | 1.94 | 2.13 | 1.94 | 2.13 | 1.94 |
| 2017 | -0.34 | -0.93 | -1.15 | -0.93 | -1.15 | -0.93 | -1.15 |
| 2018 | -0.20 | -0.64 | -0.86 | -0.64 | -0.86 | -0.64 | -0.86 |
| 2019 | -0.21 | 0.28 | 0.09 | 0.28 | 0.09 | 0.28 | 0.09 |
| 2020 | -0.47 | -0.62 | -0.78 | -0.62 | -0.78 | -0.62 | -0.78 |
| 2021 | 0.47 | 1.42 | 1.24 | 1.42 | 1.24 | 1.42 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: 18% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.74% against 1.77%).
- Against the market: long side 1.89% a year (Sharpe 0.55), short side -0.12% (Sharpe -0.03; positive = its names lagged the market); long share 107%. Raw: long 9.77%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.73% | 0.28 | 0.64 |
| mid | 36% | 0.64% | 0.27 | 0.33 |
| high | 22% | 0.39% | 0.53 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.120% | -6.8% | 562 |
| FLGT@2016-09-29 | FLGT | -0.087% | -4.9% | 441 |
| GBX@2004-01-02 | GBX | 0.085% | 4.8% | 2306 |
| USNA@2004-01-02 | USNA | 0.084% | 4.8% | 2431 |
| KBH@2004-01-02 | KBH | 0.084% | 4.8% | 2274 |
| FUL@2004-01-02 | FUL | 0.083% | 4.7% | 2374 |
| ASF@2004-01-02 | NSP | 0.081% | 4.6% | 2021 |
| BLNK@2018-02-14 | BLNK | -0.081% | -4.6% | 333 |
| ABFS@2004-01-02 | ARCB | 0.081% | 4.6% | 2517 |
| NUVA@2004-05-13 | NUVA | 0.080% | 4.5% | 1580 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00371 | 168.1% | -0.6229% | -3.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00371 | 146.0% | -0.5416% | -3.1% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01175 | 38.4% | -0.4515% | -2.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00252 | 151.2% | -0.3815% | -2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00287 | 130.4% | 0.3746% | 2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00205 | 172.2% | -0.3525% | -2.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00394 | 83.0% | 0.3268% | 1.9% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00381 | 76.3% | -0.2912% | -1.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00328 | 88.3% | 0.2898% | 1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00169 | 170.8% | -0.2892% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.10 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **81,895**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
