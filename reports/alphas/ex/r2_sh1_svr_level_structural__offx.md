# r2_sh1_svr_level_structural__offx

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 126; control for the off-exchange share only (variant d, the old construction).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 11% / -4% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.70 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.88 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.60% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.88 |
| residual Sharpe after momentum and reversal | 0.68 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.90 |
| rank IC x 100 | 0.05 | 0.15 |
| IC t-stat | 0.70 | 1.58 |
| P&L t-stat, gross, unsmoothed | 2.88 | 2.73 |
| Sharpe, gross, best-net half-life | 0.90 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.56 |
| best-net half-life | 2 | 2 |
| style R² | 0.24 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.68** | 0.06 | 0.14 | 0.11 |
| unsmoothed (h0) | 0.94 | 0.68 | 0.06 | 0.14 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | -0.14 | -0.05 | 0.11 | -0.11 | 0.12 | -0.35 | 0.09 | 0.10 | -0.08 | 0.08 | 0.09 | 0.08 | 0.04 | 0.24 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.52 | 0.94 | 0.91% | 0.47% | 3.7% |
| 2 | 0.55 | 0.90 | 0.95% | 0.35% | 2.8% |
| 5 | 0.54 | 0.87 | 0.92% | 0.31% | 2.5% |
| 10 | 0.53 | 0.85 | 0.89% | 0.29% | 2.3% |
| 20 | 0.51 | 0.82 | 0.84% | 0.27% | 2.2% |
| 40 | 0.43 | 0.74 | 0.71% | 0.26% | 2.1% |
| 60 | 0.37 | 0.68 | 0.61% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.02 | 0.02 | 0.01 | 0.01 | 0.01 | 0.01 | 0.00 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 2.58 | 1.94 | 2.58 | 1.94 | 2.49 | 1.98 |
| 2013 | 0.01 | 0.08 | -0.64 | 0.08 | -0.64 | 0.03 | -0.55 |
| 2014 | 0.16 | 2.55 | 1.96 | 2.55 | 1.96 | 2.47 | 1.99 |
| 2015 | 0.01 | 1.47 | 0.85 | 1.47 | 0.85 | 1.41 | 0.88 |
| 2016 | 0.30 | 1.70 | 1.22 | 1.70 | 1.22 | 1.62 | 1.21 |
| 2017 | 0.11 | 2.38 | 1.81 | 2.38 | 1.81 | 2.29 | 1.81 |
| 2018 | -0.52 | -0.27 | -0.73 | -0.27 | -0.73 | -0.28 | -0.68 |
| 2019 | 0.14 | 2.61 | 2.06 | 2.61 | 2.06 | 2.54 | 2.07 |
| 2020 | -0.31 | -0.65 | -0.88 | -0.65 | -0.88 | -0.70 | -0.90 |
| 2021 | 0.12 | 1.32 | 0.97 | 1.32 | 0.97 | 1.32 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 25% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.60% against 1.63%).
- Against the market: long side 1.03% a year (Sharpe 1.14), short side 0.63% (Sharpe 0.65; positive = its names lagged the market); long share 62%. Raw: long 8.89%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 1.35% | 0.89 | 0.34 |
| mid | -2% | -0.03% | -0.02 | 0.35 |
| high | 19% | 0.31% | 0.43 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.035% | -2.1% | 2517 |
| NXPI@2010-08-06 | NXPI | 0.031% | 1.9% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.031% | 1.9% | 2013 |
| W@2014-10-02 | W | -0.031% | -1.9% | 1573 |
| SGMS@2004-01-02 | SGMS | -0.030% | -1.9% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.030% | -1.9% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.030% | 1.9% | 2498 |
| TWP@2004-01-02 | TREX | -0.029% | -1.8% | 2517 |
| CLR@2007-05-15 | CLR | -0.028% | -1.7% | 2517 |
| WAL@2005-06-30 | WAL | 0.028% | 1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 230.9% | 0.2231% | 1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00065 | 281.1% | 0.1835% | 1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1722% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00067 | 193.5% | -0.1303% | -0.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00108 | 106.0% | 0.1148% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00091 | 121.7% | -0.1102% | -0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00098 | 110.5% | -0.1085% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00087 | 112.4% | -0.0980% | -0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00086 | 112.2% | -0.0964% | -0.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00088 | 97.6% | -0.0857% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.09 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **15,416**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
