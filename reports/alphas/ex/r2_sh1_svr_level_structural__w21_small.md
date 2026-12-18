# r2_sh1_svr_level_structural__w21_small

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 21; traded in the less liquid half only.

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.06 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.32 / 1.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 13% / 4% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.95 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.36 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.67 |
| Sharpe, net, traded one session later | 0.73 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.52% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / 0.86% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 1.22 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.14 | 1.14 |
| residual Sharpe after momentum and reversal | 1.06 | 1.10 |
| Sharpe, gross, returns clipped at ±30% | 1.32 | 1.31 |
| rank IC x 100 | 0.10 | 0.07 |
| IC t-stat | 1.95 | 1.38 |
| P&L t-stat, gross, unsmoothed | 3.36 | 3.46 |
| Sharpe, gross, best-net half-life | 1.14 | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.77 | 0.83 |
| best-net half-life | 20 | 20 |
| style R² | 0.17 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.21 | **1.06** | 0.06 | 0.08 | 0.05 |
| unsmoothed (h0) | 1.14 | 1.02 | 0.06 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.03 | -0.15 | 0.05 | 0.05 | -0.11 | 0.13 | -0.26 | 0.12 | 0.13 | -0.11 | 0.03 | 0.08 | 0.03 | 0.04 | 0.17 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 1.14 | 0.20% | 1.62% | 12.8% |
| 2 | 0.53 | 1.20 | 0.97% | 1.00% | 7.9% |
| 5 | 0.67 | 1.21 | 1.27% | 0.78% | 6.2% |
| 10 | 0.73 | 1.18 | 1.41% | 0.62% | 4.9% |
| 20 | 0.77 | 1.14 | 1.52% | 0.48% | 3.8% |
| 40 | 0.76 | 1.07 | 1.53% | 0.38% | 3.1% |
| 60 | 0.71 | 1.01 | 1.46% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.10 | 0.10 | 0.12 | 0.12 | 0.13 | 0.14 | 0.16 | 0.15 | 0.17 | 0.16 | 0.14 | 0.14 | 0.12 | 0.12 | 0.11 | 0.11 | 0.11 | 0.13 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 2.75 | 2.00 | 2.94 | 1.52 | 2.80 | 2.30 |
| 2013 | 0.10 | 0.73 | -0.18 | 0.48 | -1.23 | 0.29 | -0.35 |
| 2014 | 0.41 | 3.78 | 3.03 | 3.74 | 2.36 | 2.60 | 2.11 |
| 2015 | 0.24 | 1.14 | 0.49 | 1.32 | 0.11 | 0.76 | 0.29 |
| 2016 | 0.09 | 1.62 | 0.99 | 1.58 | 0.41 | 2.04 | 1.59 |
| 2017 | 0.09 | 1.54 | 0.90 | 2.04 | 0.84 | 1.27 | 0.83 |
| 2018 | -0.28 | -0.07 | -0.63 | -0.42 | -1.45 | -0.03 | -0.42 |
| 2019 | 0.28 | 2.55 | 1.99 | 2.52 | 1.49 | 3.00 | 2.60 |
| 2020 | -0.04 | -0.14 | -0.47 | -0.55 | -1.16 | -0.15 | -0.39 |
| 2021 | -0.01 | 0.97 | 0.53 | 0.59 | -0.26 | 1.20 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.21

- Top 1% of name-days: 19% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.32 (return a year 2.43% against 2.30%).
- Against the market: long side 1.50% a year (Sharpe 0.82), short side 0.79% (Sharpe 0.42; positive = its names lagged the market); long share 65%. Raw: long 9.38%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.34% | 0.84 | 0.65 |
| mid | 41% | 0.94% | 0.84 | 0.34 |
| high | 1% | 0.02% | 0.40 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HEES@2006-01-31 | HEES | 0.053% | 2.3% | 2411 |
| ZGNX@2010-11-23 | ZGNX | -0.052% | -2.3% | 1573 |
| SMTC@2004-01-02 | SMTC | 0.048% | 2.1% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.047% | 2.1% | 1910 |
| CVM@2004-01-02 | CVM | -0.044% | -1.9% | 587 |
| PTCT@2013-06-20 | PTCT | 0.043% | 1.9% | 1825 |
| USNA@2004-01-02 | USNA | -0.043% | -1.9% | 2517 |
| UCO@2004-01-02 | AROC | -0.042% | -1.8% | 2010 |
| WAL@2005-06-30 | WAL | 0.042% | 1.8% | 2517 |
| APYw@2018-04-27 |  | 0.041% | 1.8% | 294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00188 | 230.9% | 0.4353% | 1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00183 | 193.5% | -0.3549% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00173 | 171.6% | -0.2967% | -1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00228 | 121.7% | -0.2772% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00097 | 281.1% | -0.2740% | -1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00203 | 120.1% | -0.2433% | -1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00181 | 124.5% | -0.2255% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00171 | 130.0% | 0.2220% | 1.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00181 | 106.0% | 0.1921% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00110 | 170.8% | 0.1873% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.14

- Top 1% of name-days: 6% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 2.26% against 2.07%).
- Against the market: long side 1.42% a year (Sharpe 0.79), short side 0.64% (Sharpe 0.33; positive = its names lagged the market); long share 69%. Raw: long 9.31%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 1.06% | 0.68 | 0.66 |
| mid | 48% | 0.99% | 0.91 | 0.34 |
| high | 1% | 0.01% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | -0.052% | -2.5% | 485 |
| ZGNX@2010-11-23 | ZGNX | -0.052% | -2.5% | 1335 |
| PRTA@2012-12-21 | PRTA | 0.052% | 2.5% | 1907 |
| HEES@2006-01-31 | HEES | 0.051% | 2.5% | 2411 |
| TGI@2004-01-02 | TGI | -0.048% | -2.3% | 1503 |
| SMTC@2004-01-02 | SMTC | 0.046% | 2.2% | 2398 |
| PTCT@2013-06-20 | PTCT | 0.044% | 2.1% | 1202 |
| AERI@2013-10-25 | AERI | 0.044% | 2.1% | 1568 |
| CTMX@2015-10-08 | CTMX | -0.043% | -2.1% | 945 |
| USNA@2004-01-02 | USNA | -0.040% | -2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00189 | 193.5% | -0.3656% | -1.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00123 | 281.1% | -0.3446% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00149 | 230.9% | 0.3442% | 1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00173 | 171.6% | -0.2968% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00220 | 121.7% | -0.2681% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00134 | 170.8% | 0.2284% | 1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00183 | 124.5% | -0.2275% | -1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00198 | 110.5% | -0.2190% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00178 | 120.1% | -0.2135% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00140 | 146.0% | -0.2051% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.23 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **16,466**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
