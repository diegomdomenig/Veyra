# r2_ma4_credit_leads_equity__baa_plain

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: plain IMP(-dBAA10Y; 3), not orthogonal to the own move.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 13% / 9% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 6% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.76 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 9.8% |
| cost-model cost a year | 3.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / -0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.77 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.08 | 0.37 |
| residual Sharpe after momentum and reversal | 0.45 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.74 |
| rank IC x 100 | 0.05 | 0.14 |
| IC t-stat | 0.49 | 1.02 |
| P&L t-stat, gross, unsmoothed | 0.26 | 1.12 |
| Sharpe, gross, best-net half-life | 0.45 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.45** | 0.04 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.08 | 0.14 | -0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.07 | 0.05 | 0.00 | -0.03 | 0.02 | 0.10 | 0.03 | 0.10 | -0.05 | -0.10 | -0.16 | -0.14 | -0.10 | 0.06 | 0.05 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.69 | 0.08 | -6.34% | 6.23% | 49.4% |
| 2 | -2.65 | 0.27 | -4.57% | 4.76% | 37.7% |
| 5 | -1.87 | 0.28 | -3.16% | 3.36% | 26.7% |
| 10 | -1.55 | 0.23 | -2.59% | 2.72% | 21.6% |
| 20 | -1.06 | 0.37 | -1.70% | 2.03% | 16.1% |
| 40 | -0.69 | 0.42 | -1.09% | 1.50% | 11.9% |
| 60 | -0.47 | 0.45 | -0.77% | 1.24% | 9.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.12 | 0.20 | 0.23 | 0.06 | 0.11 | 0.04 | -0.08 | -0.06 | 0.09 | 0.05 | -0.06 | 0.05 | 0.06 | 0.13 | 0.10 | 0.12 | -0.19 | -0.12 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.53 | -0.69 | 0.06 | -4.65 | 0.53 | -0.69 |
| 2013 | 0.06 | 1.99 | 0.09 | 0.42 | -5.88 | 1.99 | 0.09 |
| 2014 | -0.59 | 0.89 | -0.26 | -1.92 | -8.01 | 0.89 | -0.26 |
| 2015 | -0.12 | 2.86 | 2.22 | -0.99 | -4.71 | 2.86 | 2.22 |
| 2016 | 0.37 | -0.37 | -0.92 | 0.81 | -1.81 | -0.37 | -0.92 |
| 2017 | 0.39 | 0.12 | -1.33 | 1.78 | -4.07 | 0.12 | -1.33 |
| 2018 | 0.41 | 0.29 | -0.97 | 0.61 | -3.75 | 0.29 | -0.97 |
| 2019 | -0.39 | -0.81 | -1.71 | -1.04 | -4.11 | -0.81 | -1.71 |
| 2020 | 0.33 | 0.30 | -0.35 | 1.00 | -1.19 | 0.30 | -0.35 |
| 2021 | 0.25 | -0.24 | -1.08 | 0.11 | -4.49 | -0.24 | -1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: 30% of the gross P&L (13% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.66% against 0.72%).
- Against the market: long side 0.80% a year (Sharpe 0.68), short side -0.07% (Sharpe -0.05; positive = its names lagged the market); long share 109%. Raw: long 8.66%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.02% | 0.03 | 0.31 |
| mid | 65% | 0.47% | 0.52 | 0.33 |
| high | 32% | 0.23% | 0.25 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARDX@2014-06-19 | ARDX | 0.103% | 14.2% | 17 |
| DXC@2017-04-03 | DXC | 0.045% | 6.2% | 606 |
| CLR@2007-05-15 | CLR | -0.043% | -5.9% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.043% | -5.9% | 985 |
| COWN@2006-07-13 | COWN | 0.041% | 5.6% | 442 |
| PTIE@2004-01-02 | SAVA | 0.040% | 5.5% | 212 |
| ITCI@2014-01-31 | ITCI | -0.040% | -5.5% | 1152 |
| AVYA@2018-01-17 | AVYA | 0.037% | 5.1% | 417 |
| SGMO@2004-01-02 | SGMO | -0.037% | -5.1% | 1890 |
| SCMP@2007-08-02 |  | -0.036% | -5.0% | 185 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.01063 | -73.9% | 0.7853% | 10.8% |  |
| 2019-08-09 | DXC@2017-04-03 | DXC | -0.01628 | -30.5% | 0.4961% | 6.9% |  |
| 2017-08-08 | FGEN@2014-11-14 | FGEN | -0.00713 | 48.2% | -0.3436% | -4.7% |  |
| 2020-03-09 | NVAX@2004-01-02 | NVAX | -0.01616 | -19.7% | 0.3184% | 4.4% |  |
| 2020-03-03 | NVAX@2004-01-02 | NVAX | -0.03035 | -10.3% | 0.3131% | 4.3% |  |
| 2020-03-05 | NVAX@2004-01-02 | NVAX | -0.02182 | 13.7% | -0.2987% | -4.1% |  |
| 2020-09-03 | ZUO@2018-04-12 | ZUO | -0.00963 | -30.6% | 0.2949% | 4.1% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | -0.00619 | 43.3% | -0.2683% | -3.7% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | -0.00708 | 37.5% | -0.2655% | -3.7% |  |
| 2020-03-16 | LACO@2004-01-02 | GDEN | 0.00624 | -40.7% | -0.2542% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: -107% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.18% against 0.13%).
- Against the market: long side 0.63% a year (Sharpe 0.51), short side -0.50% (Sharpe -0.42; positive = its names lagged the market); long share 469%. Raw: long 8.12%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -98% | -0.13% | -0.17 | 0.30 |
| mid | 5% | 0.01% | 0.01 | 0.31 |
| high | 193% | 0.25% | 0.25 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DK@2006-05-04 | DK | -0.046% | -35.2% | 2405 |
| BLUE@2013-06-19 | BLUE | 0.036% | 27.4% | 1419 |
| ENDP@2004-01-02 | ENDP | 0.035% | 26.6% | 1836 |
| ANIK@2004-01-02 | ANIK | 0.030% | 22.8% | 1545 |
| CLR@2007-05-15 | CLR | -0.030% | -22.7% | 2405 |
| MUR@2004-01-02 | MUR | 0.030% | 22.7% | 2405 |
| FLR@2004-01-02 | FLR | -0.029% | -22.3% | 2405 |
| GES@2004-01-02 | GES | -0.027% | -21.0% | 2405 |
| HQY@2014-07-31 | HQY | -0.025% | -19.3% | 1173 |
| SCST@2004-01-02 | SAIA | 0.025% | 19.0% | 2405 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1981% | -15.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00055 | 230.9% | 0.1259% | 9.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00072 | 170.8% | 0.1235% | 9.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00058 | 172.2% | 0.0999% | 7.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00087 | 112.2% | 0.0976% | 7.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00108 | 84.4% | -0.0913% | -7.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00091 | -89.9% | 0.0814% | 6.3% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00087 | 92.6% | -0.0810% | -6.2% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.00133 | 59.3% | -0.0792% | -6.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00123 | -64.1% | -0.0786% | -6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.07 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **15,472**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
