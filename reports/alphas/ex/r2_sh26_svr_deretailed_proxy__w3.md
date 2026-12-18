# r2_sh26_svr_deretailed_proxy__w3

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 3 (SH12's __a_ctrl window).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 11% / -12% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.89 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.02 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -1.73 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 8.8% |
| cost-model cost a year | 2.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / -0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.56 |
| residual Sharpe after momentum and reversal | 0.81 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.75 |
| rank IC x 100 | 0.05 | 0.03 |
| IC t-stat | 0.89 | 0.55 |
| P&L t-stat, gross, unsmoothed | 2.30 | 1.70 |
| Sharpe, gross, best-net half-life | 0.48 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **0.81** | 0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.78 | 0.81 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.20 | 0.00 | 0.04 | -0.01 | 0.02 | 0.12 | -0.13 | 0.04 | 0.06 | -0.10 | -0.10 | -0.10 | -0.03 | 0.09 | 0.11 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.02 | 0.78 | -6.05% | 6.58% | 52.2% |
| 2 | -3.43 | 0.24 | -3.60% | 3.60% | 28.6% |
| 5 | -2.19 | 0.26 | -2.38% | 2.41% | 19.1% |
| 10 | -1.47 | 0.34 | -1.66% | 1.79% | 14.2% |
| 20 | -1.01 | 0.37 | -1.22% | 1.41% | 11.2% |
| 40 | -0.66 | 0.42 | -0.88% | 1.19% | 9.5% |
| 60 | -0.46 | 0.48 | -0.67% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.04 | -0.12 | -0.09 | -0.04 | -0.05 | -0.06 | -0.07 | -0.01 | 0.01 | 0.02 | 0.03 | 0.04 | 0.05 | 0.05 | 0.01 | 0.01 | -0.01 | 0.00 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | 0.09 | -8.22 | 0.09 | -8.22 | -0.06 | -1.40 |
| 2013 | 0.20 | 1.59 | -7.85 | 1.59 | -7.85 | 0.95 | -0.24 |
| 2014 | 0.44 | 2.79 | -5.00 | 2.79 | -5.00 | 2.57 | 1.45 |
| 2015 | 0.44 | 2.15 | -5.22 | 2.15 | -5.22 | 0.80 | -0.35 |
| 2016 | 0.01 | 1.14 | -5.80 | 1.14 | -5.80 | -0.59 | -1.62 |
| 2017 | 0.36 | 2.37 | -5.68 | 2.37 | -5.68 | 0.75 | -0.40 |
| 2018 | -0.31 | -0.21 | -6.91 | -0.21 | -6.91 | 0.96 | -0.13 |
| 2019 | -0.11 | -1.51 | -8.43 | -1.51 | -8.43 | 0.02 | -0.94 |
| 2020 | 0.06 | 0.98 | -3.50 | 0.98 | -3.50 | 0.81 | 0.27 |
| 2021 | -0.35 | -0.78 | -6.55 | -0.78 | -6.55 | -0.98 | -1.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: 16% of the gross P&L (11% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 0.95% against 0.78%).
- Against the market: long side 0.90% a year (Sharpe 1.39), short side -0.11% (Sharpe -0.17; positive = its names lagged the market); long share 115%. Raw: long 8.78%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.16% | -0.23 | 0.33 |
| mid | 49% | 0.38% | 0.55 | 0.33 |
| high | 72% | 0.57% | 1.03 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.043% | -5.4% | 1708 |
| SNTA@2007-02-06 | MDGL | -0.039% | -5.0% | 1215 |
| ZGNX@2010-11-23 | ZGNX | -0.039% | -4.9% | 1540 |
| ESPR@2013-06-26 | ESPR | -0.033% | -4.2% | 1728 |
| HP@2004-01-02 | HP | 0.032% | 4.0% | 2517 |
| TLRY@2018-07-19 | TLRY | -0.028% | -3.6% | 552 |
| NVAX@2004-01-02 | NVAX | 0.028% | 3.6% | 881 |
| YELL@2004-01-02 | YRCW | -0.028% | -3.5% | 1352 |
| SLCA@2012-02-01 | SLCA | 0.026% | 3.3% | 1672 |
| GME@2004-01-02 | GME | 0.026% | 3.3% | 2217 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00108 | 230.9% | -0.2504% | -3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00094 | 193.5% | -0.1813% | -2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00111 | 151.2% | -0.1684% | -2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00109 | 145.0% | -0.1575% | -2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 130.4% | -0.1473% | -1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00078 | 172.2% | -0.1346% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00093 | 134.8% | 0.1255% | 1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00080 | 146.0% | -0.1175% | -1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00068 | 170.8% | -0.1162% | -1.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00107 | 106.0% | -0.1136% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | 0.23 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **65,270**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
