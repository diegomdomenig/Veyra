# r2_fq2_cbop_true__hiacc

The main score among the third of firms with the largest working-capital correction |acc| / assets (where CBOP and OP differ most).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.60 |
| IC t-stat (Newey-West, 10 lags) | 4.74 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 5.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 0.31% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.25 |
| residual Sharpe after momentum and reversal | 0.64 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.42 |
| rank IC x 100 | 0.30 | 0.40 |
| IC t-stat | 4.74 | 4.76 |
| P&L t-stat, gross, unsmoothed | 1.99 | 0.72 |
| Sharpe, gross, best-net half-life | 0.57 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.64** | 0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.62 | 0.64 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.12 | -0.24 | 0.06 | 0.03 | -0.13 | -0.01 | 0.12 | -0.00 | 0.09 | 0.03 | -0.06 | 0.29 | -0.05 | -0.06 | 0.16 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 0.62 | 1.00% | 0.60% | 4.7% |
| 2 | 0.29 | 0.55 | 0.86% | 0.49% | 3.9% |
| 5 | 0.26 | 0.51 | 0.76% | 0.45% | 3.6% |
| 10 | 0.23 | 0.47 | 0.67% | 0.42% | 3.3% |
| 20 | 0.24 | 0.46 | 0.66% | 0.38% | 3.0% |
| 40 | 0.29 | 0.51 | 0.79% | 0.35% | 2.8% |
| 60 | 0.35 | 0.57 | 0.92% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.28 | 0.28 | 0.27 | 0.25 | 0.25 | 0.26 | 0.25 | 0.25 | 0.24 | 0.24 | 0.23 | 0.23 | 0.22 | 0.22 | 0.22 | 0.23 | 0.22 | 0.21 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | -0.53 | -0.86 | -0.53 | -0.86 | -0.29 | -0.52 |
| 2013 | -0.08 | -1.02 | -1.41 | -1.02 | -1.41 | -0.79 | -1.06 |
| 2014 | 0.46 | 0.21 | -0.10 | 0.21 | -0.10 | -0.61 | -0.84 |
| 2015 | 0.53 | 2.57 | 2.23 | 2.57 | 2.23 | 2.51 | 2.24 |
| 2016 | 0.26 | 1.17 | 0.84 | 1.17 | 0.84 | 0.78 | 0.52 |
| 2017 | 0.23 | 0.19 | -0.12 | 0.19 | -0.12 | -0.36 | -0.59 |
| 2018 | 0.52 | 0.78 | 0.49 | 0.78 | 0.49 | 1.41 | 1.15 |
| 2019 | -0.10 | -0.34 | -0.66 | -0.34 | -0.66 | -0.48 | -0.73 |
| 2020 | 0.09 | -0.25 | -0.49 | -0.25 | -0.49 | -0.04 | -0.25 |
| 2021 | 0.99 | 2.57 | 2.36 | 2.57 | 2.36 | 2.57 | 2.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: -43% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.24% against 1.85%).
- Against the market: long side 1.67% a year (Sharpe 0.50), short side 0.15% (Sharpe 0.04; positive = its names lagged the market); long share 92%. Raw: long 9.55%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 1.35% | 0.74 | 0.36 |
| mid | 23% | 0.43% | 0.25 | 0.37 |
| high | 4% | 0.07% | 0.04 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.170% | -9.2% | 671 |
| ALNY@2004-05-28 | ALNY | -0.167% | -9.0% | 1467 |
| UBNT@2011-10-14 | UI | 0.139% | 7.5% | 1937 |
| NTLA@2016-05-06 | NTLA | 0.135% | 7.3% | 733 |
| TASR@2004-01-02 | AXON | 0.127% | 6.9% | 1887 |
| CVNA@2017-04-28 | CVNA | -0.126% | -6.8% | 843 |
| STRP@2013-08-01 |  | -0.124% | -6.7% | 565 |
| W@2014-10-02 | W | -0.114% | -6.2% | 1510 |
| AMHC@2004-01-02 | TVTY | 0.108% | 5.8% | 1251 |
| MANH@2004-01-02 | MANH | 0.103% | 5.6% | 1181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00514 | 168.1% | -0.8636% | -4.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00286 | 295.4% | -0.8436% | -4.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00611 | 130.4% | 0.7973% | 4.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00392 | 151.2% | -0.5927% | -3.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00311 | 170.8% | -0.5319% | -2.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00365 | 145.0% | -0.5297% | -2.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00649 | 70.5% | 0.4578% | 2.5% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00610 | 64.9% | 0.3958% | 2.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00375 | 103.9% | -0.3902% | -2.1% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00556 | -69.2% | -0.3846% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.20 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **54,210**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
