# r2_fq90_profit_threshold_cross__fcf_h21

Free-cash-flow crossing, decay h = 21 sessions (held 63).

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -71% / 52% / 25% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.16 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0056 / -1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 7.2% |
| cost-model cost a year | 4.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 1.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.26 |
| residual Sharpe after momentum and reversal | 0.31 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.22 |
| rank IC x 100 | 0.41 | 0.23 |
| IC t-stat | 2.16 | 1.39 |
| P&L t-stat, gross, unsmoothed | 1.48 | 0.86 |
| Sharpe, gross, best-net half-life | 0.45 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.02 |
| best-net half-life | 0 | 0 |
| style R² | 0.13 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.31** | 0.26 | 0.04 | 0.11 |
| unsmoothed (h0) | 0.45 | 0.31 | 0.26 | 0.04 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.08 | 0.13 | -0.01 | -0.01 | 0.04 | 0.31 | -0.07 | 0.10 | 0.02 | -0.15 | -0.16 | -0.09 | -0.13 | 0.20 | 0.13 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.45 | 0.51% | 0.90% | 7.2% |
| 2 | 0.00 | 0.25 | 0.02% | 0.69% | 5.4% |
| 5 | -0.07 | 0.16 | -0.26% | 0.62% | 4.9% |
| 10 | -0.05 | 0.16 | -0.19% | 0.53% | 4.2% |
| 20 | -0.09 | 0.11 | -0.33% | 0.47% | 3.7% |
| 40 | -0.19 | 0.02 | -0.59% | 0.40% | 3.2% |
| 60 | -0.20 | 0.00 | -0.61% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.39 | 0.36 | 0.33 | 0.39 | 0.44 | 0.44 | 0.44 | 0.44 | 0.38 | 0.31 | 0.37 | 0.29 | 0.28 | 0.31 | 0.19 | 0.19 | 0.24 | 0.27 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.99 | 0.09 | -0.15 | 0.09 | -0.15 | 0.09 | -0.15 |
| 2013 | 0.31 | 2.40 | 1.98 | 2.40 | 1.98 | 2.40 | 1.98 |
| 2014 | -0.12 | 1.49 | 1.11 | 1.49 | 1.11 | 1.49 | 1.11 |
| 2015 | 1.01 | -0.05 | -0.43 | -0.05 | -0.43 | -0.05 | -0.43 |
| 2016 | 0.80 | -0.07 | -0.39 | -0.07 | -0.39 | -0.07 | -0.39 |
| 2017 | -0.10 | 0.14 | -0.23 | 0.14 | -0.23 | 0.14 | -0.23 |
| 2018 | -0.71 | 1.27 | 0.96 | 1.27 | 0.96 | 1.27 | 0.96 |
| 2019 | 0.38 | 0.22 | -0.06 | 0.22 | -0.06 | 0.22 | -0.06 |
| 2020 | 0.37 | -0.74 | -0.97 | -0.74 | -0.97 | -0.74 | -0.97 |
| 2021 | 1.53 | 1.09 | 0.75 | 1.09 | 0.75 | 1.09 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: -71% of the gross P&L (52% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.45% against 1.62%).
- Against the market: long side 0.21% a year (Sharpe 0.08), short side 1.44% (Sharpe 0.43; positive = its names lagged the market); long share 13%. Raw: long 5.79%, short -4.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 1.55% | 0.64 | 0.31 |
| mid | 38% | 0.62% | 0.26 | 0.29 |
| high | -34% | -0.55% | -0.29 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.293% | 18.0% | 1047 |
| VRTX@2004-01-02 | VRTX | 0.205% | 12.6% | 2144 |
| ATW@2004-01-02 |  | -0.194% | -11.9% | 1176 |
| ZIOP@2006-09-22 | ZIOP | -0.169% | -10.4% | 616 |
| MRNA@2018-12-07 | MRNA | 0.144% | 8.9% | 494 |
| WPXw@2011-12-12 |  | -0.138% | -8.5% | 1789 |
| LPSN@2004-01-02 | LPSN | 0.137% | 8.4% | 2144 |
| ESV@2004-01-02 |  | 0.135% | 8.3% | 1441 |
| TXTR@2013-06-07 |  | -0.132% | -8.1% | 504 |
| NVTL@2004-01-02 | INSG | 0.131% | 8.0% | 455 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.02557 | 55.4% | 1.4155% | 8.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01366 | -87.3% | 1.1931% | 7.4% | yes |
| 2017-11-07 | TRUE@2014-05-16 | TRUE | 0.02665 | -35.3% | -0.9395% | -5.8% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01948 | -45.8% | -0.8932% | -5.5% |  |
| 2019-11-01 | CASA@2017-12-15 | CASA | -0.02281 | -36.0% | 0.8216% | 5.1% |  |
| 2019-11-07 | VSTO@2015-02-10 | VSTO | -0.02616 | 31.2% | -0.8151% | -5.0% |  |
| 2015-11-04 | FBST@2004-01-02 | EFOI | 0.02128 | 37.0% | 0.7872% | 4.9% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.02080 | 37.4% | 0.7788% | 4.8% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | 0.02047 | 36.0% | 0.7361% | 4.5% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.01781 | -40.8% | -0.7267% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.50 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **91,359**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
