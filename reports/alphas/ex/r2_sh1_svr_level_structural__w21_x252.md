# r2_sh1_svr_level_structural__w21_x252

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 21; also residual on the stock's 252-session level Q_252: the recent level against the long-run one.

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.12** |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.00 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.32 / 1.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 11% / -9% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.88 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 1.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.12 | 1.07 |
| residual Sharpe after momentum and reversal | 1.00 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 1.32 | 1.26 |
| rank IC x 100 | 0.16 | 0.16 |
| IC t-stat | 2.88 | 2.81 |
| P&L t-stat, gross, unsmoothed | 3.43 | 3.30 |
| Sharpe, gross, best-net half-life | 1.03 | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.12 | **1.00** | 0.02 | 0.04 | 0.02 |
| unsmoothed (h0) | 1.12 | 1.00 | 0.02 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | -0.12 | 0.02 | 0.04 | -0.10 | 0.02 | -0.24 | -0.06 | 0.12 | -0.04 | 0.07 | 0.09 | 0.05 | -0.02 | 0.13 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 1.12 | -0.72% | 1.75% | 13.9% |
| 2 | -0.09 | 1.06 | -0.10% | 1.09% | 8.7% |
| 5 | 0.12 | 1.05 | 0.15% | 0.87% | 6.9% |
| 10 | 0.25 | 1.02 | 0.31% | 0.71% | 5.6% |
| 20 | 0.37 | 1.00 | 0.48% | 0.57% | 4.5% |
| 40 | 0.50 | 1.03 | 0.68% | 0.47% | 3.7% |
| 60 | 0.55 | 1.03 | 0.77% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.13 | 0.14 | 0.13 | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.14 | 0.14 | 0.15 | 0.15 | 0.15 | 0.16 | 0.16 | 0.16 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 3.17 | 0.92 | 3.17 | 0.92 | 3.10 | 2.45 |
| 2013 | 0.36 | 1.42 | -1.13 | 1.42 | -1.13 | -0.85 | -1.55 |
| 2014 | 0.90 | 4.10 | 2.03 | 4.10 | 2.03 | 1.98 | 1.44 |
| 2015 | 0.26 | 1.87 | -0.22 | 1.87 | -0.22 | 0.55 | -0.07 |
| 2016 | 0.12 | 1.20 | -0.62 | 1.20 | -0.62 | 2.99 | 2.46 |
| 2017 | -0.02 | 1.73 | -0.53 | 1.73 | -0.53 | 1.66 | 1.05 |
| 2018 | -0.24 | -0.43 | -2.30 | -0.43 | -2.30 | 0.37 | -0.21 |
| 2019 | 0.02 | 0.05 | -1.67 | 0.05 | -1.67 | 1.31 | 0.77 |
| 2020 | -0.06 | -0.20 | -1.26 | -0.20 | -1.26 | -0.95 | -1.25 |
| 2021 | -0.02 | 0.46 | -0.98 | 0.46 | -0.98 | 2.23 | 1.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.12

- Top 1% of name-days: 11% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 1.32 (return a year 1.46% against 1.28%).
- Against the market: long side 0.93% a year (Sharpe 1.45), short side 0.35% (Sharpe 0.55; positive = its names lagged the market); long share 72%. Raw: long 8.81%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.16% | 0.22 | 0.35 |
| mid | 43% | 0.55% | 0.81 | 0.34 |
| high | 44% | 0.57% | 0.98 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.038% | -2.9% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.031% | -2.4% | 1573 |
| CTMX@2015-10-08 | CTMX | -0.028% | -2.2% | 945 |
| AERI@2013-10-25 | AERI | 0.027% | 2.1% | 1722 |
| CMTL@2004-01-02 | CMTL | 0.027% | 2.1% | 2517 |
| CD@2004-01-02 | CAR | -0.025% | -2.0% | 2517 |
| VC@2011-01-10 | VC | 0.025% | 2.0% | 2515 |
| IPOA@2017-09-29 | SPCE | -0.024% | -1.8% | 542 |
| APA@2004-01-02 | APA | -0.023% | -1.8% | 2495 |
| CZR@2012-02-08 |  | -0.023% | -1.8% | 1818 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00094 | 281.1% | -0.2654% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00104 | 193.5% | -0.2003% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00057 | 295.4% | -0.1679% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1601% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00080 | 170.8% | 0.1360% | 1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00098 | 121.7% | -0.1195% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00079 | 146.0% | -0.1158% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00048 | 230.9% | 0.1099% | 0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00099 | 110.5% | -0.1097% | -0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00095 | 114.4% | 0.1086% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.16 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **16,718**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
