# r2_sh1_svr_level_structural__z

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 126; z transform (tails weigh more).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 12% / -10% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.68 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.51 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.60% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.94 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.94 |
| residual Sharpe after momentum and reversal | 0.70 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.97 |
| rank IC x 100 | 0.13 | 0.17 |
| IC t-stat | 1.68 | 2.26 |
| P&L t-stat, gross, unsmoothed | 2.51 | 2.70 |
| Sharpe, gross, best-net half-life | 0.85 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.61 |
| best-net half-life | 10 | 10 |
| style R² | 0.24 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.70** | 0.08 | 0.07 | 0.07 |
| unsmoothed (h0) | 0.88 | 0.70 | 0.08 | 0.07 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | -0.11 | -0.01 | 0.09 | -0.12 | 0.18 | -0.33 | 0.16 | 0.10 | -0.14 | 0.04 | 0.06 | 0.05 | 0.08 | 0.24 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.42 | 0.88 | 0.71% | 0.54% | 4.3% |
| 2 | 0.52 | 0.88 | 0.89% | 0.38% | 3.0% |
| 5 | 0.53 | 0.86 | 0.91% | 0.33% | 2.6% |
| 10 | 0.53 | 0.85 | 0.91% | 0.30% | 2.4% |
| 20 | 0.52 | 0.83 | 0.90% | 0.28% | 2.2% |
| 40 | 0.47 | 0.77 | 0.80% | 0.26% | 2.1% |
| 60 | 0.42 | 0.72 | 0.71% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.07 | 0.07 | 0.07 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 3.26 | 2.51 | 3.26 | 2.51 | 3.12 | 2.62 |
| 2013 | -0.05 | 0.32 | -0.50 | 0.32 | -0.50 | 0.20 | -0.36 |
| 2014 | 0.22 | 2.64 | 1.96 | 2.64 | 1.96 | 2.29 | 1.83 |
| 2015 | 0.02 | 1.40 | 0.73 | 1.40 | 0.73 | 1.42 | 0.94 |
| 2016 | 0.36 | 1.50 | 1.01 | 1.50 | 1.01 | 1.33 | 0.98 |
| 2017 | 0.19 | 2.53 | 1.93 | 2.53 | 1.93 | 2.20 | 1.78 |
| 2018 | -0.45 | -0.31 | -0.81 | -0.31 | -0.81 | -0.28 | -0.64 |
| 2019 | 0.27 | 2.75 | 2.13 | 2.75 | 2.13 | 2.44 | 2.01 |
| 2020 | -0.23 | -1.34 | -1.62 | -1.34 | -1.62 | -0.89 | -1.09 |
| 2021 | 0.40 | 1.13 | 0.77 | 1.13 | 0.77 | 1.16 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 11% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.51% against 1.50%).
- Against the market: long side 0.90% a year (Sharpe 0.98), short side 0.60% (Sharpe 0.62; positive = its names lagged the market); long share 60%. Raw: long 8.78%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 1.34% | 0.91 | 0.35 |
| mid | -8% | -0.11% | -0.09 | 0.35 |
| high | 18% | 0.28% | 0.40 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.049% | -3.3% | 2517 |
| ALLK@2018-07-19 | ALLK | -0.036% | -2.4% | 609 |
| NXPI@2010-08-06 | NXPI | 0.033% | 2.2% | 2517 |
| WAL@2005-06-30 | WAL | 0.032% | 2.2% | 2517 |
| TWP@2004-01-02 | TREX | -0.031% | -2.1% | 2517 |
| USNA@2004-01-02 | USNA | -0.031% | -2.0% | 2517 |
| Z@2011-07-20 | Z | -0.031% | -2.0% | 2390 |
| AMD@2004-01-02 | AMD | -0.031% | -2.0% | 1531 |
| CTRN@2005-05-18 | CTRN | 0.031% | 2.0% | 2498 |
| W@2014-10-02 | W | -0.031% | -2.0% | 1573 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 230.9% | 0.2492% | 1.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00151 | 110.5% | -0.1670% | -1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00118 | 112.2% | -0.1326% | -0.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00121 | 106.0% | 0.1282% | 0.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00170 | -72.0% | 0.1225% | 0.8% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00110 | 108.3% | -0.1188% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00096 | 121.7% | -0.1169% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00092 | 124.5% | -0.1151% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00039 | 295.4% | 0.1143% | 0.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00145 | 72.5% | -0.1048% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.15 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **15,500**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
