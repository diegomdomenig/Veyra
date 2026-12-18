# r2_pr46_lottery_x_cgo__hi_lowpx

As __hi252 among names priced below the universe median (retail).

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.83 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.05 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -75% / 15% / -1% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 2.17 |
| IC t-stat (Newey-West, 10 lags) | 6.47 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 7.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.71 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.29% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.96% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.61 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | 0.87 | 0.58 |
| residual Sharpe after momentum and reversal | 0.83 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.70 |
| rank IC x 100 | 0.40 | 0.43 |
| IC t-stat | 6.47 | 6.30 |
| P&L t-stat, gross, unsmoothed | 2.71 | 1.81 |
| Sharpe, gross, best-net half-life | 0.90 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.30 |
| best-net half-life | 40 | 20 |
| style R² | 0.33 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.95 | **0.83** | 0.15 | 0.04 | 0.10 |
| unsmoothed (h0) | 0.87 | 0.70 | 0.13 | 0.09 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.09 | -0.24 | 0.06 | 0.04 | -0.19 | 0.31 | -0.06 | 0.12 | 0.33 | -0.00 | -0.01 | 0.23 | 0.05 | -0.03 | 0.33 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.87 | -0.90% | 2.66% | 21.1% |
| 2 | 0.23 | 0.93 | 0.52% | 1.36% | 10.8% |
| 5 | 0.38 | 0.93 | 0.86% | 0.97% | 7.7% |
| 10 | 0.50 | 0.95 | 1.12% | 0.75% | 5.9% |
| 20 | 0.58 | 0.95 | 1.28% | 0.58% | 4.6% |
| 40 | 0.58 | 0.90 | 1.29% | 0.46% | 3.7% |
| 60 | 0.56 | 0.86 | 1.25% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.39 | 0.39 | 0.36 | 0.38 | 0.40 | 0.34 | 0.33 | 0.32 | 0.30 | 0.33 | 0.27 | 0.29 | 0.28 | 0.27 | 0.29 | 0.27 | 0.30 | 0.29 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 0.89 | 0.34 | 1.55 | -0.02 | 0.36 | -0.04 |
| 2013 | 0.59 | 0.07 | -0.56 | 1.27 | -0.83 | -0.39 | -0.81 |
| 2014 | 0.61 | 1.58 | 1.03 | 1.70 | 0.01 | 1.42 | 1.05 |
| 2015 | 0.50 | 2.28 | 1.75 | 1.72 | 0.31 | 2.38 | 2.00 |
| 2016 | 0.51 | 2.45 | 1.96 | 2.24 | 0.88 | 2.06 | 1.71 |
| 2017 | 0.25 | -0.31 | -0.82 | -0.07 | -1.52 | 0.53 | 0.20 |
| 2018 | -0.04 | 0.44 | -0.10 | 0.06 | -1.62 | 0.89 | 0.53 |
| 2019 | 0.57 | 1.27 | 0.81 | 1.58 | 0.24 | 0.49 | 0.16 |
| 2020 | 0.14 | 0.60 | 0.29 | -0.02 | -0.74 | 0.51 | 0.25 |
| 2021 | 0.42 | 0.86 | 0.52 | 0.58 | -0.58 | 1.07 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.95

- Top 1% of name-days: -75% of the gross P&L (15% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 2.25% against 2.12%).
- Against the market: long side 1.37% a year (Sharpe 0.58), short side 0.77% (Sharpe 0.26; positive = its names lagged the market); long share 64%. Raw: long 9.23%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.28% | 0.81 | 0.47 |
| mid | 25% | 0.54% | 0.43 | 0.33 |
| high | 14% | 0.30% | 0.32 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | -0.068% | -3.2% | 2517 |
| APA@2004-01-02 | APA | 0.064% | 3.0% | 1082 |
| NKTR@2004-01-02 | NKTR | -0.062% | -2.9% | 2517 |
| OII@2004-01-02 | OII | 0.060% | 2.8% | 1181 |
| MGNX@2013-10-10 | MGNX | -0.057% | -2.7% | 1560 |
| OAS@2010-06-17 | OAS | -0.056% | -2.6% | 1858 |
| TPIC@2016-07-22 | TPIC | 0.055% | 2.6% | 595 |
| TUP@2004-01-02 | TUP | 0.053% | 2.5% | 790 |
| NAV@2004-01-02 |  | -0.053% | -2.5% | 2316 |
| CLVS@2011-11-16 | CLVS | 0.050% | 2.4% | 1680 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00229 | 230.9% | -0.5286% | -2.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00222 | 121.7% | -0.2699% | -1.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00246 | 97.6% | -0.2404% | -1.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00241 | 98.0% | 0.2358% | 1.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00245 | 95.1% | -0.2329% | -1.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00219 | 106.0% | -0.2317% | -1.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00267 | 85.3% | 0.2276% | 1.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00272 | -82.8% | -0.2256% | -1.1% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00117 | 193.5% | -0.2255% | -1.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00225 | 96.0% | -0.2159% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: -44% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.14% against 2.00%).
- Against the market: long side 1.69% a year (Sharpe 0.66), short side 0.32% (Sharpe 0.11; positive = its names lagged the market); long share 84%. Raw: long 9.56%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.96% | 0.62 | 0.47 |
| mid | 26% | 0.53% | 0.41 | 0.33 |
| high | 26% | 0.52% | 0.54 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EQT@2004-01-02 | EQT | -0.082% | -4.1% | 830 |
| RAD@2004-01-02 | RAD | -0.074% | -3.7% | 1308 |
| IMMU@2004-01-02 | IMMU | 0.067% | 3.4% | 695 |
| CLVS@2011-11-16 | CLVS | 0.066% | 3.3% | 999 |
| ANGI@2011-11-17 | ANGI | -0.065% | -3.2% | 1853 |
| OMER@2009-10-08 | OMER | -0.061% | -3.1% | 1560 |
| APA@2004-01-02 | APA | 0.061% | 3.0% | 1062 |
| OAS@2010-06-17 | OAS | -0.057% | -2.9% | 1367 |
| WLL@2004-01-02 | WLL | 0.057% | 2.8% | 1225 |
| BKS@2004-01-02 | BKS | -0.056% | -2.8% | 1654 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00230 | 230.9% | -0.5315% | -2.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00253 | 130.4% | 0.3302% | 1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00174 | 172.2% | -0.2991% | -1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00173 | 170.8% | -0.2961% | -1.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00346 | 85.3% | 0.2951% | 1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00251 | 112.4% | 0.2817% | 1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00145 | 193.5% | -0.2800% | -1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00285 | 98.0% | 0.2790% | 1.4% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00393 | 70.5% | 0.2769% | 1.4% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00316 | -82.8% | -0.2617% | -1.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.50 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **28,618**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
