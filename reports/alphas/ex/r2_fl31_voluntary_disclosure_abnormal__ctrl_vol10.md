# r2_fl31_voluntary_disclosure_abnormal__ctrl_vol10

FL31 control: the number of voluntary 8-Ks (items within 7.01, 8.01, 9.01; non-earnings, non-M&A) known on rows t-10 .. t-1.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.50** |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.47 / -0.42 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.70 / -0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -177% / 18% / 15% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.97 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.91 |
| Sharpe, net, traded one session later | -1.00 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.57% / -0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.50 | -0.39 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | -0.50 | -0.59 |
| residual Sharpe after momentum and reversal | -0.47 | -0.44 |
| Sharpe, gross, returns clipped at ±30% | -0.70 | -0.63 |
| rank IC x 100 | 0.05 | -0.06 |
| IC t-stat | 0.48 | -0.56 |
| P&L t-stat, gross, unsmoothed | -1.62 | -1.95 |
| Sharpe, gross, best-net half-life | -0.51 | -0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.97 | -0.81 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.50 | **-0.47** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | -0.50 | -0.42 | -0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.10 | -0.05 | -0.09 | 0.03 | 0.10 | -0.19 | -0.06 | -0.16 | 0.01 | 0.18 | 0.14 | 0.04 | 0.16 | -0.09 | 0.11 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.30 | -0.50 | -3.42% | 2.43% | 19.3% |
| 2 | -1.91 | -0.50 | -2.70% | 1.75% | 13.9% |
| 5 | -1.80 | -0.61 | -2.40% | 1.34% | 10.6% |
| 10 | -1.59 | -0.64 | -2.07% | 0.99% | 7.8% |
| 20 | -1.30 | -0.58 | -1.71% | 0.69% | 5.5% |
| 40 | -1.07 | -0.54 | -1.50% | 0.50% | 3.9% |
| 60 | -0.97 | -0.51 | -1.40% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.08 | 0.07 | 0.04 | 0.06 | -0.05 | -0.00 | -0.01 | -0.04 | 0.00 | -0.07 | -0.03 | -0.08 | -0.11 | -0.13 | -0.14 | -0.17 | -0.14 | -0.07 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.62 | -0.96 | 0.31 | -1.75 | 0.66 | 0.25 |
| 2013 | 0.19 | -1.04 | -2.84 | -1.07 | -3.37 | -0.37 | -0.97 |
| 2014 | -0.62 | -0.52 | -1.73 | -0.25 | -1.84 | 0.31 | -0.03 |
| 2015 | -0.36 | -0.32 | -2.01 | 0.46 | -1.60 | -1.40 | -1.94 |
| 2016 | 0.44 | -0.41 | -1.89 | -0.57 | -2.55 | -0.38 | -0.90 |
| 2017 | 0.54 | -0.31 | -1.98 | -0.49 | -2.61 | 0.43 | -0.17 |
| 2018 | -0.40 | -0.94 | -2.46 | -1.30 | -3.21 | -2.77 | -3.30 |
| 2019 | 0.11 | -0.13 | -1.48 | 0.06 | -1.80 | 0.21 | -0.32 |
| 2020 | 0.63 | -1.46 | -2.58 | -1.34 | -2.67 | -1.49 | -1.89 |
| 2021 | -0.26 | -0.23 | -1.47 | -0.48 | -2.07 | -0.40 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.50

- Top 1% of name-days: -177% of the gross P&L (18% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe -0.70 (return a year -0.91% against -0.70%).
- Against the market: long side -0.64% a year (Sharpe -0.44), short side -0.06% (Sharpe -0.08; positive = its names lagged the market); long share 92%. Raw: long 7.22%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | 0.18% | 0.21 | 0.30 |
| mid | 84% | -0.59% | -0.57 | 0.32 |
| high | 42% | -0.29% | -0.35 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.155% | -22.1% | 2014 |
| MGNX@2013-10-10 | MGNX | 0.070% | -10.0% | 1742 |
| BLUE@2013-06-19 | BLUE | -0.065% | 9.3% | 1868 |
| PBYI@2012-10-19 | PBYI | -0.063% | 9.0% | 1951 |
| ACTG@2004-01-02 | ACTG | -0.053% | 7.6% | 1007 |
| GME@2004-01-02 | GME | -0.053% | 7.6% | 2285 |
| MARA@2014-07-28 | MARA | 0.050% | -7.1% | 251 |
| NKTR@2004-01-02 | NKTR | -0.049% | 6.9% | 2517 |
| RIG@2004-01-02 | RIG | -0.048% | 6.9% | 1950 |
| RUTH@2005-08-09 | RUTH | -0.047% | 6.8% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00393 | 281.1% | 1.1059% | -15.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00288 | 199.7% | 0.5760% | -8.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00197 | 230.9% | 0.4538% | -6.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00330 | 130.4% | 0.4298% | -6.1% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00373 | 81.4% | 0.3034% | -4.3% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00418 | 61.6% | 0.2574% | -3.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00268 | 92.6% | 0.2483% | -3.5% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.00424 | 57.2% | 0.2426% | -3.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00252 | 96.0% | 0.2420% | -3.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00265 | -85.4% | -0.2261% | 3.2% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.50

- Top 1% of name-days: -214% of the gross P&L (20% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe -0.66 (return a year -0.89% against -0.74%).
- Against the market: long side -0.73% a year (Sharpe -0.46), short side -0.02% (Sharpe -0.03; positive = its names lagged the market); long share 97%. Raw: long 7.15%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | 0.19% | 0.21 | 0.30 |
| mid | 95% | -0.70% | -0.64 | 0.32 |
| high | 31% | -0.23% | -0.27 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.157% | -21.3% | 2014 |
| MGNX@2013-10-10 | MGNX | 0.089% | -12.0% | 1742 |
| BLUE@2013-06-19 | BLUE | -0.074% | 10.0% | 1868 |
| PBYI@2012-10-19 | PBYI | -0.070% | 9.4% | 1951 |
| SM@2004-01-02 | SM | 0.056% | -7.6% | 2307 |
| ACTG@2004-01-02 | ACTG | -0.056% | 7.6% | 1007 |
| PRTA@2012-12-21 | PRTA | 0.055% | -7.5% | 1911 |
| PATK@2004-01-02 | PATK | 0.054% | -7.3% | 1491 |
| NAV@2004-01-02 |  | 0.054% | -7.2% | 2411 |
| RUTH@2005-08-09 | RUTH | -0.051% | 6.9% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00411 | 281.1% | 1.1544% | -15.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00260 | 230.9% | 0.6005% | -8.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00276 | 199.7% | 0.5518% | -7.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00367 | 130.4% | 0.4782% | -6.5% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00409 | 81.4% | 0.3327% | -4.5% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00438 | 61.6% | 0.2697% | -3.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00256 | 96.0% | 0.2458% | -3.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00283 | -81.2% | -0.2298% | 3.1% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00264 | 81.6% | 0.2154% | -2.9% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.00375 | 57.2% | 0.2143% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.04 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **31,194**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
