# r2_sh1_svr_level_structural__w21_dk

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 21; K also holds the retail-mix shift (21- minus 126-session mean off-exchange share and log trade size): is the 2020-21 weakness a retail surge?.

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.06** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.17 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 11% / -5% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.10 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.17 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.61% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 1.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.06 | 1.09 |
| residual Sharpe after momentum and reversal | 0.87 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 1.20 |
| rank IC x 100 | 0.15 | 0.19 |
| IC t-stat | 2.10 | 2.60 |
| P&L t-stat, gross, unsmoothed | 3.17 | 3.28 |
| Sharpe, gross, best-net half-life | 0.87 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.62 |
| best-net half-life | 40 | 40 |
| style R² | 0.25 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.06 | **0.87** | 0.06 | 0.08 | 0.07 |
| unsmoothed (h0) | 1.06 | 0.87 | 0.06 | 0.08 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | -0.11 | -0.01 | 0.09 | -0.13 | 0.16 | -0.36 | 0.15 | 0.09 | -0.14 | 0.04 | 0.07 | 0.03 | 0.08 | 0.25 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 1.06 | -0.08% | 1.44% | 11.4% |
| 2 | 0.31 | 1.04 | 0.48% | 0.89% | 7.1% |
| 5 | 0.42 | 1.01 | 0.68% | 0.70% | 5.5% |
| 10 | 0.47 | 0.96 | 0.79% | 0.55% | 4.4% |
| 20 | 0.52 | 0.92 | 0.89% | 0.43% | 3.4% |
| 40 | 0.53 | 0.87 | 0.93% | 0.34% | 2.7% |
| 60 | 0.51 | 0.83 | 0.90% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.13 | 0.14 | 0.14 | 0.15 | 0.15 | 0.15 | 0.14 | 0.14 | 0.13 | 0.13 | 0.13 | 0.12 | 0.13 | 0.12 | 0.13 | 0.13 | 0.13 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 3.48 | 1.77 | 3.48 | 1.77 | 2.97 | 2.45 |
| 2013 | 0.29 | 1.35 | -0.75 | 1.35 | -0.75 | 0.16 | -0.43 |
| 2014 | 0.72 | 4.37 | 2.67 | 4.37 | 2.67 | 2.65 | 2.16 |
| 2015 | 0.22 | 2.10 | 0.59 | 2.10 | 0.59 | 1.38 | 0.85 |
| 2016 | 0.24 | 1.25 | 0.04 | 1.25 | 0.04 | 1.45 | 1.07 |
| 2017 | 0.12 | 2.57 | 1.02 | 2.57 | 1.02 | 1.82 | 1.35 |
| 2018 | -0.56 | -0.58 | -1.76 | -0.58 | -1.76 | -0.21 | -0.60 |
| 2019 | 0.20 | 1.76 | 0.47 | 1.76 | 0.47 | 2.35 | 1.90 |
| 2020 | -0.20 | -0.85 | -1.43 | -0.85 | -1.43 | -0.87 | -1.07 |
| 2021 | 0.10 | 0.62 | -0.27 | 0.62 | -0.27 | 1.35 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.06

- Top 1% of name-days: 1% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 1.75% against 1.61%).
- Against the market: long side 1.05% a year (Sharpe 1.29), short side 0.56% (Sharpe 0.68; positive = its names lagged the market); long share 65%. Raw: long 8.94%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.81% | 0.68 | 0.34 |
| mid | 16% | 0.26% | 0.24 | 0.34 |
| high | 33% | 0.54% | 0.78 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.046% | -2.9% | 2517 |
| CLR@2007-05-15 | CLR | -0.039% | -2.4% | 2517 |
| HEES@2006-01-31 | HEES | 0.030% | 1.9% | 2411 |
| AMD@2004-01-02 | AMD | -0.029% | -1.8% | 1531 |
| ZGNX@2010-11-23 | ZGNX | -0.029% | -1.8% | 1573 |
| SYNA@2004-01-02 | SYNA | -0.028% | -1.7% | 2517 |
| VC@2011-01-10 | VC | 0.027% | 1.7% | 2515 |
| NXPI@2010-08-06 | NXPI | 0.027% | 1.6% | 2517 |
| TWP@2004-01-02 | TREX | -0.026% | -1.6% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.026% | 1.6% | 1910 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00103 | 193.5% | -0.1991% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00066 | 281.1% | -0.1857% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1788% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1600% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00109 | 121.7% | -0.1326% | -0.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00105 | 114.4% | 0.1197% | 0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00107 | 110.5% | -0.1180% | -0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00095 | 120.1% | -0.1137% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00063 | 170.8% | 0.1075% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00051 | 199.7% | 0.1013% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.16 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **16,606**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
