# r2_nw8_soft_news_reversal__att_w2

As __att over 2 sessions.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.00** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.77 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.03 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.55 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 10.2% |
| cost-model cost a year | 3.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 1.01% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.78 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.75 | 0.50 |
| residual Sharpe after momentum and reversal | 0.77 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.81 |
| rank IC x 100 | 0.00 | 0.11 |
| IC t-stat | 0.04 | 0.69 |
| P&L t-stat, gross, unsmoothed | 1.91 | 1.49 |
| Sharpe, gross, best-net half-life | 0.60 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.00 | **0.77** | -0.03 | 0.76 | 0.86 |
| unsmoothed (h0) | 0.75 | 0.27 | -0.02 | 0.49 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.27 | -0.00 | -0.06 | 0.02 | 0.44 | -0.57 | -0.34 | -0.21 | -0.29 | 0.18 | 0.25 | 0.13 | 0.20 | -0.08 | 0.66 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.85 | 0.75 | -9.37% | 10.94% | 86.8% |
| 2 | -1.55 | 1.00 | -4.75% | 7.57% | 60.1% |
| 5 | -0.74 | 0.98 | -2.30% | 5.10% | 40.5% |
| 10 | -0.30 | 0.97 | -0.89% | 3.53% | 28.1% |
| 20 | -0.05 | 0.87 | -0.14% | 2.37% | 18.8% |
| 40 | 0.04 | 0.70 | 0.12% | 1.59% | 12.6% |
| 60 | 0.04 | 0.60 | 0.12% | 1.28% | 10.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.07 | -0.05 | -0.23 | -0.07 | 0.06 | -0.04 | -0.17 | -0.19 | -0.06 | 0.15 | 0.15 | -0.05 | -0.15 | -0.04 | 0.03 | -0.04 | -0.05 | -0.03 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.66 | 3.21 | -2.01 | 4.06 | -5.47 | 1.84 | 1.16 |
| 2013 | -0.05 | 2.86 | -3.31 | 2.01 | -8.49 | 2.47 | 1.48 |
| 2014 | -0.11 | 0.24 | -3.65 | -0.57 | -7.77 | 0.27 | -0.50 |
| 2015 | 0.37 | 0.96 | -2.95 | 0.67 | -6.14 | -1.04 | -1.61 |
| 2016 | -0.42 | -0.69 | -4.33 | -0.29 | -6.80 | -0.21 | -0.90 |
| 2017 | 0.03 | 0.92 | -3.36 | 0.99 | -6.82 | 0.37 | -0.35 |
| 2018 | -0.07 | 0.94 | -3.37 | 1.01 | -6.31 | -0.01 | -0.73 |
| 2019 | -0.62 | -0.34 | -4.22 | -1.12 | -7.61 | 1.53 | 0.83 |
| 2020 | 0.71 | 2.38 | 1.27 | 2.30 | 0.28 | 1.14 | 0.84 |
| 2021 | -0.47 | 0.34 | -1.76 | -0.76 | -4.65 | 0.31 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.00

- Top 1% of name-days: 63% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 3.08% against 3.06%).
- Against the market: long side 1.55% a year (Sharpe 0.98), short side 1.58% (Sharpe 0.97; positive = its names lagged the market); long share 49%. Raw: long 9.36%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.38% | 0.28 | 0.38 |
| mid | 45% | 1.38% | 1.05 | 0.34 |
| high | 43% | 1.30% | 1.03 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVI@2007-10-23 | CVI | -0.039% | -1.3% | 2517 |
| BZH@2004-01-02 | BZH | 0.037% | 1.2% | 2307 |
| ICPT@2012-10-11 | ICPT | -0.033% | -1.1% | 2014 |
| INSM@2004-01-02 | INSM | 0.032% | 1.1% | 2055 |
| ESPR@2013-06-26 | ESPR | -0.029% | -1.0% | 1762 |
| CHRS@2014-11-06 | CHRS | 0.029% | 0.9% | 1491 |
| INGN@2014-02-14 | INGN | -0.028% | -0.9% | 1616 |
| PLCE@2004-01-02 | PLCE | -0.028% | -0.9% | 2517 |
| CWEI@2004-01-02 |  | -0.028% | -0.9% | 1340 |
| MOH@2004-01-02 | MOH | 0.025% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00073 | 281.1% | -0.2044% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00059 | 295.4% | 0.1734% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00082 | 199.7% | -0.1647% | -0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00096 | 170.8% | 0.1638% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 130.4% | 0.1507% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00148 | 95.1% | -0.1407% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00091 | 140.1% | 0.1281% | 0.4% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00189 | 65.5% | -0.1239% | -0.4% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00134 | 92.4% | -0.1236% | -0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00090 | 130.0% | -0.1173% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: 29% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.84% against 1.82%).
- Against the market: long side 0.85% a year (Sharpe 0.70), short side 1.00% (Sharpe 0.73; positive = its names lagged the market); long share 46%. Raw: long 8.70%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.53% | 0.48 | 0.39 |
| mid | 39% | 0.71% | 0.63 | 0.34 |
| high | 32% | 0.59% | 0.66 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.044% | 2.4% | 1951 |
| CVI@2007-10-23 | CVI | -0.032% | -1.7% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.029% | -1.6% | 2014 |
| GME@2004-01-02 | GME | -0.029% | -1.6% | 2285 |
| BZH@2004-01-02 | BZH | 0.027% | 1.5% | 2307 |
| DAR@2004-01-02 | DAR | -0.025% | -1.4% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.025% | 1.4% | 1913 |
| STMP@2004-01-02 |  | -0.025% | -1.4% | 2475 |
| CHRS@2014-11-06 | CHRS | 0.025% | 1.3% | 1491 |
| UCO@2004-01-02 | AROC | 0.025% | 1.3% | 2011 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00091 | 295.4% | 0.2676% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 230.9% | -0.2611% | -1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00078 | 281.1% | -0.2190% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00107 | 130.0% | -0.1397% | -0.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00128 | 85.8% | -0.1100% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00056 | 193.5% | 0.1088% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00088 | 120.1% | -0.1055% | -0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00104 | 95.1% | -0.0985% | -0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00057 | 170.8% | 0.0972% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00055 | 171.6% | 0.0944% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.02 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **66,859**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
