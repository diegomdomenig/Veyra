# r2_pm2_resid_mom_pca__xraw

Main with raw 12-1 momentum T-stat regressed out each day.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.25 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.23 / -0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 119% / 13% / -12% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.33 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.17 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -1.00% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.49% / 0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.26 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.37 | -0.52 |
| residual Sharpe after momentum and reversal | -0.25 | -0.41 |
| Sharpe, gross, returns clipped at ±30% | -0.23 | -0.33 |
| rank IC x 100 | -0.03 | -0.39 |
| IC t-stat | -0.33 | -2.76 |
| P&L t-stat, gross, unsmoothed | -1.17 | -1.65 |
| Sharpe, gross, best-net half-life | -0.21 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.41 |
| best-net half-life | 40 | 60 |
| style R² | 0.08 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.21 | **-0.25** | -0.01 | 0.04 | 0.01 |
| unsmoothed (h0) | -0.37 | -0.37 | -0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.10 | 0.17 | -0.09 | 0.02 | 0.06 | 0.01 | -0.11 | -0.10 | -0.01 | 0.07 | 0.04 | 0.02 | -0.08 | 0.02 | 0.08 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.37 | -2.34% | 1.23% | 9.7% |
| 2 | -0.72 | -0.35 | -1.67% | 0.59% | 4.7% |
| 5 | -0.63 | -0.33 | -1.46% | 0.44% | 3.5% |
| 10 | -0.56 | -0.29 | -1.29% | 0.37% | 2.9% |
| 20 | -0.48 | -0.23 | -1.10% | 0.32% | 2.5% |
| 40 | -0.45 | -0.21 | -1.00% | 0.30% | 2.4% |
| 60 | -0.46 | -0.21 | -1.00% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.05 | -0.04 | -0.05 | -0.05 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.05 | -0.04 | -0.04 | -0.04 | -0.05 | -0.05 | -0.04 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.97 | -1.30 | -1.13 | -2.03 | -0.97 | -1.30 |
| 2013 | -0.27 | -1.06 | -1.42 | -0.30 | -1.27 | -1.06 | -1.42 |
| 2014 | -0.11 | -0.38 | -0.75 | -0.76 | -1.63 | -0.38 | -0.75 |
| 2015 | -0.12 | -1.09 | -1.41 | -1.31 | -2.09 | -1.09 | -1.41 |
| 2016 | -0.24 | -0.60 | -0.85 | -0.91 | -1.50 | -0.60 | -0.85 |
| 2017 | 0.57 | 1.16 | 0.89 | 1.05 | 0.23 | 1.16 | 0.89 |
| 2018 | 0.43 | 0.39 | 0.03 | 0.72 | -0.36 | 0.39 | 0.03 |
| 2019 | -0.49 | -0.85 | -1.21 | -1.09 | -2.01 | -0.85 | -1.21 |
| 2020 | -0.26 | -0.93 | -1.11 | -1.46 | -1.83 | -0.93 | -1.11 |
| 2021 | 0.37 | 1.11 | 0.95 | 0.96 | 0.56 | 1.11 | 0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.21

- Top 1% of name-days: 119% of the gross P&L (13% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.49% against -0.46%).
- Against the market: long side -0.49% a year (Sharpe -0.36), short side 0.04% (Sharpe 0.04; positive = its names lagged the market); long share 109%. Raw: long 7.37%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | -0.35% | -0.34 | 0.32 |
| mid | -28% | 0.13% | 0.13 | 0.33 |
| high | 51% | -0.23% | -0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.035% | -7.6% | 1257 |
| PTC@2004-01-02 | PAR | -0.035% | 7.5% | 442 |
| OIS@2004-01-02 | OIS | -0.034% | 7.5% | 2075 |
| EXXI@2007-08-01 | EXXI | 0.034% | -7.5% | 733 |
| BOOT@2014-10-30 | BOOT | -0.029% | 6.3% | 1398 |
| NVDA@2004-01-02 | NVDA | 0.029% | -6.2% | 2517 |
| BCEI@2011-12-15 |  | 0.028% | -6.2% | 1416 |
| CLF@2004-01-02 | CLF | 0.028% | -6.2% | 2223 |
| ZONA@2004-01-02 | RPRX | -0.028% | 6.1% | 674 |
| SIG@2004-11-16 | SIG | 0.027% | -6.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00312 | 66.2% | 0.2063% | -4.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00134 | 146.0% | -0.1953% | 4.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00104 | 171.6% | -0.1786% | 3.9% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | 0.00316 | -52.9% | -0.1674% | 3.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00125 | 119.6% | 0.1497% | -3.3% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | 0.00307 | -44.4% | -0.1365% | 3.0% |  |
| 2020-03-09 | OKE@2004-01-02 | OKE | 0.00343 | -37.8% | -0.1296% | 2.8% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00168 | 69.2% | 0.1164% | -2.5% |  |
| 2020-03-19 | OKE@2004-01-02 | OKE | 0.00321 | 33.3% | 0.1069% | -2.3% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.00172 | -61.6% | 0.1061% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 98% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe -0.38 (return a year -0.87% against -0.86%).
- Against the market: long side -0.66% a year (Sharpe -0.48), short side -0.19% (Sharpe -0.16; positive = its names lagged the market); long share 78%. Raw: long 7.20%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | -0.34% | -0.31 | 0.32 |
| mid | 6% | -0.06% | -0.05 | 0.33 |
| high | 54% | -0.46% | -0.43 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OIS@2004-01-02 | OIS | -0.038% | 4.4% | 2075 |
| EXXI@2007-08-01 | EXXI | 0.033% | -3.8% | 733 |
| CLF@2004-01-02 | CLF | 0.033% | -3.8% | 2223 |
| NVDA@2004-01-02 | NVDA | 0.032% | -3.7% | 2517 |
| SM@2004-01-02 | SM | -0.031% | 3.7% | 2307 |
| PTC@2004-01-02 | PAR | -0.030% | 3.5% | 442 |
| ARIA@2004-01-02 |  | 0.030% | -3.4% | 1257 |
| TSE@2014-06-12 | TSE | 0.028% | -3.3% | 1471 |
| CIR@2004-01-02 | CIR | -0.028% | 3.2% | 2454 |
| MOV@2004-01-02 | MOV | 0.028% | -3.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00183 | 146.0% | -0.2669% | 3.1% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00281 | 66.2% | 0.1863% | -2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00057 | 295.4% | 0.1687% | -2.0% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | 0.00296 | -52.9% | -0.1567% | 1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00086 | 171.6% | -0.1479% | 1.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00148 | 84.4% | 0.1250% | -1.5% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | 0.00278 | -44.4% | -0.1236% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1205% | 1.4% |  |
| 2020-03-09 | OKE@2004-01-02 | OKE | 0.00303 | -37.8% | -0.1145% | 1.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00104 | 108.0% | 0.1127% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.12 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **10,362**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
