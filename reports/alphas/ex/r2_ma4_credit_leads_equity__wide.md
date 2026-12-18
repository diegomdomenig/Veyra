# r2_ma4_credit_leads_equity__wide

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: main score only on days when BAA10Y is above its trailing median (wide spreads); flat otherwise.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.03** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.14 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.04 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 12% / 37% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.17 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.12 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.13 | -0.48 |
| residual Sharpe after momentum and reversal | -0.14 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.10 |
| rank IC x 100 | -0.03 | -0.31 |
| IC t-stat | -0.17 | -1.01 |
| P&L t-stat, gross, unsmoothed | -0.40 | -1.31 |
| Sharpe, gross, best-net half-life | 0.00 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.40 |
| best-net half-life | 60 | 40 |
| style R² | 0.36 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.03 | **-0.14** | 0.19 | -0.02 | 0.27 |
| unsmoothed (h0) | -0.13 | -0.09 | 0.03 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.21 | 0.16 | -0.01 | 0.05 | -0.06 | 0.46 | 0.07 | 0.35 | 0.04 | -0.30 | -0.35 | -0.25 | -0.28 | 0.27 | 0.36 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.98 | -0.13 | -3.27% | 2.96% | 23.5% |
| 2 | -1.66 | -0.10 | -2.75% | 2.49% | 19.8% |
| 5 | -1.35 | -0.10 | -2.23% | 1.96% | 15.5% |
| 10 | -1.40 | -0.45 | -2.25% | 1.43% | 11.4% |
| 20 | -0.92 | -0.17 | -1.43% | 1.05% | 8.3% |
| 40 | -0.47 | 0.03 | -0.76% | 0.67% | 5.3% |
| 60 | -0.44 | 0.00 | -0.73% | 0.59% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.14 | 0.20 | -0.06 | -0.15 | -0.21 | 0.03 | -0.03 | -0.10 | -0.27 | -0.19 | -0.00 | -0.11 | -0.19 | -0.03 | 0.08 | 0.02 | -0.18 | 0.13 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.03 | -1.45 | -1.12 | -5.87 | -0.00 | -1.11 |
| 2013 | nan | -0.54 | -0.84 | n/a | n/a | -1.21 | -1.49 |
| 2014 | 0.44 | 0.41 | -0.11 | 0.81 | 0.07 | 0.60 | 0.14 |
| 2015 | 0.42 | -1.56 | -2.75 | 0.35 | -2.29 | -1.58 | -2.74 |
| 2016 | -0.68 | -0.87 | -1.47 | -0.36 | -2.20 | -0.60 | -1.09 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.21 | 1.28 | 0.95 | 1.15 | -0.75 | 1.27 | 0.95 |
| 2019 | -0.13 | 1.11 | 0.59 | -0.60 | -4.40 | 1.18 | 0.73 |
| 2020 | 0.07 | 1.30 | 0.96 | -0.32 | -2.02 | 1.39 | 1.10 |
| 2021 | nan | -0.60 | -0.77 | n/a | n/a | -1.24 | -1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.03

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.06% against 0.05%).
- Against the market: long side 0.42% a year (Sharpe 0.45), short side -0.37% (Sharpe -0.32; positive = its names lagged the market); long share 893%. Raw: long 4.93%, short -4.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -352% | -0.17% | -0.24 | 0.16 |
| mid | 459% | 0.22% | 0.29 | 0.18 |
| high | -7% | -0.00% | -0.00 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.052% | 108.0% | 837 |
| PLAY@2014-10-10 | PLAY | 0.033% | 67.5% | 608 |
| NVAX@2004-01-02 | NVAX | -0.032% | -65.5% | 702 |
| ASPS@2009-08-10 | ASPS | -0.029% | -60.5% | 979 |
| UNT@2004-01-02 | UNT | -0.029% | -60.4% | 944 |
| RRR@2016-04-27 | RRR | 0.027% | 55.6% | 608 |
| LCC@2005-09-27 | AAL | -0.027% | -54.8% | 1338 |
| MRO@2004-01-02 | MRO | -0.026% | -54.1% | 1234 |
| CLR@2007-05-15 | CLR | 0.026% | 53.3% | 1339 |
| RRGB@2004-01-02 | RRGB | 0.023% | 48.2% | 1339 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.01117 | 26.4% | 0.2949% | 60.8% |  |
| 2016-08-24 | HL@2004-01-02 | HL | -0.01525 | -13.0% | 0.1976% | 40.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00232 | -84.5% | 0.1958% | 40.4% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00173 | 108.0% | 0.1867% | 38.5% |  |
| 2016-07-25 | AMD@2004-01-02 | AMD | 0.01258 | 14.7% | 0.1853% | 38.2% |  |
| 2020-11-05 | NLS@2004-01-02 | NLS | 0.01811 | 10.0% | 0.1819% | 37.5% |  |
| 2016-07-22 | AMD@2004-01-02 | AMD | 0.01259 | 11.9% | 0.1495% | 30.8% |  |
| 2020-11-05 | PACB@2010-10-27 | PACB | -0.01321 | 10.9% | -0.1438% | -29.6% |  |
| 2016-09-09 | HL@2004-01-02 | HL | -0.01558 | -9.1% | 0.1423% | 29.3% |  |
| 2016-10-04 | HL@2004-01-02 | HL | -0.01553 | -8.8% | 0.1374% | 28.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: -13% of the gross P&L (11% of the absolute contributions); top 10 names: -72%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.15% against -0.21%).
- Against the market: long side 0.23% a year (Sharpe 0.23), short side -0.44% (Sharpe -0.42; positive = its names lagged the market); long share -108%. Raw: long 3.84%, short -4.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 141% | -0.30% | -0.48 | 0.12 |
| mid | -57% | 0.12% | 0.16 | 0.13 |
| high | 16% | -0.03% | -0.03 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PFGC@2015-10-01 | PFGC | 0.042% | -19.9% | 467 |
| CLR@2007-05-15 | CLR | 0.027% | -12.9% | 1010 |
| PTCT@2013-06-20 | PTCT | 0.024% | -11.2% | 593 |
| LAKE@2004-01-02 | LAKE | 0.023% | -10.9% | 169 |
| MOV@2004-01-02 | MOV | -0.019% | 9.3% | 1010 |
| COHR@2004-01-02 | COHR | 0.019% | -9.2% | 1010 |
| EHTH@2006-10-13 | EHTH | 0.019% | -8.9% | 902 |
| AIMT@2015-08-06 |  | -0.018% | 8.7% | 432 |
| BLUE@2013-06-19 | BLUE | 0.017% | -8.3% | 635 |
| NCR@2004-01-02 | NCR | 0.017% | -8.3% | 1010 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00075 | 171.6% | -0.1286% | 6.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00105 | 112.2% | -0.1181% | 5.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00126 | 91.1% | 0.1147% | -5.5% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00162 | -61.3% | -0.0991% | 4.7% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00152 | -64.1% | -0.0977% | 4.7% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00149 | 65.2% | -0.0969% | 4.6% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00115 | 83.9% | -0.0966% | 4.6% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00122 | -69.2% | -0.0841% | 4.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00084 | 99.8% | -0.0840% | 4.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00065 | 120.1% | 0.0777% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | 0.18 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **15,570**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
