# r2_sh14_rally_shorted_divergence__s63_vw

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (63, 252), T with the volume-weighted Q_63 in place of the mean of daily q*.

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.72 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.78 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 1.03 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.67 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.79 | 0.65 |
| residual Sharpe after momentum and reversal | 0.72 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.65 |
| rank IC x 100 | 0.05 | 0.02 |
| IC t-stat | 1.03 | 0.31 |
| P&L t-stat, gross, unsmoothed | 2.52 | 2.12 |
| Sharpe, gross, best-net half-life | 0.69 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.08 |
| best-net half-life | 60 | 40 |
| style R² | 0.06 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.79 | **0.72** | -0.00 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.79 | 0.65 | 0.01 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.02 | -0.04 | -0.02 | 0.00 | 0.08 | -0.08 | -0.12 | -0.12 | 0.06 | 0.01 | 0.08 | 0.05 | 0.10 | 0.02 | 0.06 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.37 | 0.79 | -1.53% | 2.15% | 17.1% |
| 2 | -0.42 | 0.78 | -0.47% | 1.10% | 8.7% |
| 5 | -0.15 | 0.78 | -0.16% | 0.79% | 6.3% |
| 10 | 0.01 | 0.79 | 0.01% | 0.62% | 5.0% |
| 20 | 0.10 | 0.78 | 0.11% | 0.50% | 4.0% |
| 40 | 0.14 | 0.73 | 0.15% | 0.41% | 3.3% |
| 60 | 0.14 | 0.69 | 0.16% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.03 | 0.03 | 0.04 | 0.01 | -0.01 | 0.00 | 0.00 | 0.01 | 0.03 | 0.03 | 0.02 | 0.01 | 0.02 | 0.01 | 0.01 | 0.03 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 1.93 | 1.04 | 2.16 | -0.44 | 1.39 | 0.81 |
| 2013 | -0.11 | -1.74 | -2.61 | -0.92 | -3.63 | -1.40 | -2.03 |
| 2014 | 0.05 | 0.90 | -0.14 | 0.56 | -2.20 | 1.20 | 0.50 |
| 2015 | -0.10 | 0.02 | -0.84 | 0.69 | -1.79 | -0.79 | -1.38 |
| 2016 | 0.10 | 1.60 | 0.72 | 2.03 | -0.37 | 2.10 | 1.47 |
| 2017 | 0.07 | 2.01 | 1.14 | 1.44 | -1.19 | 2.77 | 2.19 |
| 2018 | 0.20 | 2.12 | 1.28 | 2.52 | 0.16 | 1.06 | 0.49 |
| 2019 | -0.20 | 0.58 | -0.32 | -0.59 | -2.88 | 0.78 | 0.15 |
| 2020 | 0.12 | -0.49 | -1.01 | -0.28 | -1.61 | -0.55 | -0.93 |
| 2021 | 0.10 | 2.18 | 1.43 | 1.50 | -0.59 | 1.53 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.79

- Top 1% of name-days: 14% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 0.85% against 0.88%).
- Against the market: long side 0.35% a year (Sharpe 0.24), short side 0.56% (Sharpe 0.36; positive = its names lagged the market); long share 38%. Raw: long 8.19%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.05% | -0.07 | 0.30 |
| mid | 78% | 0.69% | 0.95 | 0.34 |
| high | 28% | 0.24% | 0.36 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.049% | 5.5% | 2201 |
| CLR@2007-05-15 | CLR | -0.036% | -4.1% | 2517 |
| ERI@2014-09-22 | CZR | 0.032% | 3.7% | 1135 |
| X@2004-01-02 | X | 0.032% | 3.6% | 2517 |
| APA@2004-01-02 | APA | -0.031% | -3.6% | 2496 |
| CLVS@2011-11-16 | CLVS | -0.031% | -3.5% | 1787 |
| CCw@2015-06-19 | CC | 0.031% | 3.5% | 1343 |
| LAD@2004-01-02 | LAD | -0.029% | -3.3% | 2517 |
| IMMU@2004-01-02 |  | 0.029% | 3.3% | 884 |
| SQ@2015-11-19 | SQ | -0.029% | -3.3% | 1237 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00093 | 193.5% | -0.1793% | -2.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00158 | 98.0% | 0.1548% | 1.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00113 | 120.1% | 0.1361% | 1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00098 | 134.8% | 0.1319% | 1.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00138 | 83.4% | 0.1151% | 1.3% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00139 | 82.2% | 0.1146% | 1.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00118 | 96.0% | 0.1131% | 1.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00101 | 108.3% | -0.1099% | -1.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00129 | -84.5% | 0.1090% | 1.2% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00102 | 103.9% | 0.1059% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.79

- Top 1% of name-days: 22% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 0.87% against 0.87%).
- Against the market: long side 0.09% a year (Sharpe 0.06), short side 0.80% (Sharpe 0.45; positive = its names lagged the market); long share 10%. Raw: long 7.95%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.04% | -0.05 | 0.31 |
| mid | 67% | 0.58% | 0.83 | 0.34 |
| high | 37% | 0.33% | 0.49 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.043% | 4.9% | 2201 |
| CLR@2007-05-15 | CLR | -0.030% | -3.5% | 2517 |
| APA@2004-01-02 | APA | -0.030% | -3.5% | 2496 |
| LAD@2004-01-02 | LAD | -0.029% | -3.3% | 2517 |
| AMKR@2004-01-02 | AMKR | 0.029% | 3.3% | 1763 |
| CLVS@2011-11-16 | CLVS | -0.027% | -3.1% | 1787 |
| MNTA@2004-06-22 |  | 0.026% | 3.0% | 2224 |
| SQ@2015-11-19 | SQ | -0.026% | -3.0% | 1237 |
| X@2004-01-02 | X | 0.026% | 2.9% | 2517 |
| IRBT@2005-11-09 | IRBT | -0.024% | -2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00134 | 193.5% | -0.2584% | -3.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00122 | 120.1% | 0.1469% | 1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00108 | 134.8% | 0.1452% | 1.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00140 | 98.0% | 0.1372% | 1.6% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00107 | 108.3% | -0.1161% | -1.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00124 | 87.7% | -0.1089% | -1.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00117 | 92.4% | -0.1084% | -1.2% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00122 | 82.2% | 0.1006% | 1.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00108 | 92.7% | 0.0997% | 1.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00119 | 83.4% | 0.0993% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.05 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **53,958**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
