# r2_ps11_voltime_rev__1530_exp

Soft volume clock at 15:30: each day weighted 0.5**(volume traded since / 3 ADV-days).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.48 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.94 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 1.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.15 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 1.08% |
| daily turnover | 14.7% |
| cost-model cost a year | 4.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.82% / 1.36% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.64 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.80 | 0.49 |
| residual Sharpe after momentum and reversal | 0.48 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.67 |
| rank IC x 100 | 0.35 | 0.42 |
| IC t-stat | 1.99 | 2.01 |
| P&L t-stat, gross, unsmoothed | 2.15 | 1.50 |
| Sharpe, gross, best-net half-life | 0.81 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.13 |
| best-net half-life | 10 | 10 |
| style R² | 0.64 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.89 | **0.48** | -0.04 | 0.97 | 0.83 |
| unsmoothed (h0) | 0.80 | 0.27 | 0.01 | 0.85 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.06 | -0.12 | 0.08 | 0.27 | -0.25 | -0.67 | -0.04 | -0.29 | 0.15 | 0.26 | 0.16 | 0.17 | -0.01 | 0.64 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.80 | -4.50% | 7.36% | 58.4% |
| 2 | -0.07 | 0.89 | -0.30% | 3.61% | 28.7% |
| 5 | 0.18 | 0.87 | 0.69% | 2.48% | 19.7% |
| 10 | 0.28 | 0.81 | 1.08% | 1.85% | 14.7% |
| 20 | 0.20 | 0.61 | 0.79% | 1.38% | 11.0% |
| 40 | 0.02 | 0.32 | 0.07% | 1.05% | 8.3% |
| 60 | -0.09 | 0.17 | -0.40% | 0.91% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.03 | 0.04 | -0.00 | -0.13 | -0.08 | -0.04 | -0.05 | -0.09 | -0.08 | 0.04 | 0.12 | 0.07 | -0.05 | -0.13 | -0.09 | -0.03 | -0.03 | -0.04 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 2.01 | -0.18 | 1.60 | -2.76 | 2.22 | 1.26 |
| 2013 | 0.15 | 1.21 | -1.31 | 0.82 | -4.17 | 0.22 | -0.93 |
| 2014 | 0.21 | -0.25 | -1.73 | -0.37 | -3.42 | -0.65 | -1.36 |
| 2015 | 0.27 | 0.18 | -1.17 | 0.42 | -2.44 | -0.46 | -1.10 |
| 2016 | 0.49 | 0.98 | -0.48 | 1.25 | -1.44 | 1.68 | 0.91 |
| 2017 | 0.73 | 1.23 | -0.72 | 1.20 | -2.78 | 1.11 | 0.13 |
| 2018 | 0.57 | 1.74 | -0.08 | 2.19 | -1.41 | 0.45 | -0.42 |
| 2019 | -0.14 | 0.30 | -1.20 | -0.51 | -3.40 | 1.95 | 1.15 |
| 2020 | 1.11 | 1.87 | 1.46 | 1.84 | 0.98 | 1.35 | 1.11 |
| 2021 | 0.00 | 0.59 | -0.21 | 0.16 | -1.38 | 1.05 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.89

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 3.63% against 3.57%).
- Against the market: long side 1.96% a year (Sharpe 0.90), short side 1.60% (Sharpe 0.84; positive = its names lagged the market); long share 55%. Raw: long 9.84%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.97% | 0.69 | 0.33 |
| mid | 42% | 1.51% | 0.97 | 0.34 |
| high | 30% | 1.08% | 0.66 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.041% | -1.2% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.031% | -0.9% | 2014 |
| INSM@2004-01-02 | INSM | 0.030% | 0.8% | 2055 |
| CWEI@2004-01-02 |  | -0.028% | -0.8% | 1340 |
| GCO@2004-01-02 | GCO | 0.026% | 0.7% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.025% | -0.7% | 2517 |
| STRP@2013-08-01 |  | -0.025% | -0.7% | 565 |
| X@2004-01-02 | X | -0.025% | -0.7% | 2517 |
| ITG@2004-01-02 |  | -0.025% | -0.7% | 1805 |
| NX@2008-04-24 | NX | 0.024% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00108 | 281.1% | -0.3023% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00129 | 134.8% | -0.1737% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1505% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00122 | 112.4% | -0.1367% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00092 | 145.0% | 0.1327% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 130.4% | 0.1258% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00125 | 95.2% | -0.1192% | -0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00121 | 95.1% | -0.1155% | -0.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00076 | 151.2% | -0.1148% | -0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00090 | 124.5% | 0.1122% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: 37% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 3.18% against 3.11%).
- Against the market: long side 1.30% a year (Sharpe 0.62), short side 1.81% (Sharpe 0.95; positive = its names lagged the market); long share 42%. Raw: long 9.18%, short -6.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 1.61% | 1.13 | 0.33 |
| mid | 33% | 1.04% | 0.66 | 0.34 |
| high | 15% | 0.46% | 0.30 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -1.6% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.042% | -1.3% | 2013 |
| CWEI@2004-01-02 |  | -0.034% | -1.1% | 1336 |
| STRP@2013-08-01 |  | -0.028% | -0.9% | 564 |
| GCO@2004-01-02 | GCO | 0.028% | 0.9% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.028% | 0.9% | 1087 |
| KOP@2006-02-01 | KOP | 0.027% | 0.9% | 2501 |
| MBI@2004-01-02 | MBI | -0.027% | -0.9% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.025% | 0.8% | 2390 |
| OMER@2009-10-08 | OMER | -0.024% | -0.8% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00086 | 281.1% | -0.2421% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00079 | 230.9% | -0.1833% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00126 | 134.8% | -0.1702% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00173 | 95.2% | -0.1649% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00054 | 295.4% | 0.1606% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1440% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00083 | 151.2% | -0.1262% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00094 | 124.5% | 0.1174% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1159% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1131% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.21 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **7,212**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
