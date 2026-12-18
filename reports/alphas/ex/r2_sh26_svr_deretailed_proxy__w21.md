# r2_sh26_svr_deretailed_proxy__w21

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 21 (catalogue window).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.73 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 11% / -2% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.59 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.40 |
| residual Sharpe after momentum and reversal | 0.49 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.59 |
| rank IC x 100 | 0.01 | 0.00 |
| IC t-stat | 0.25 | 0.06 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.27 |
| Sharpe, gross, best-net half-life | 0.50 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.49** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.52 | 0.49 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.18 | 0.02 | 0.01 | -0.01 | 0.02 | 0.13 | -0.11 | 0.03 | 0.06 | -0.11 | -0.10 | -0.11 | -0.06 | 0.08 | 0.09 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.59 | 0.52 | -1.63% | 1.92% | 15.2% |
| 2 | -0.98 | 0.43 | -1.02% | 1.22% | 9.7% |
| 5 | -0.72 | 0.47 | -0.76% | 1.01% | 8.1% |
| 10 | -0.59 | 0.44 | -0.65% | 0.89% | 7.0% |
| 20 | -0.50 | 0.39 | -0.58% | 0.78% | 6.2% |
| 40 | -0.29 | 0.46 | -0.36% | 0.69% | 5.5% |
| 60 | -0.17 | 0.50 | -0.23% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | -0.01 | -0.00 | 0.01 | 0.03 | 0.04 | 0.04 | 0.05 | 0.06 | 0.06 | 0.07 | 0.08 | 0.09 | 0.09 | 0.09 | 0.10 | 0.10 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 1.72 | -0.66 | 1.72 | -0.66 | -0.42 | -1.26 |
| 2013 | 0.39 | 2.12 | -0.92 | 2.12 | -0.92 | 0.33 | -0.49 |
| 2014 | 0.54 | 2.72 | 0.27 | 2.72 | 0.27 | 2.38 | 1.60 |
| 2015 | 0.17 | 0.99 | -1.25 | 0.99 | -1.25 | 0.41 | -0.41 |
| 2016 | -0.24 | -0.87 | -3.01 | -0.87 | -3.01 | -0.33 | -1.05 |
| 2017 | -0.00 | 1.21 | -1.22 | 1.21 | -1.22 | 0.48 | -0.33 |
| 2018 | -0.31 | -0.47 | -2.65 | -0.47 | -2.65 | 0.58 | -0.19 |
| 2019 | -0.09 | -1.06 | -3.10 | -1.06 | -3.10 | 0.95 | 0.25 |
| 2020 | 0.01 | 1.09 | -0.39 | 1.09 | -0.39 | 0.78 | 0.35 |
| 2021 | -0.25 | -1.42 | -3.18 | -1.42 | -3.18 | -0.05 | -0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: 24% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 0.73% against 0.53%).
- Against the market: long side 0.58% a year (Sharpe 0.87), short side -0.06% (Sharpe -0.09; positive = its names lagged the market); long share 112%. Raw: long 8.46%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.10% | -0.14 | 0.32 |
| mid | 71% | 0.38% | 0.57 | 0.33 |
| high | 48% | 0.26% | 0.44 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.036% | -6.8% | 1528 |
| YELL@2004-01-02 | YRCW | -0.036% | -6.7% | 1340 |
| ICPT@2012-10-11 | ICPT | 0.034% | 6.3% | 1968 |
| HP@2004-01-02 | HP | 0.030% | 5.6% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.029% | -5.5% | 1696 |
| NVAX@2004-01-02 | NVAX | 0.028% | 5.3% | 833 |
| CD@2004-01-02 | CAR | -0.026% | -5.0% | 2517 |
| AGIO@2013-07-24 | AGIO | 0.026% | 4.9% | 1822 |
| INSM@2004-01-02 | INSM | -0.025% | -4.8% | 2009 |
| RRGB@2004-01-02 | RRGB | 0.025% | 4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 230.9% | -0.2198% | -4.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00106 | 193.5% | -0.2048% | -3.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00058 | 295.4% | -0.1715% | -3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00094 | 171.6% | -0.1619% | -3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00098 | 146.0% | -0.1436% | -2.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00109 | 120.1% | -0.1308% | -2.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00113 | 114.4% | 0.1287% | 2.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 130.4% | -0.1252% | -2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00064 | 170.8% | 0.1098% | 2.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00090 | 119.6% | -0.1072% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.14 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **63,723**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
