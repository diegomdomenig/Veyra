# r2_sh26_svr_deretailed_proxy__noz

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 10, M_10(dsv) without the own-history step (catalogue variant).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.51 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.84 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 12% / -17% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.14 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.25% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.50 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.68 | 0.48 |
| residual Sharpe after momentum and reversal | 0.51 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.60 |
| rank IC x 100 | 0.01 | 0.08 |
| IC t-stat | 0.14 | 0.95 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.47 |
| Sharpe, gross, best-net half-life | 0.75 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.24 |
| best-net half-life | 40 | 60 |
| style R² | 0.29 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.77 | **0.51** | 0.09 | 0.13 | 0.12 |
| unsmoothed (h0) | 0.68 | 0.44 | 0.06 | 0.10 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.04 | -0.12 | -0.03 | 0.12 | -0.20 | 0.20 | -0.36 | 0.14 | 0.09 | -0.11 | 0.05 | 0.08 | 0.02 | 0.07 | 0.29 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | 0.68 | -1.45% | 2.26% | 18.0% |
| 2 | -0.29 | 0.69 | -0.47% | 1.34% | 10.6% |
| 5 | 0.03 | 0.73 | 0.05% | 0.95% | 7.6% |
| 10 | 0.22 | 0.76 | 0.39% | 0.69% | 5.5% |
| 20 | 0.36 | 0.77 | 0.64% | 0.50% | 4.0% |
| 40 | 0.41 | 0.75 | 0.75% | 0.38% | 3.0% |
| 60 | 0.40 | 0.72 | 0.74% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | 0.01 | 0.03 | 0.05 | 0.06 | 0.08 | 0.08 | 0.09 | 0.09 | 0.09 | 0.08 | 0.07 | 0.07 | 0.08 | 0.09 | 0.10 | 0.10 | 0.10 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 2.08 | 1.49 | 1.45 | -0.94 | 2.03 | 1.55 |
| 2013 | 0.11 | -0.18 | -0.87 | 0.34 | -2.48 | -0.38 | -0.93 |
| 2014 | 0.57 | 2.59 | 1.99 | 3.52 | 1.06 | 2.24 | 1.76 |
| 2015 | 0.10 | 1.15 | 0.51 | 1.29 | -0.99 | 1.19 | 0.67 |
| 2016 | 0.17 | 1.65 | 1.18 | 1.75 | -0.18 | 1.75 | 1.35 |
| 2017 | 0.13 | 2.08 | 1.47 | 2.32 | -0.00 | 2.05 | 1.55 |
| 2018 | -0.72 | -0.24 | -0.73 | -0.34 | -2.06 | -0.33 | -0.74 |
| 2019 | -0.05 | 1.79 | 1.28 | 0.68 | -1.23 | 2.02 | 1.58 |
| 2020 | -0.27 | -0.95 | -1.19 | -0.81 | -1.58 | -1.06 | -1.26 |
| 2021 | 0.09 | 1.37 | 1.05 | 0.59 | -0.76 | 1.51 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.77

- Top 1% of name-days: -7% of the gross P&L (12% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.49% against 1.39%).
- Against the market: long side 1.16% a year (Sharpe 1.17), short side 0.25% (Sharpe 0.25; positive = its names lagged the market); long share 82%. Raw: long 9.01%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 1.20% | 0.75 | 0.33 |
| mid | 3% | 0.04% | 0.03 | 0.34 |
| high | 10% | 0.14% | 0.16 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.062% | -4.5% | 2517 |
| CLR@2007-05-15 | CLR | -0.039% | -2.8% | 2517 |
| AMD@2004-01-02 | AMD | -0.038% | -2.7% | 1525 |
| W@2014-10-02 | W | -0.037% | -2.6% | 1567 |
| NVDA@2004-01-02 | NVDA | -0.033% | -2.3% | 2517 |
| LC@2014-12-11 | LC | 0.032% | 2.3% | 791 |
| TWP@2004-01-02 | TREX | -0.032% | -2.3% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.031% | -2.2% | 2517 |
| KBH@2004-01-02 | KBH | -0.030% | -2.2% | 2517 |
| HEES@2006-01-31 | HEES | 0.029% | 2.1% | 2405 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 230.9% | 0.2390% | 1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00108 | 171.6% | -0.1861% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1677% | -1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00125 | 121.7% | -0.1516% | -1.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00114 | 108.3% | -0.1235% | -0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00105 | 112.4% | -0.1180% | -0.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00111 | 106.0% | 0.1177% | 0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00088 | 124.5% | -0.1092% | -0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00096 | 112.2% | -0.1082% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00089 | 120.1% | -0.1064% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 0% of the gross P&L (11% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.26% against 1.07%).
- Against the market: long side 1.09% a year (Sharpe 1.17), short side -0.02% (Sharpe -0.03; positive = its names lagged the market); long share 102%. Raw: long 8.96%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 0.80% | 0.65 | 0.34 |
| mid | 8% | 0.08% | 0.08 | 0.34 |
| high | 17% | 0.19% | 0.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.056% | -5.3% | 2517 |
| HEES@2006-01-31 | HEES | 0.040% | 3.8% | 2405 |
| ZGNX@2010-11-23 | ZGNX | -0.038% | -3.5% | 1567 |
| CLR@2007-05-15 | CLR | -0.031% | -2.9% | 2517 |
| AMD@2004-01-02 | AMD | -0.030% | -2.8% | 1525 |
| AVII@2004-01-02 | SRPT | -0.028% | -2.7% | 2321 |
| NVDA@2004-01-02 | NVDA | -0.027% | -2.6% | 2517 |
| CTMX@2015-10-08 | CTMX | -0.027% | -2.5% | 939 |
| TCBI@2004-01-02 | TCBI | -0.026% | -2.4% | 2517 |
| KBH@2004-01-02 | KBH | -0.026% | -2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00108 | 193.5% | -0.2086% | -2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00103 | 171.6% | -0.1763% | -1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00105 | 121.7% | -0.1280% | -1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00105 | 112.2% | -0.1176% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00094 | 120.1% | -0.1131% | -1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00096 | 114.4% | 0.1094% | 1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00085 | 124.5% | -0.1055% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00043 | 230.9% | -0.0994% | -0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00088 | 112.4% | -0.0991% | -0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00078 | 119.6% | -0.0928% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.05 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **63,821**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
