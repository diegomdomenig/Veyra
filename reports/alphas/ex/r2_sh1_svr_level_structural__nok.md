# r2_sh1_svr_level_structural__nok

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 126; no structural controls (diagnostic: what K removes).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 11% / -4% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.69 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.54% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.78 |
| residual Sharpe after momentum and reversal | 0.61 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.80 |
| rank IC x 100 | 0.03 | 0.08 |
| IC t-stat | 0.36 | 0.92 |
| P&L t-stat, gross, unsmoothed | 2.69 | 2.44 |
| Sharpe, gross, best-net half-life | 0.84 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.45 |
| best-net half-life | 2 | 2 |
| style R² | 0.23 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.61** | 0.06 | 0.14 | 0.11 |
| unsmoothed (h0) | 0.87 | 0.61 | 0.06 | 0.14 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.12 | -0.06 | 0.11 | -0.09 | 0.13 | -0.35 | 0.10 | 0.08 | -0.07 | 0.07 | 0.08 | 0.07 | 0.04 | 0.23 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.46 | 0.87 | 0.80% | 0.45% | 3.6% |
| 2 | 0.49 | 0.84 | 0.84% | 0.34% | 2.7% |
| 5 | 0.48 | 0.81 | 0.81% | 0.31% | 2.4% |
| 10 | 0.47 | 0.79 | 0.78% | 0.29% | 2.3% |
| 20 | 0.45 | 0.77 | 0.74% | 0.27% | 2.2% |
| 40 | 0.37 | 0.68 | 0.61% | 0.26% | 2.1% |
| 60 | 0.31 | 0.62 | 0.50% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.00 | -0.00 | -0.00 | -0.01 | -0.02 | -0.02 | -0.02 | -0.02 | -0.02 | -0.03 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 2.56 | 1.95 | 2.56 | 1.95 | 2.51 | 2.01 |
| 2013 | 0.07 | 0.58 | -0.14 | 0.58 | -0.14 | 0.49 | -0.09 |
| 2014 | 0.09 | 2.30 | 1.72 | 2.30 | 1.72 | 2.20 | 1.72 |
| 2015 | -0.01 | 1.36 | 0.76 | 1.36 | 0.76 | 1.32 | 0.81 |
| 2016 | 0.27 | 1.61 | 1.13 | 1.61 | 1.13 | 1.55 | 1.14 |
| 2017 | 0.12 | 2.27 | 1.71 | 2.27 | 1.71 | 2.19 | 1.71 |
| 2018 | -0.50 | -0.24 | -0.69 | -0.24 | -0.69 | -0.27 | -0.67 |
| 2019 | 0.14 | 2.54 | 1.99 | 2.54 | 1.99 | 2.51 | 2.04 |
| 2020 | -0.33 | -0.82 | -1.04 | -0.82 | -1.04 | -0.86 | -1.06 |
| 2021 | -0.02 | 1.20 | 0.83 | 1.20 | 0.83 | 1.19 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 28% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.47% against 1.50%).
- Against the market: long side 0.97% a year (Sharpe 1.10), short side 0.56% (Sharpe 0.59; positive = its names lagged the market); long share 63%. Raw: long 8.82%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.26% | 0.83 | 0.34 |
| mid | -5% | -0.07% | -0.05 | 0.35 |
| high | 21% | 0.31% | 0.44 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.036% | -2.4% | 2517 |
| NXPI@2010-08-06 | NXPI | 0.033% | 2.2% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.032% | 2.1% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.032% | -2.1% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.031% | -2.1% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.030% | 2.0% | 2013 |
| W@2014-10-02 | W | -0.030% | -2.0% | 1573 |
| WAL@2005-06-30 | WAL | 0.029% | 1.9% | 2517 |
| TWP@2004-01-02 | TREX | -0.028% | -1.9% | 2517 |
| CLR@2007-05-15 | CLR | -0.028% | -1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2263% | 1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00064 | 281.1% | 0.1799% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00056 | 295.4% | 0.1652% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00071 | 193.5% | -0.1380% | -0.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00107 | 106.0% | 0.1138% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00092 | 121.7% | -0.1124% | -0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00098 | 110.5% | -0.1085% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00086 | 112.2% | -0.0969% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00086 | 112.4% | -0.0968% | -0.6% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00121 | -72.0% | 0.0872% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.07 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **15,458**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
