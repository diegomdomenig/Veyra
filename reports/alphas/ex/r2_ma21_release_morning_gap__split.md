# r2_ma21_release_morning_gap__split

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: event exposure (full-day fit) x (TLT's open-to-15:30 move minus its overnight move), orthogonal to the move to 15:30, hold 1.

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.45 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.45 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 11% / -10% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.93 |
| IC t-stat (Newey-West, 10 lags) | 2.71 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 2.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.31 |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -1.63 |
| annual return, net of 5 bps | -1.24% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -0.75% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.53 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.27 | 0.28 |
| residual Sharpe after momentum and reversal | 0.45 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.55 |
| rank IC x 100 | 0.39 | 0.54 |
| IC t-stat | 2.71 | 2.52 |
| P&L t-stat, gross, unsmoothed | 0.85 | 0.77 |
| Sharpe, gross, best-net half-life | -0.31 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 | -0.60 |
| best-net half-life | 60 | 20 |
| style R² | 0.03 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.41 | **0.45** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.27 | 0.29 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.10 | -0.03 | 0.01 | -0.06 | -0.03 | -0.08 | -0.03 | -0.07 | -0.03 | 0.08 | 0.06 | 0.01 | 0.07 | -0.05 | 0.03 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.62 | 0.27 | -4.06% | 4.17% | 33.1% |
| 2 | -2.31 | 0.41 | -2.77% | 3.08% | 24.5% |
| 5 | -1.59 | 0.26 | -2.26% | 2.40% | 19.0% |
| 10 | -1.26 | -0.26 | -1.78% | 1.16% | 9.2% |
| 20 | -0.91 | -0.14 | -1.22% | 0.79% | 6.3% |
| 40 | -0.97 | -0.31 | -1.31% | 0.63% | 5.0% |
| 60 | -0.91 | -0.31 | -1.24% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.41 | 0.03 | -0.16 | 0.13 | 0.08 | -0.06 | 0.14 | 0.14 | 0.13 | -0.06 | 0.15 | 0.21 | -0.25 | -0.14 | -0.15 | -0.01 | -0.01 | -0.04 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 0.22 | -2.58 | 0.91 | -6.31 | -0.94 | -1.49 |
| 2013 | 0.26 | 0.94 | -3.18 | 0.62 | -6.70 | -0.22 | -0.92 |
| 2014 | -0.02 | 0.70 | -3.23 | -1.16 | -8.67 | 0.17 | -0.79 |
| 2015 | 0.23 | 0.78 | -3.27 | 0.78 | -8.29 | 0.32 | -0.33 |
| 2016 | 0.98 | 1.54 | -1.67 | 1.11 | -4.90 | -0.36 | -0.95 |
| 2017 | 0.74 | 0.34 | -3.08 | 0.81 | -6.43 | -1.45 | -2.22 |
| 2018 | -0.42 | 1.28 | -2.25 | -0.46 | -7.10 | 0.61 | -0.28 |
| 2019 | 0.84 | 0.60 | -3.05 | 1.46 | -5.73 | -0.84 | -1.61 |
| 2020 | 0.03 | -1.68 | -3.23 | -1.19 | -4.33 | -1.07 | -1.47 |
| 2021 | 0.84 | 1.90 | -0.14 | 1.67 | -4.73 | 0.62 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.41

- Top 1% of name-days: -14% of the gross P&L (11% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.51% against 0.47%).
- Against the market: long side 0.34% a year (Sharpe 0.40), short side 0.13% (Sharpe 0.15; positive = its names lagged the market); long share 72%. Raw: long 4.34%, short -3.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.01% | 0.01 | 0.19 |
| mid | 47% | 0.22% | 0.39 | 0.21 |
| high | 51% | 0.24% | 0.34 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.028% | -6.0% | 1592 |
| RIG@2004-01-02 | RIG | 0.025% | 5.4% | 1233 |
| MU@2004-01-02 | MU | -0.025% | -5.2% | 1592 |
| ZUMZ@2005-05-06 | ZUMZ | -0.024% | -5.1% | 1592 |
| PRTA@2012-12-21 | PRTA | 0.023% | 4.9% | 1003 |
| INSM@2004-01-02 | INSM | -0.023% | -4.8% | 1115 |
| PBF@2012-12-13 | PBF | 0.021% | 4.6% | 1060 |
| CWEI@2004-01-02 | CWEI | -0.021% | -4.4% | 856 |
| ATW@2004-01-02 | ATW | 0.020% | 4.4% | 921 |
| MGNX@2013-10-10 | MGNX | -0.019% | -4.1% | 877 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00132 | 146.0% | -0.1931% | -4.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1489% | -3.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 130.4% | -0.1434% | -3.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00119 | 112.4% | 0.1334% | 2.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00107 | 119.6% | -0.1279% | -2.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00092 | 124.5% | 0.1145% | 2.5% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00160 | -61.3% | 0.0977% | 2.1% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00123 | 78.7% | -0.0971% | -2.1% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | -0.00123 | 73.1% | -0.0899% | -1.9% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | -0.00147 | 58.6% | -0.0859% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -102% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.15% against 0.16%).
- Against the market: long side -0.00% a year (Sharpe -0.01), short side 0.16% (Sharpe 0.33; positive = its names lagged the market); long share -2%. Raw: long 1.00%, short -0.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.00 | 0.06 |
| mid | 71% | 0.11% | 0.34 | 0.06 |
| high | 29% | 0.05% | 0.10 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | -0.015% | -9.3% | 334 |
| CWEI@2004-01-02 | CWEI | -0.013% | -8.4% | 248 |
| BYD@2004-01-02 | BYD | 0.013% | 8.1% | 479 |
| OMER@2009-10-08 | OMER | -0.013% | -8.1% | 270 |
| HP@2004-01-02 | HP | 0.013% | 8.0% | 479 |
| NCLH@2013-01-18 | NCLH | -0.012% | -7.7% | 191 |
| PENN@2004-01-02 | PENN | 0.012% | 7.5% | 479 |
| KOP@2006-02-01 | KOP | 0.012% | 7.4% | 476 |
| LEAP@2005-06-29 |  | 0.012% | 7.4% | 104 |
| UNFI@2004-01-02 | UNFI | 0.012% | 7.3% | 479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00107 | 119.6% | -0.1279% | -8.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00098 | 112.4% | 0.1105% | 6.9% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00160 | -61.3% | 0.0977% | 6.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00072 | 114.4% | 0.0826% | 5.2% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00120 | -64.1% | 0.0772% | 4.8% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00121 | 60.8% | 0.0734% | 4.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00092 | -75.9% | -0.0698% | -4.4% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00125 | 55.5% | -0.0694% | -4.3% |  |
| 2020-03-18 | PVAC@2016-12-28 | PVAC | -0.00136 | -48.6% | 0.0660% | 4.1% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00117 | 55.4% | 0.0647% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.51 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **42,688**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
