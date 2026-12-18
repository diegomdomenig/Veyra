# r2_sh26_svr_deretailed_proxy__vw

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 10, days weighted by the day's off-exchange volume TV (SH4: volume weighting helped).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 11% / -0% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.38 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.55 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / -0.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.72 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.72 |
| residual Sharpe after momentum and reversal | 0.82 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.89 |
| rank IC x 100 | 0.07 | 0.08 |
| IC t-stat | 1.38 | 1.40 |
| P&L t-stat, gross, unsmoothed | 2.51 | 2.26 |
| Sharpe, gross, best-net half-life | 0.44 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.82** | -0.00 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.82 | 0.82 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.13 | -0.09 | -0.03 | 0.06 | -0.20 | 0.10 | -0.19 | 0.05 | 0.09 | -0.08 | -0.04 | -0.03 | -0.02 | 0.02 | 0.14 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.55 | 0.82 | -2.54% | 3.11% | 24.6% |
| 2 | -1.50 | 0.64 | -1.53% | 1.93% | 15.4% |
| 5 | -1.05 | 0.58 | -1.12% | 1.49% | 11.8% |
| 10 | -0.76 | 0.53 | -0.86% | 1.20% | 9.5% |
| 20 | -0.57 | 0.46 | -0.69% | 0.99% | 7.8% |
| 40 | -0.36 | 0.46 | -0.48% | 0.83% | 6.6% |
| 60 | -0.27 | 0.44 | -0.38% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.04 | 0.05 | 0.04 | 0.05 | 0.06 | 0.05 | 0.05 | 0.05 | 0.04 | 0.03 | 0.05 | 0.04 | 0.06 | 0.06 | 0.06 | 0.08 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 1.05 | -2.90 | 1.05 | -2.90 | 0.64 | -0.26 |
| 2013 | 0.44 | 2.27 | -2.41 | 2.27 | -2.41 | 0.48 | -0.39 |
| 2014 | 0.59 | 3.70 | -0.39 | 3.70 | -0.39 | 2.16 | 1.30 |
| 2015 | 0.36 | 2.11 | -1.42 | 2.11 | -1.42 | 1.00 | 0.14 |
| 2016 | 0.01 | 0.94 | -2.50 | 0.94 | -2.50 | -0.34 | -1.10 |
| 2017 | 0.20 | 1.61 | -2.37 | 1.61 | -2.37 | 0.85 | -0.10 |
| 2018 | -0.41 | -0.54 | -3.89 | -0.54 | -3.89 | 0.07 | -0.79 |
| 2019 | -0.09 | -1.03 | -4.25 | -1.03 | -4.25 | 1.25 | 0.55 |
| 2020 | 0.00 | 0.75 | -1.54 | 0.75 | -1.54 | 0.06 | -0.39 |
| 2021 | -0.25 | -1.31 | -4.21 | -1.31 | -4.21 | -0.60 | -1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: 13% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 0.96% against 0.81%).
- Against the market: long side 0.80% a year (Sharpe 1.19), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 8.68%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.41% | 0.58 | 0.33 |
| mid | 17% | 0.14% | 0.21 | 0.33 |
| high | 32% | 0.26% | 0.49 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.042% | -5.1% | 1535 |
| CTMX@2015-10-08 | CTMX | -0.036% | -4.4% | 907 |
| ICPT@2012-10-11 | ICPT | 0.035% | 4.4% | 1975 |
| GME@2004-01-02 | GME | 0.033% | 4.1% | 2207 |
| HEES@2006-01-31 | HEES | 0.032% | 3.9% | 2373 |
| IIVI@2004-01-02 | IIVI | 0.031% | 3.9% | 2517 |
| HP@2004-01-02 | HP | 0.029% | 3.6% | 2517 |
| YELL@2004-01-02 | YRCW | -0.029% | -3.6% | 1347 |
| MGNX@2013-10-10 | MGNX | -0.028% | -3.5% | 1703 |
| ESPR@2013-06-26 | ESPR | -0.027% | -3.4% | 1723 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00115 | 230.9% | -0.2663% | -3.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00103 | 193.5% | -0.1985% | -2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00098 | 146.0% | -0.1438% | -1.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00109 | 119.6% | -0.1305% | -1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00110 | 114.4% | 0.1257% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00068 | 171.6% | -0.1161% | -1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00079 | 134.8% | 0.1071% | 1.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00105 | 101.1% | 0.1064% | 1.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00108 | 95.9% | -0.1031% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00071 | 145.0% | -0.1024% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.13 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **64,269**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
