# r2_al62_tech_peer_momentum__xind_l2_1530_xown_z

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 2 sessions ending at 15:30 of t (row t-1 plus the partial day), peers outside own 2-digit SIC, residual on own, winsorised z (the main's outside-industry version).

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 14% / 15% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.28 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -1.55 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 13.2% |
| cost-model cost a year | 6.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.62% / -1.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.98 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.98 |
| residual Sharpe after momentum and reversal | 0.88 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 1.00 |
| rank IC x 100 | 0.22 | 0.24 |
| IC t-stat | 1.96 | 1.97 |
| P&L t-stat, gross, unsmoothed | 2.84 | 3.34 |
| Sharpe, gross, best-net half-life | 0.48 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.88** | 0.01 | -0.04 | 0.00 |
| unsmoothed (h0) | 0.84 | 0.88 | 0.01 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | 0.05 | -0.02 | 0.02 | -0.03 | 0.16 | 0.03 | 0.11 | 0.02 | -0.09 | -0.07 | -0.07 | -0.09 | 0.06 | 0.04 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.28 | 0.84 | -10.79% | 12.66% | 100.5% |
| 2 | -2.39 | 0.49 | -6.01% | 7.01% | 55.6% |
| 5 | -1.58 | 0.40 | -3.96% | 4.73% | 37.5% |
| 10 | -1.01 | 0.44 | -2.57% | 3.44% | 27.3% |
| 20 | -0.55 | 0.50 | -1.45% | 2.53% | 20.1% |
| 40 | -0.18 | 0.56 | -0.54% | 1.92% | 15.2% |
| 60 | -0.14 | 0.48 | -0.42% | 1.66% | 13.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.00 | -0.12 | 0.04 | 0.15 | 0.12 | 0.11 | -0.01 | 0.05 | 0.07 | 0.08 | 0.17 | 0.00 | -0.14 | 0.01 | -0.01 | 0.03 | 0.08 | -0.04 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | 0.97 | -4.54 | 0.97 | -4.54 | 0.05 | -0.52 |
| 2013 | 0.20 | 2.12 | -4.28 | 2.12 | -4.28 | 0.75 | -0.04 |
| 2014 | 0.42 | 1.86 | -3.28 | 1.86 | -3.28 | 1.39 | 0.99 |
| 2015 | -0.45 | -0.92 | -6.52 | -0.92 | -6.52 | 0.46 | -0.22 |
| 2016 | -0.19 | 0.20 | -5.34 | 0.20 | -5.34 | -0.07 | -0.80 |
| 2017 | 0.67 | 2.13 | -3.47 | 2.13 | -3.47 | 0.26 | -0.52 |
| 2018 | 0.08 | -0.15 | -5.90 | -0.15 | -5.90 | 0.50 | -0.21 |
| 2019 | 0.33 | 1.95 | -3.42 | 1.95 | -3.42 | 1.69 | 0.95 |
| 2020 | 0.80 | 0.98 | -2.49 | 0.98 | -2.49 | -0.22 | -0.81 |
| 2021 | -0.46 | -0.44 | -5.27 | -0.44 | -5.27 | -0.20 | -0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 63% of the gross P&L (14% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.11% against 2.12%).
- Against the market: long side 2.49% a year (Sharpe 0.96), short side -0.37% (Sharpe -0.15; positive = its names lagged the market); long share 118%. Raw: long 10.37%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.82% | 0.64 | 0.25 |
| mid | 39% | 0.83% | 0.58 | 0.30 |
| high | 22% | 0.47% | 0.36 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.110% | -5.2% | 1804 |
| BE@2018-07-25 | BE | 0.101% | 4.8% | 547 |
| FARO@2004-01-02 | FARO | 0.096% | 4.5% | 2517 |
| SZYM@2011-05-27 | SZYM | 0.082% | 3.9% | 523 |
| MGNX@2013-10-10 | MGNX | 0.081% | 3.8% | 1742 |
| DAN@2008-02-01 | DAN | -0.079% | -3.7% | 1991 |
| GEB@2004-01-02 | INO | 0.077% | 3.7% | 1075 |
| TNC@2004-01-02 | TNC | 0.074% | 3.5% | 2185 |
| SSYS@2004-01-02 | SSYS | -0.072% | -3.4% | 2517 |
| CGNX@2004-01-02 | CGNX | 0.069% | 3.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00388 | 140.1% | 0.5431% | 2.6% |  |
| 2017-11-09 | SAGE@2014-07-18 | SAGE | 0.00891 | 54.2% | 0.4833% | 2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00154 | 295.4% | 0.4552% | 2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00225 | 199.7% | -0.4503% | -2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00248 | 168.1% | -0.4173% | -2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00221 | 170.8% | 0.3771% | 1.8% |  |
| 2014-07-24 | LOGI@2004-01-02 | LOGI | 0.02539 | 14.6% | 0.3715% | 1.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00407 | 91.1% | 0.3712% | 1.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00401 | 83.4% | -0.3341% | -1.6% |  |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | -0.00554 | -58.1% | 0.3216% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.32 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **59,880**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
