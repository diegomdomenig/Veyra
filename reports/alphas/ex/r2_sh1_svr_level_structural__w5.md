# r2_sh1_svr_level_structural__w5

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 5 sessions (window curve).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.10 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 11% / -8% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.72 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.06 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.94% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.67% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 1.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 1.04 |
| residual Sharpe after momentum and reversal | 0.77 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 1.17 |
| rank IC x 100 | 0.05 | 0.09 |
| IC t-stat | 0.72 | 1.26 |
| P&L t-stat, gross, unsmoothed | 3.02 | 3.24 |
| Sharpe, gross, best-net half-life | 0.86 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.59 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **0.77** | 0.05 | 0.09 | 0.08 |
| unsmoothed (h0) | 0.98 | 0.77 | 0.05 | 0.09 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.02 | -0.10 | -0.00 | 0.09 | -0.13 | 0.19 | -0.37 | 0.16 | 0.09 | -0.14 | 0.03 | 0.07 | 0.03 | 0.07 | 0.26 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.06 | 0.98 | -2.92% | 4.05% | 32.2% |
| 2 | -0.74 | 0.87 | -1.15% | 2.23% | 17.7% |
| 5 | -0.11 | 0.90 | -0.19% | 1.43% | 11.4% |
| 10 | 0.23 | 0.93 | 0.40% | 0.97% | 7.7% |
| 20 | 0.43 | 0.93 | 0.77% | 0.65% | 5.1% |
| 40 | 0.51 | 0.90 | 0.93% | 0.45% | 3.6% |
| 60 | 0.51 | 0.86 | 0.94% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.02 | 0.01 | 0.02 | 0.03 | 0.07 | 0.09 | 0.07 | 0.09 | 0.11 | 0.10 | 0.09 | 0.09 | 0.08 | 0.10 | 0.09 | 0.07 | 0.07 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 2.20 | -2.42 | 2.20 | -2.42 | 2.73 | 2.18 |
| 2013 | 0.17 | 1.64 | -3.70 | 1.64 | -3.70 | 0.25 | -0.39 |
| 2014 | 0.55 | 3.38 | -0.66 | 3.38 | -0.66 | 2.43 | 1.94 |
| 2015 | 0.21 | 1.69 | -2.42 | 1.69 | -2.42 | 1.41 | 0.89 |
| 2016 | 0.17 | 2.20 | -1.37 | 2.20 | -1.37 | 1.43 | 1.03 |
| 2017 | 0.19 | 2.47 | -1.57 | 2.47 | -1.57 | 2.00 | 1.54 |
| 2018 | -0.59 | -0.45 | -3.64 | -0.45 | -3.64 | -0.07 | -0.47 |
| 2019 | 0.03 | 1.59 | -2.16 | 1.59 | -2.16 | 2.02 | 1.58 |
| 2020 | -0.33 | -0.82 | -2.29 | -0.82 | -2.29 | -0.93 | -1.14 |
| 2021 | -0.00 | 0.50 | -2.33 | 0.50 | -2.33 | 1.41 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: 2% of the gross P&L (11% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 1.53% against 1.38%).
- Against the market: long side 1.08% a year (Sharpe 1.39), short side 0.31% (Sharpe 0.40; positive = its names lagged the market); long share 78%. Raw: long 8.96%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.50% | 0.51 | 0.35 |
| mid | 20% | 0.28% | 0.31 | 0.34 |
| high | 43% | 0.60% | 0.94 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.037% | 2.6% | 2283 |
| CTMX@2015-10-08 | CTMX | -0.033% | -2.4% | 945 |
| CD@2004-01-02 | CAR | -0.033% | -2.3% | 2517 |
| LXU@2004-01-02 | LXU | -0.030% | -2.1% | 1592 |
| AMD@2004-01-02 | AMD | -0.029% | -2.1% | 1531 |
| TGI@2004-01-02 | TGI | -0.027% | -1.9% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.026% | -1.9% | 1573 |
| TCK@2006-06-29 | TECK | 0.026% | 1.9% | 2432 |
| NXPI@2010-08-06 | NXPI | 0.026% | 1.9% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.025% | -1.8% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00093 | 281.1% | -0.2622% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1881% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00092 | 145.0% | -0.1339% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00085 | 151.2% | -0.1292% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00101 | 121.7% | -0.1229% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00071 | 171.6% | -0.1224% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00106 | 110.5% | -0.1173% | -0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00095 | 119.6% | -0.1135% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00080 | 140.1% | 0.1123% | 0.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00103 | 101.1% | 0.1039% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.10 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **16,242**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
