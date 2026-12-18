# r2_sh1_svr_level_structural__hivol

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 126; traded among names with above-median 63-session volatility (through t-1) only (catalogue: stronger among volatile names).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.04** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.84 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.03 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 14% / 1% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.41 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.92 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.73 |
| Sharpe, net, traded one session later | 0.71 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 1.51% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / 0.83% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.96 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 1.00 | 0.95 |
| residual Sharpe after momentum and reversal | 0.84 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.98 |
| rank IC x 100 | 0.16 | 0.18 |
| IC t-stat | 2.41 | 2.56 |
| P&L t-stat, gross, unsmoothed | 2.92 | 2.75 |
| Sharpe, gross, best-net half-life | 1.04 | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 | 0.69 |
| best-net half-life | 20 | 20 |
| style R² | 0.22 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.04 | **0.84** | 0.12 | 0.10 | 0.10 |
| unsmoothed (h0) | 1.00 | 0.90 | 0.11 | 0.03 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | -0.13 | 0.04 | 0.06 | -0.17 | 0.24 | -0.23 | 0.22 | 0.12 | -0.13 | -0.01 | 0.04 | -0.02 | 0.08 | 0.22 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.48 | 1.00 | 1.03% | 0.85% | 6.8% |
| 2 | 0.61 | 1.01 | 1.28% | 0.60% | 4.7% |
| 5 | 0.65 | 1.01 | 1.36% | 0.50% | 4.0% |
| 10 | 0.69 | 1.02 | 1.44% | 0.44% | 3.5% |
| 20 | 0.73 | 1.04 | 1.51% | 0.39% | 3.1% |
| 40 | 0.70 | 0.99 | 1.45% | 0.35% | 2.8% |
| 60 | 0.65 | 0.93 | 1.35% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.14 | 0.13 | 0.14 | 0.14 | 0.15 | 0.14 | 0.12 | 0.12 | 0.11 | 0.12 | 0.12 | 0.11 | 0.12 | 0.10 | 0.12 | 0.11 | 0.10 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 1.06 | 0.65 | 1.38 | 0.68 | 1.06 | 0.65 |
| 2013 | -0.11 | -0.25 | -0.71 | -0.15 | -0.94 | -0.25 | -0.71 |
| 2014 | 0.20 | 2.29 | 1.91 | 2.81 | 2.17 | 2.29 | 1.91 |
| 2015 | 0.12 | 1.19 | 0.81 | 1.45 | 0.83 | 1.19 | 0.81 |
| 2016 | 0.35 | 1.37 | 1.05 | 1.25 | 0.74 | 1.37 | 1.05 |
| 2017 | 0.28 | 1.89 | 1.56 | 2.27 | 1.68 | 1.89 | 1.56 |
| 2018 | -0.23 | 0.26 | -0.05 | 0.07 | -0.44 | 0.26 | -0.05 |
| 2019 | 0.35 | 2.51 | 2.18 | 2.53 | 2.00 | 2.51 | 2.18 |
| 2020 | -0.11 | -0.43 | -0.67 | -1.19 | -1.58 | -0.43 | -0.67 |
| 2021 | 0.46 | 1.71 | 1.47 | 1.49 | 1.08 | 1.71 | 1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.04

- Top 1% of name-days: 22% of the gross P&L (14% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 2.07% against 2.15%).
- Against the market: long side 1.34% a year (Sharpe 0.55), short side 0.83% (Sharpe 0.31; positive = its names lagged the market); long share 62%. Raw: long 9.19%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.47% | 0.78 | 0.40 |
| mid | 9% | 0.19% | 0.11 | 0.35 |
| high | 22% | 0.48% | 0.57 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | 0.063% | 2.9% | 2517 |
| CD@2004-01-02 | CAR | -0.063% | -2.9% | 2517 |
| NXPI@2010-08-06 | NXPI | 0.059% | 2.7% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.055% | 2.6% | 1910 |
| EXAS@2004-01-02 | EXAS | -0.053% | -2.5% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.048% | 2.2% | 1741 |
| TDOC@2015-07-01 | TDOC | -0.047% | -2.2% | 1341 |
| AMC@2013-12-18 | AMC | 0.047% | 2.2% | 1469 |
| CREE@2004-01-02 | WOLF | -0.046% | -2.1% | 2517 |
| ISIS@2004-01-02 | IONS | -0.045% | -2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00189 | 230.9% | 0.4355% | 2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00095 | 295.4% | 0.2810% | 1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00086 | 281.1% | 0.2431% | 1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00188 | 112.2% | -0.2114% | -1.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00180 | 106.0% | 0.1909% | 0.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00233 | -72.0% | 0.1675% | 0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00146 | 109.7% | -0.1606% | -0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00131 | 121.7% | -0.1596% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00140 | 112.4% | -0.1579% | -0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00125 | 124.5% | -0.1551% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: 2% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 2.14% against 2.13%).
- Against the market: long side 1.36% a year (Sharpe 0.52), short side 0.77% (Sharpe 0.26; positive = its names lagged the market); long share 64%. Raw: long 9.25%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.40% | 0.78 | 0.40 |
| mid | 9% | 0.19% | 0.11 | 0.35 |
| high | 26% | 0.55% | 0.62 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.070% | -3.3% | 2412 |
| NXPI@2010-08-06 | NXPI | 0.065% | 3.0% | 1920 |
| TWP@2004-01-02 | TREX | -0.058% | -2.7% | 2238 |
| CTRN@2005-05-18 | CTRN | 0.056% | 2.6% | 2438 |
| GME@2004-01-02 | GME | 0.056% | 2.6% | 2174 |
| PRTA@2012-12-21 | PRTA | 0.055% | 2.6% | 1905 |
| CLR@2007-05-15 | CLR | -0.054% | -2.5% | 2515 |
| SGMS@2004-01-02 | SGMS | -0.052% | -2.4% | 2517 |
| AMC@2013-12-18 | AMC | 0.049% | 2.3% | 1224 |
| CREE@2004-01-02 | WOLF | -0.049% | -2.3% | 2478 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00188 | 230.9% | 0.4335% | 2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00106 | 295.4% | 0.3135% | 1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00091 | 281.1% | 0.2548% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00126 | 193.5% | -0.2436% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00191 | 121.7% | -0.2325% | -1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00209 | 110.5% | -0.2313% | -1.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00197 | 106.0% | 0.2090% | 1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00183 | 112.2% | -0.2054% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1750% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00179 | 95.2% | 0.1704% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.29 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **15,710**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
