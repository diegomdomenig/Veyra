# r2_nw8_soft_news_reversal__att_w6

As __att over 6 sessions.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.28 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.89 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 13.7% |
| cost-model cost a year | 4.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 1.11% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.63 |
| residual Sharpe after momentum and reversal | 0.28 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.64 |
| rank IC x 100 | 0.01 | 0.11 |
| IC t-stat | 0.07 | 0.70 |
| P&L t-stat, gross, unsmoothed | 2.05 | 1.61 |
| Sharpe, gross, best-net half-life | 0.67 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.05 |
| best-net half-life | 20 | 40 |
| style R² | 0.56 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.28** | 0.01 | 0.66 | 0.88 |
| unsmoothed (h0) | 0.84 | 0.28 | 0.01 | 0.66 | 0.88 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.32 | 0.00 | -0.11 | 0.06 | 0.33 | -0.45 | -0.43 | -0.13 | -0.32 | 0.20 | 0.28 | 0.19 | 0.22 | -0.07 | 0.56 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.89 | 0.84 | -4.93% | 6.88% | 54.6% |
| 2 | -0.75 | 0.78 | -2.21% | 4.27% | 33.9% |
| 5 | -0.34 | 0.78 | -1.04% | 3.14% | 24.9% |
| 10 | -0.05 | 0.79 | -0.17% | 2.37% | 18.8% |
| 20 | 0.06 | 0.67 | 0.18% | 1.72% | 13.7% |
| 40 | 0.02 | 0.47 | 0.08% | 1.25% | 9.9% |
| 60 | -0.02 | 0.36 | -0.05% | 1.04% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.00 | -0.03 | -0.18 | -0.14 | -0.11 | -0.05 | -0.00 | -0.01 | 0.01 | 0.10 | 0.05 | -0.00 | -0.07 | -0.01 | -0.03 | -0.06 | -0.03 | -0.01 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 2.63 | -3.10 | 2.63 | -3.10 | 2.51 | 1.60 |
| 2013 | 0.28 | 2.35 | -3.79 | 2.35 | -3.79 | 0.88 | -0.30 |
| 2014 | -0.33 | -0.34 | -4.64 | -0.34 | -4.64 | -0.26 | -1.03 |
| 2015 | -0.02 | 0.81 | -2.94 | 0.81 | -2.94 | -0.88 | -1.52 |
| 2016 | -0.36 | -1.21 | -5.23 | -1.21 | -5.23 | 0.73 | -0.06 |
| 2017 | 0.10 | 0.89 | -3.89 | 0.89 | -3.89 | 0.79 | -0.13 |
| 2018 | -0.07 | 0.51 | -4.04 | 0.51 | -4.04 | -0.31 | -1.16 |
| 2019 | -0.31 | 0.10 | -3.73 | 0.10 | -3.73 | 1.72 | 0.92 |
| 2020 | 0.47 | 1.98 | 0.78 | 1.98 | 0.78 | 0.99 | 0.69 |
| 2021 | 0.08 | 0.86 | -1.49 | 0.86 | -1.49 | 1.14 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 37% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.15% against 2.20%).
- Against the market: long side 1.08% a year (Sharpe 0.87), short side 1.13% (Sharpe 0.76; positive = its names lagged the market); long share 49%. Raw: long 8.93%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.47% | 0.40 | 0.38 |
| mid | 44% | 0.97% | 0.87 | 0.34 |
| high | 34% | 0.75% | 0.78 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.029% | 1.3% | 2055 |
| HOLI@2008-08-01 | HOLI | 0.029% | 1.3% | 2390 |
| MGNX@2013-10-10 | MGNX | 0.029% | 1.3% | 1742 |
| SGMO@2004-01-02 | SGMO | 0.029% | 1.3% | 1890 |
| CHRS@2014-11-06 | CHRS | 0.027% | 1.2% | 1491 |
| ASF@2004-01-02 | NSP | -0.027% | -1.2% | 2517 |
| LCI@2004-01-02 | LCI | 0.026% | 1.2% | 1639 |
| AAVL@2014-07-31 | ADVM | 0.025% | 1.1% | 650 |
| MXWL@2004-01-02 | MXWL | -0.024% | -1.1% | 901 |
| NAV@2004-01-02 |  | 0.024% | 1.1% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 230.9% | 0.2072% | 0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00081 | 172.2% | 0.1391% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00067 | 170.8% | 0.1148% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00085 | 130.0% | -0.1107% | -0.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00148 | 68.6% | -0.1013% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00071 | 140.1% | 0.0998% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00057 | 171.6% | 0.0981% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00050 | 193.5% | 0.0961% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00032 | 295.4% | 0.0945% | 0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00047 | 199.7% | -0.0945% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.03 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **66,915**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
