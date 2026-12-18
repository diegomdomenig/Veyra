# r2_sh1_svr_level_structural__svv

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 126; short volume over consolidated volume (SV/V), K without the off-exchange share (variant c).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -59% / 11% / -38% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.38 |
| residual Sharpe after momentum and reversal | 0.27 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.44 |
| rank IC x 100 | 0.07 | 0.15 |
| IC t-stat | 0.71 | 1.56 |
| P&L t-stat, gross, unsmoothed | 0.93 | 1.10 |
| Sharpe, gross, best-net half-life | 0.29 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.12 |
| best-net half-life | 5 | 20 |
| style R² | 0.49 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.27** | -0.09 | 0.09 | 0.07 |
| unsmoothed (h0) | 0.32 | 0.27 | -0.09 | 0.09 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.02 | -0.42 | 0.01 | 0.12 | -0.45 | -0.19 | -0.19 | -0.17 | 0.11 | 0.19 | 0.31 | 0.39 | 0.28 | -0.24 | 0.49 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.32 | -0.17% | 0.57% | 4.5% |
| 2 | -0.00 | 0.31 | -0.01% | 0.39% | 3.1% |
| 5 | -0.00 | 0.29 | -0.00% | 0.34% | 2.7% |
| 10 | -0.01 | 0.27 | -0.03% | 0.31% | 2.5% |
| 20 | -0.03 | 0.26 | -0.05% | 0.29% | 2.3% |
| 40 | -0.06 | 0.22 | -0.11% | 0.28% | 2.2% |
| 60 | -0.08 | 0.19 | -0.16% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.06 | 0.06 | 0.07 | 0.08 | 0.08 | 0.08 | 0.08 | 0.07 | 0.08 | 0.07 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 1.96 | 1.38 | 1.96 | 1.38 | 1.81 | 1.40 |
| 2013 | -0.31 | -1.27 | -1.85 | -1.27 | -1.85 | -1.30 | -1.70 |
| 2014 | 0.26 | 2.32 | 1.73 | 2.32 | 1.73 | 2.30 | 1.88 |
| 2015 | -0.04 | 1.03 | 0.45 | 1.03 | 0.45 | 1.11 | 0.69 |
| 2016 | 0.77 | 2.52 | 2.04 | 2.52 | 2.04 | 2.50 | 2.16 |
| 2017 | -0.05 | 0.34 | -0.25 | 0.34 | -0.25 | 0.21 | -0.21 |
| 2018 | -0.42 | -0.14 | -0.61 | -0.14 | -0.61 | -0.32 | -0.68 |
| 2019 | 0.07 | 1.27 | 0.79 | 1.27 | 0.79 | 1.12 | 0.77 |
| 2020 | -0.82 | -2.29 | -2.55 | -2.29 | -2.55 | -2.27 | -2.46 |
| 2021 | 0.83 | 1.08 | 0.77 | 1.08 | 0.77 | 1.06 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: -59% of the gross P&L (11% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.71% against 0.65%).
- Against the market: long side 0.38% a year (Sharpe 0.38), short side 0.28% (Sharpe 0.25; positive = its names lagged the market); long share 57%. Raw: long 8.26%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 184% | 1.20% | 0.70 | 0.35 |
| mid | -53% | -0.34% | -0.29 | 0.34 |
| high | -31% | -0.20% | -0.22 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.053% | -8.2% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.043% | -6.6% | 2517 |
| SHOP@2015-05-21 | SHOP | -0.043% | -6.6% | 1406 |
| EXAS@2004-01-02 | EXAS | -0.038% | -5.9% | 2516 |
| AMD@2004-01-02 | AMD | -0.036% | -5.5% | 1531 |
| CD@2004-01-02 | CAR | -0.032% | -4.9% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.029% | 4.4% | 1910 |
| ASF@2004-01-02 | NSP | 0.028% | 4.3% | 2517 |
| TWP@2004-01-02 | TREX | -0.028% | -4.3% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.028% | -4.3% | 1594 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2261% | 3.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1942% | -3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00092 | 171.6% | -0.1572% | -2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1540% | 2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00064 | 199.7% | 0.1272% | 2.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00105 | 110.5% | -0.1161% | -1.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00106 | 109.7% | -0.1159% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00065 | 168.1% | -0.1098% | -1.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00100 | 106.0% | 0.1061% | 1.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00083 | 121.7% | -0.1014% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.01 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **15,360**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
