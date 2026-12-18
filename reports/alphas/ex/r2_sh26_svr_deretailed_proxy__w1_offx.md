# r2_sh26_svr_deretailed_proxy__w1_offx

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 1, dsv from the regression on the off-exchange share only.

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.37** |
| Sharpe, gross, unsmoothed | 1.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.27 / 1.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.54 / 1.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 11% / -2% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.62 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.59 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -2.39 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 11.9% |
| cost-model cost a year | 4.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / -0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.37 | 1.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.37 | 1.24 |
| residual Sharpe after momentum and reversal | 1.27 | 1.18 |
| Sharpe, gross, returns clipped at ±30% | 1.54 | 1.37 |
| rank IC x 100 | 0.09 | 0.10 |
| IC t-stat | 1.62 | 1.62 |
| P&L t-stat, gross, unsmoothed | 3.71 | 3.53 |
| Sharpe, gross, best-net half-life | 0.54 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.37 | **1.27** | 0.00 | 0.04 | 0.02 |
| unsmoothed (h0) | 1.37 | 1.27 | 0.00 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.20 | -0.04 | 0.06 | -0.01 | 0.04 | 0.09 | -0.19 | 0.04 | 0.09 | -0.09 | -0.07 | -0.07 | -0.01 | 0.08 | 0.13 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.59 | 1.37 | -11.84% | 12.99% | 103.1% |
| 2 | -4.69 | 0.82 | -5.20% | 5.86% | 46.5% |
| 5 | -2.78 | 0.57 | -3.18% | 3.59% | 28.5% |
| 10 | -1.83 | 0.52 | -2.18% | 2.54% | 20.2% |
| 20 | -1.24 | 0.49 | -1.57% | 1.94% | 15.4% |
| 40 | -0.83 | 0.50 | -1.16% | 1.61% | 12.8% |
| 60 | -0.61 | 0.54 | -0.93% | 1.49% | 11.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | -0.07 | -0.08 | -0.12 | -0.02 | 0.00 | -0.10 | -0.05 | -0.03 | 0.05 | 0.01 | 0.03 | 0.03 | 0.03 | 0.05 | 0.03 | -0.06 | 0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 3.39 | -11.93 | 3.39 | -11.93 | 0.46 | -1.23 |
| 2013 | 0.10 | 1.70 | -15.96 | 1.70 | -15.96 | 0.92 | -0.62 |
| 2014 | 0.43 | 2.74 | -12.54 | 2.74 | -12.54 | 2.76 | 1.34 |
| 2015 | 0.59 | 3.45 | -10.88 | 3.45 | -10.88 | 0.60 | -0.79 |
| 2016 | 0.11 | 3.00 | -9.91 | 3.00 | -9.91 | -0.43 | -1.68 |
| 2017 | 0.38 | 3.38 | -11.49 | 3.38 | -11.49 | 1.04 | -0.33 |
| 2018 | -0.29 | -1.00 | -14.92 | -1.00 | -14.92 | 1.02 | -0.31 |
| 2019 | -0.38 | -1.12 | -14.07 | -1.12 | -14.07 | -0.12 | -1.28 |
| 2020 | -0.10 | 0.99 | -7.74 | 0.99 | -7.74 | 0.78 | 0.13 |
| 2021 | -0.26 | -1.18 | -12.14 | -1.18 | -12.14 | -0.91 | -1.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.37

- Top 1% of name-days: 42% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.54 (return a year 1.50% against 1.40%).
- Against the market: long side 1.20% a year (Sharpe 1.80), short side 0.21% (Sharpe 0.30; positive = its names lagged the market); long share 85%. Raw: long 9.08%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.14% | 0.21 | 0.33 |
| mid | 46% | 0.64% | 0.94 | 0.33 |
| high | 44% | 0.62% | 1.06 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.039% | -2.8% | 1219 |
| MGNX@2013-10-10 | MGNX | -0.037% | -2.6% | 1709 |
| TLRY@2018-07-19 | TLRY | -0.033% | -2.3% | 554 |
| GB@2004-01-02 | ITGR | 0.033% | 2.3% | 2501 |
| YELL@2004-01-02 | YRCW | -0.030% | -2.2% | 1353 |
| PBYI@2012-10-19 | PBYI | 0.028% | 2.0% | 1918 |
| HP@2004-01-02 | HP | 0.027% | 2.0% | 2517 |
| TGI@2004-01-02 | TGI | -0.027% | -1.9% | 2517 |
| MED@2004-01-02 | MED | 0.026% | 1.8% | 2505 |
| MUR@2004-01-02 | MUR | 0.025% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00063 | 295.4% | 0.1861% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00079 | 230.9% | -0.1819% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00111 | 145.0% | -0.1608% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00091 | 170.8% | -0.1547% | -1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00098 | 151.2% | -0.1487% | -1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00077 | 168.1% | -0.1299% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00080 | 146.0% | -0.1170% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00057 | 193.5% | -0.1095% | -0.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00099 | 106.0% | -0.1046% | -0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00101 | 99.8% | 0.1012% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.25 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **65,102**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
