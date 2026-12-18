# r2_sh14_rally_shorted_divergence__s63_z

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (63, 252), z transform.

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.78 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.87 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 17% / 13% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.93 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.84% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.70 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.84 | 0.68 |
| residual Sharpe after momentum and reversal | 0.78 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.70 |
| rank IC x 100 | 0.09 | 0.08 |
| IC t-stat | 1.46 | 1.21 |
| P&L t-stat, gross, unsmoothed | 2.93 | 2.30 |
| Sharpe, gross, best-net half-life | 0.85 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.20 |
| best-net half-life | 20 | 20 |
| style R² | 0.12 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.88 | **0.78** | 0.04 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.84 | 0.72 | 0.04 | 0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.10 | 0.09 | -0.01 | -0.04 | 0.17 | 0.11 | -0.07 | -0.06 | 0.09 | -0.06 | -0.02 | -0.06 | 0.00 | 0.11 | 0.12 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 0.84 | -1.29% | 2.31% | 18.3% |
| 2 | -0.06 | 0.84 | -0.10% | 1.11% | 8.8% |
| 5 | 0.16 | 0.87 | 0.24% | 0.79% | 6.3% |
| 10 | 0.27 | 0.88 | 0.39% | 0.62% | 4.9% |
| 20 | 0.31 | 0.85 | 0.44% | 0.49% | 3.9% |
| 40 | 0.30 | 0.78 | 0.41% | 0.40% | 3.2% |
| 60 | 0.29 | 0.74 | 0.40% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.09 | 0.08 | 0.08 | 0.08 | 0.07 | 0.08 | 0.06 | 0.07 | 0.09 | 0.11 | 0.11 | 0.11 | 0.11 | 0.13 | 0.10 | 0.10 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.09 | 0.30 | 1.19 | -1.04 | 1.17 | 0.47 |
| 2013 | 0.09 | -1.27 | -2.04 | -0.27 | -2.52 | -1.46 | -2.14 |
| 2014 | 0.06 | 1.35 | 0.58 | 1.59 | -0.63 | 1.32 | 0.65 |
| 2015 | 0.15 | -0.22 | -0.92 | 0.50 | -1.44 | -0.53 | -1.16 |
| 2016 | 0.08 | 1.58 | 0.89 | 1.29 | -0.60 | 1.68 | 1.07 |
| 2017 | -0.10 | 2.61 | 1.90 | 1.77 | -0.34 | 2.89 | 2.30 |
| 2018 | 0.12 | 2.78 | 2.13 | 3.01 | 1.20 | 2.41 | 1.84 |
| 2019 | 0.01 | 0.56 | -0.14 | 0.28 | -1.44 | 0.38 | -0.25 |
| 2020 | 0.22 | -0.23 | -0.59 | -0.55 | -1.55 | -0.30 | -0.63 |
| 2021 | 0.19 | 1.90 | 1.32 | 1.62 | -0.09 | 2.10 | 1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.88

- Top 1% of name-days: 42% of the gross P&L (17% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.21% against 1.26%).
- Against the market: long side 0.35% a year (Sharpe 0.17), short side 0.96% (Sharpe 0.49; positive = its names lagged the market); long share 27%. Raw: long 8.17%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.17% | -0.20 | 0.29 |
| mid | 70% | 0.89% | 1.00 | 0.34 |
| high | 43% | 0.54% | 0.63 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.058% | 4.6% | 2201 |
| MSTR@2004-01-02 | MSTR | -0.055% | -4.4% | 2517 |
| IMMU@2004-01-02 |  | 0.053% | 4.2% | 884 |
| APA@2004-01-02 | APA | -0.048% | -3.8% | 2496 |
| TWST@2018-10-31 | TWST | 0.042% | 3.3% | 422 |
| CCw@2015-06-19 | CC | 0.041% | 3.2% | 1343 |
| ACAD@2004-05-27 | ACAD | -0.041% | -3.2% | 2203 |
| SFIX@2017-11-17 | SFIX | 0.040% | 3.1% | 754 |
| ERI@2014-09-22 | CZR | 0.038% | 3.0% | 1135 |
| RUBI@2014-04-02 | MGNI | 0.036% | 2.9% | 860 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00330 | 98.0% | 0.3234% | 2.6% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00213 | 108.3% | -0.2304% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00118 | 193.5% | -0.2274% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00159 | 134.8% | 0.2143% | 1.7% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00254 | 82.2% | 0.2084% | 1.7% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00271 | -69.6% | -0.1887% | -1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00211 | -84.5% | 0.1787% | 1.4% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00179 | 96.0% | 0.1718% | 1.4% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00236 | 65.8% | -0.1553% | -1.2% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00271 | -53.9% | -0.1458% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.84

- Top 1% of name-days: 57% of the gross P&L (18% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.30% against 1.27%).
- Against the market: long side 0.04% a year (Sharpe 0.02), short side 1.26% (Sharpe 0.55; positive = its names lagged the market); long share 3%. Raw: long 7.88%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.17% | -0.19 | 0.29 |
| mid | 71% | 0.91% | 0.98 | 0.34 |
| high | 43% | 0.54% | 0.61 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.078% | 6.1% | 2201 |
| IMMU@2004-01-02 |  | 0.051% | 4.0% | 884 |
| MSTR@2004-01-02 | MSTR | -0.049% | -3.9% | 2517 |
| TWST@2018-10-31 | TWST | 0.042% | 3.3% | 422 |
| APA@2004-01-02 | APA | -0.042% | -3.3% | 2496 |
| ESPR@2013-06-26 | ESPR | -0.040% | -3.2% | 1720 |
| AMED@2004-01-02 | AMED | 0.040% | 3.1% | 2517 |
| RUBI@2014-04-02 | MGNI | 0.039% | 3.1% | 860 |
| SGEN@2004-01-02 | SGEN | 0.039% | 3.0% | 2517 |
| AMC@2013-12-18 | AMC | 0.038% | 3.0% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00303 | 193.5% | -0.5862% | -4.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00235 | 134.8% | 0.3172% | 2.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00314 | 98.0% | 0.3078% | 2.4% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00229 | 108.3% | -0.2479% | -1.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00265 | 87.7% | -0.2328% | -1.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00239 | 92.4% | -0.2211% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00235 | 92.7% | 0.2182% | 1.7% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00294 | -69.6% | -0.2043% | -1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00199 | 95.2% | 0.1893% | 1.5% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00230 | 82.2% | 0.1890% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.09 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **54,028**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
