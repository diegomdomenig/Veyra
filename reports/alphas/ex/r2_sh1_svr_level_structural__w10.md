# r2_sh1_svr_level_structural__w10

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 10 sessions (plateau around 21).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.07** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 11% / -8% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.61 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.15 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 0.99% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.64% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 1.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.07 | 1.08 |
| residual Sharpe after momentum and reversal | 0.88 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 1.21 |
| rank IC x 100 | 0.11 | 0.15 |
| IC t-stat | 1.61 | 2.12 |
| P&L t-stat, gross, unsmoothed | 3.15 | 3.25 |
| Sharpe, gross, best-net half-life | 0.92 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.62 |
| best-net half-life | 40 | 40 |
| style R² | 0.25 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.07 | **0.88** | 0.05 | 0.08 | 0.07 |
| unsmoothed (h0) | 1.07 | 0.88 | 0.05 | 0.08 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | -0.12 | -0.01 | 0.09 | -0.14 | 0.17 | -0.36 | 0.14 | 0.10 | -0.13 | 0.04 | 0.07 | 0.03 | 0.06 | 0.25 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 1.07 | -1.15% | 2.47% | 19.6% |
| 2 | -0.10 | 1.02 | -0.15% | 1.46% | 11.6% |
| 5 | 0.21 | 1.01 | 0.34% | 1.04% | 8.3% |
| 10 | 0.40 | 0.99 | 0.69% | 0.75% | 6.0% |
| 20 | 0.52 | 0.96 | 0.91% | 0.53% | 4.2% |
| 40 | 0.55 | 0.92 | 0.99% | 0.40% | 3.1% |
| 60 | 0.54 | 0.88 | 0.97% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.09 | 0.10 | 0.10 | 0.12 | 0.13 | 0.11 | 0.12 | 0.12 | 0.12 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 | 0.13 | 0.14 | 0.13 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 3.06 | 0.15 | 3.06 | 0.15 | 3.10 | 2.52 |
| 2013 | 0.25 | 1.19 | -2.28 | 1.19 | -2.28 | 0.40 | -0.27 |
| 2014 | 0.72 | 4.17 | 1.51 | 4.17 | 1.51 | 2.65 | 2.14 |
| 2015 | 0.19 | 1.91 | -0.58 | 1.91 | -0.58 | 1.34 | 0.80 |
| 2016 | 0.22 | 1.86 | -0.31 | 1.86 | -0.31 | 1.45 | 1.04 |
| 2017 | 0.18 | 2.58 | 0.12 | 2.58 | 0.12 | 1.98 | 1.50 |
| 2018 | -0.59 | -0.27 | -2.22 | -0.27 | -2.22 | -0.11 | -0.53 |
| 2019 | 0.10 | 1.21 | -0.96 | 1.21 | -0.96 | 2.09 | 1.63 |
| 2020 | -0.24 | -0.81 | -1.73 | -0.81 | -1.73 | -0.90 | -1.11 |
| 2021 | 0.11 | 0.79 | -0.82 | 0.79 | -0.82 | 1.46 | 1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.07

- Top 1% of name-days: 3% of the gross P&L (11% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.72% against 1.57%).
- Against the market: long side 1.13% a year (Sharpe 1.41), short side 0.44% (Sharpe 0.57; positive = its names lagged the market); long share 72%. Raw: long 9.01%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.80% | 0.75 | 0.35 |
| mid | 16% | 0.25% | 0.26 | 0.34 |
| high | 33% | 0.51% | 0.77 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.047% | -3.0% | 2517 |
| HEES@2006-01-31 | HEES | 0.035% | 2.2% | 2411 |
| GME@2004-01-02 | GME | 0.035% | 2.2% | 2283 |
| CTMX@2015-10-08 | CTMX | -0.032% | -2.0% | 945 |
| ZGNX@2010-11-23 | ZGNX | -0.031% | -2.0% | 1573 |
| CLR@2007-05-15 | CLR | -0.031% | -2.0% | 2517 |
| AMD@2004-01-02 | AMD | -0.031% | -2.0% | 1531 |
| LXU@2004-01-02 | LXU | -0.027% | -1.7% | 1592 |
| CZR@2012-02-08 |  | -0.025% | -1.6% | 1818 |
| NXPI@2010-08-06 | NXPI | 0.025% | 1.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1943% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00066 | 281.1% | -0.1845% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00085 | 171.6% | -0.1456% | -0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00117 | 114.4% | 0.1341% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00109 | 121.7% | -0.1328% | -0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1194% | -0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00106 | 110.5% | -0.1175% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00051 | 230.9% | -0.1168% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00075 | 145.0% | -0.1081% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00085 | 119.6% | -0.1021% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.10 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **16,312**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
