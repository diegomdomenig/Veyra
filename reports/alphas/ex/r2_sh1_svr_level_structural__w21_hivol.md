# r2_sh1_svr_level_structural__w21_hivol

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 21; traded among names with above-median 63-session volatility (through t-1) only.

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.04** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.89 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.18 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 14% / 3% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.46 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 2.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.84 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 1.55% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / 0.87% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.97 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.97 | 0.90 |
| residual Sharpe after momentum and reversal | 0.89 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 1.12 |
| rank IC x 100 | 0.17 | 0.20 |
| IC t-stat | 2.46 | 2.85 |
| P&L t-stat, gross, unsmoothed | 2.84 | 2.65 |
| Sharpe, gross, best-net half-life | 1.01 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 | 0.64 |
| best-net half-life | 40 | 40 |
| style R² | 0.21 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.04 | **0.89** | 0.08 | 0.08 | 0.05 |
| unsmoothed (h0) | 0.97 | 0.85 | 0.07 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.14 | 0.04 | 0.06 | -0.18 | 0.18 | -0.26 | 0.15 | 0.13 | -0.11 | 0.01 | 0.07 | -0.01 | 0.05 | 0.21 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.97 | 0.09% | 1.68% | 13.4% |
| 2 | 0.37 | 1.00 | 0.78% | 1.07% | 8.5% |
| 5 | 0.53 | 1.04 | 1.12% | 0.84% | 6.6% |
| 10 | 0.61 | 1.03 | 1.31% | 0.67% | 5.3% |
| 20 | 0.67 | 1.02 | 1.46% | 0.53% | 4.2% |
| 40 | 0.70 | 1.01 | 1.55% | 0.43% | 3.4% |
| 60 | 0.68 | 0.97 | 1.51% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.15 | 0.16 | 0.17 | 0.16 | 0.18 | 0.18 | 0.16 | 0.15 | 0.17 | 0.16 | 0.15 | 0.12 | 0.13 | 0.13 | 0.14 | 0.15 | 0.15 | 0.17 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 2.22 | 1.54 | 2.65 | 1.44 | 1.80 | 1.40 |
| 2013 | 0.32 | 1.18 | 0.35 | 1.26 | -0.21 | -0.00 | -0.47 |
| 2014 | 0.65 | 3.58 | 2.94 | 3.79 | 2.64 | 2.54 | 2.16 |
| 2015 | 0.49 | 1.99 | 1.40 | 2.73 | 1.69 | 1.46 | 1.06 |
| 2016 | 0.17 | 0.56 | 0.04 | 0.38 | -0.56 | 1.56 | 1.24 |
| 2017 | 0.06 | 1.48 | 0.88 | 1.64 | 0.53 | 1.40 | 1.04 |
| 2018 | -0.34 | -0.19 | -0.74 | -0.54 | -1.46 | 0.13 | -0.20 |
| 2019 | 0.14 | 1.15 | 0.67 | 1.04 | 0.16 | 2.18 | 1.85 |
| 2020 | -0.29 | -0.45 | -0.80 | -0.96 | -1.58 | -0.85 | -1.07 |
| 2021 | 0.17 | 1.05 | 0.66 | 0.37 | -0.37 | 1.83 | 1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.04

- Top 1% of name-days: 19% of the gross P&L (14% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 2.43% against 2.21%).
- Against the market: long side 1.38% a year (Sharpe 0.55), short side 0.84% (Sharpe 0.29; positive = its names lagged the market); long share 62%. Raw: long 9.25%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 1.13% | 0.70 | 0.40 |
| mid | 19% | 0.42% | 0.27 | 0.35 |
| high | 30% | 0.65% | 0.69 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.083% | -3.8% | 2517 |
| CD@2004-01-02 | CAR | -0.073% | -3.3% | 2517 |
| HEES@2006-01-31 | HEES | 0.062% | 2.8% | 2411 |
| NXPI@2010-08-06 | NXPI | 0.056% | 2.6% | 2517 |
| TWP@2004-01-02 | TREX | -0.048% | -2.2% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.048% | 2.2% | 1910 |
| PTCT@2013-06-20 | PTCT | 0.047% | 2.1% | 1825 |
| PCR@2004-01-02 | TPC | 0.047% | 2.1% | 2517 |
| LC@2014-12-11 | LC | 0.046% | 2.1% | 814 |
| ZGNX@2010-11-23 | ZGNX | -0.045% | -2.1% | 1573 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00191 | 230.9% | 0.4410% | 2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00196 | 193.5% | -0.3798% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00188 | 171.6% | -0.3223% | -1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00108 | 281.1% | -0.3025% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00227 | 121.7% | -0.2756% | -1.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00195 | 120.1% | -0.2338% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00169 | 130.0% | 0.2194% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00122 | 170.8% | 0.2079% | 0.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00172 | 106.0% | 0.1821% | 0.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00195 | 92.4% | -0.1799% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.97

- Top 1% of name-days: 10% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.26% against 2.02%).
- Against the market: long side 1.34% a year (Sharpe 0.52), short side 0.67% (Sharpe 0.22; positive = its names lagged the market); long share 67%. Raw: long 9.23%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.89% | 0.57 | 0.40 |
| mid | 24% | 0.48% | 0.32 | 0.35 |
| high | 32% | 0.64% | 0.69 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.075% | -3.7% | 2412 |
| CLR@2007-05-15 | CLR | -0.074% | -3.6% | 2515 |
| HEES@2006-01-31 | HEES | 0.062% | 3.1% | 2411 |
| NXPI@2010-08-06 | NXPI | 0.059% | 2.9% | 1920 |
| TWP@2004-01-02 | TREX | -0.054% | -2.7% | 2238 |
| PRTA@2012-12-21 | PRTA | 0.053% | 2.6% | 1905 |
| SYNA@2004-01-02 | SYNA | -0.049% | -2.4% | 2390 |
| PCG@2004-01-02 | PCG | -0.049% | -2.4% | 749 |
| MGNX@2013-10-10 | MGNX | 0.049% | 2.4% | 1741 |
| ZGNX@2010-11-23 | ZGNX | -0.049% | -2.4% | 1534 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00203 | 193.5% | -0.3923% | -1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00136 | 281.1% | -0.3818% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00160 | 230.9% | 0.3703% | 1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00194 | 171.6% | -0.3330% | -1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00215 | 121.7% | -0.2613% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00142 | 170.8% | 0.2428% | 1.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00209 | 110.5% | -0.2308% | -1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00199 | 114.4% | 0.2270% | 1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00178 | 120.1% | -0.2142% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00100 | 199.7% | 0.2005% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.25 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **16,844**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
