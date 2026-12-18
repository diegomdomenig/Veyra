# r2_ps45_rule201_trigger_daily__1530_vol

__1530 sized by volatility (scale='vol').

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.09 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1296% / 18% / 851% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.68 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0156 / -2.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -1.94 |
| annual return, net of 5 bps | -1.30% |
| daily turnover | 7.9% |
| cost-model cost a year | 4.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.30% / 0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | -0.00 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.29 | -0.27 |
| residual Sharpe after momentum and reversal | -0.06 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.08 |
| rank IC x 100 | -0.15 | -0.24 |
| IC t-stat | -0.68 | -1.42 |
| P&L t-stat, gross, unsmoothed | -0.90 | -0.83 |
| Sharpe, gross, best-net half-life | -0.03 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.03 | **-0.06** | 0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.29 | -0.28 | -0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.25 | -0.34 | -0.02 | 0.08 | -0.17 | -0.00 | -0.03 | -0.05 | 0.18 | 0.04 | 0.01 | 0.22 | 0.13 | -0.07 | 0.22 | -1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.90 | -0.29 | -23.51% | 20.91% | 166.0% |
| 2 | -3.04 | -1.06 | -11.45% | 7.20% | 57.2% |
| 5 | -2.17 | -0.78 | -6.25% | 3.75% | 29.8% |
| 10 | -1.46 | -0.44 | -3.67% | 2.32% | 18.4% |
| 20 | -0.94 | -0.18 | -2.18% | 1.52% | 12.1% |
| 40 | -0.64 | -0.04 | -1.46% | 1.12% | 8.9% |
| 60 | -0.56 | -0.03 | -1.30% | 0.99% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | 0.16 | 0.12 | -0.15 | -0.05 | -0.42 | -0.41 | -0.48 | -0.25 | -0.19 | -0.16 | -0.49 | -0.17 | -0.32 | -0.23 | -0.58 | -0.26 | -0.54 | -0.02 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.56 | -0.49 | -0.90 | 0.56 | -2.54 | -0.49 | -0.90 |
| 2013 | 0.60 | -0.12 | -0.76 | -0.76 | -3.41 | -0.12 | -0.76 |
| 2014 | -1.92 | 0.20 | -0.30 | 1.23 | -1.25 | 0.20 | -0.30 |
| 2015 | -0.15 | 0.24 | -0.27 | 0.77 | -2.29 | 0.24 | -0.27 |
| 2016 | 1.41 | 0.69 | 0.13 | 0.06 | -1.86 | 0.69 | 0.13 |
| 2017 | 0.11 | -1.39 | -2.10 | -0.22 | -2.98 | -1.39 | -2.10 |
| 2018 | -0.34 | -0.95 | -1.57 | -1.11 | -3.94 | -0.95 | -1.57 |
| 2019 | 0.29 | -0.38 | -1.00 | -1.00 | -4.10 | -0.38 | -1.00 |
| 2020 | -0.12 | 0.37 | -0.17 | -2.34 | -4.84 | 0.37 | -0.17 |
| 2021 | 0.13 | 0.73 | 0.30 | -0.12 | -2.55 | 0.73 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.03

- Top 1% of name-days: 1296% of the gross P&L (18% of the absolute contributions); top 10 names: 851%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.20% against -0.06%).
- Against the market: long side -0.30% a year (Sharpe -0.21), short side 0.25% (Sharpe 0.10; positive = its names lagged the market); long share 588%. Raw: long 7.56%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | -0.04% | -0.03 | 0.35 |
| mid | 45% | -0.03% | -0.02 | 0.34 |
| high | -6% | 0.00% | 0.00 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.144% | 234.4% | 2328 |
| NTLA@2016-05-06 | NTLA | -0.091% | 148.7% | 1048 |
| NTE@2004-01-02 | NTP | -0.087% | 141.3% | 439 |
| NLNK@2011-11-11 | NLNK | -0.080% | 130.9% | 1049 |
| PBYI@2012-10-19 | PBYI | -0.070% | 114.2% | 1951 |
| RIMM@2004-01-02 | BB | 0.060% | -97.2% | 2307 |
| SPWRA@2008-09-30 | SPWR | -0.057% | 92.5% | 2331 |
| AMRS@2010-09-28 | AMRS | 0.054% | -88.4% | 296 |
| CLN@2004-01-02 | CLSN | -0.054% | 88.1% | 21 |
| ATRA@2014-10-16 | ATRA | -0.053% | 86.9% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00792 | 199.7% | -1.5827% | 257.8% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.02470 | 41.2% | -1.0173% | 165.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00245 | 295.4% | -0.7232% | 117.8% |  |
| 2017-11-02 | NTLA@2016-05-06 | NTLA | 0.03536 | -17.6% | -0.6206% | 101.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00628 | -81.2% | -0.5095% | 83.0% | yes |
| 2017-12-04 | ICHR@2016-12-09 | ICHR | 0.04346 | -10.8% | -0.4696% | 76.5% |  |
| 2016-07-06 | CCw@2015-06-19 | CC | 0.01883 | -22.5% | -0.4235% | 69.0% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.01837 | -21.1% | 0.3867% | -63.0% |  |
| 2015-10-02 | ATRA@2014-10-16 | ATRA | -0.02688 | 14.0% | -0.3776% | 61.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00235 | 145.0% | -0.3411% | 55.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: 168% of the gross P&L (61% of the absolute contributions); top 10 names: 92%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -1.10% against -2.35%).
- Against the market: long side -8.05% a year (Sharpe -1.31), short side 5.70% (Sharpe 0.76; positive = its names lagged the market); long share 343%. Raw: long -0.01%, short -2.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 151% | -3.54% | -0.69 | 0.33 |
| mid | 8% | -0.19% | -0.03 | 0.33 |
| high | -59% | 1.38% | 0.37 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 |  | -1.008% | 42.8% | 1366 |
| WATT@2014-03-28 | WATT | -0.416% | 17.7% | 663 |
| ITEK@2015-02-18 | RCKT | -0.400% | 17.0% | 466 |
| CCXI@2012-02-08 | CCXI | -0.356% | 15.1% | 478 |
| TSLA@2010-06-29 | TSLA | 0.250% | -10.6% | 2466 |
| TASR@2004-01-02 | AXON | -0.246% | 10.4% | 2224 |
| RDEN@2004-01-02 | RDEN | 0.237% | -10.1% | 1037 |
| DVAX@2004-02-19 | DVAX | 0.236% | -10.0% | 1020 |
| PTLA@2013-05-22 |  | -0.235% | 10.0% | 1411 |
| OSIS@2004-01-02 | OSIS | -0.229% | 9.7% | 2467 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.09083 | 108.0% | -9.8101% | 41.7% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | -0.08665 | 53.7% | -4.6543% | 19.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.05077 | 83.4% | -4.2333% | 18.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.03984 | 96.0% | -3.8235% | 16.3% |  |
| 2014-07-22 | HLF@2004-12-16 | HLF | 0.10023 | 25.5% | 2.5512% | -10.9% |  |
| 2014-07-10 | LL@2007-11-09 | LL | -0.09408 | -21.5% | 2.0267% | -8.6% |  |
| 2013-12-09 | OSIS@2004-01-02 | OSIS | 0.07392 | -26.8% | -1.9830% | 8.4% |  |
| 2016-09-06 | DVAX@2004-02-19 | DVAX | 0.06421 | 28.3% | 1.8186% | -7.7% |  |
| 2013-07-09 | XXIA@2004-01-02 | XXIA | 0.09361 | -19.4% | -1.8151% | 7.7% |  |
| 2020-07-22 | FE@2004-01-02 | FE | 0.08270 | -20.9% | -1.7289% | 7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.10 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **46,678**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
