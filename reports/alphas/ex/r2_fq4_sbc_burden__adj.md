# r2_fq4_sbc_burden__adj

-(TTM stock pay / (operating income + stock pay)) where that 'adjusted' operating income is positive, clipped at -2: the share of non-GAAP profit that is stock pay.

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.73** |
| Sharpe, gross, unsmoothed | -0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.70 / -0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.72 / -0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 13% / 6% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.93 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.24 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.93 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.96 |
| Sharpe, net, traded one session later | -0.93 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | -2.55% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.80% / -1.25% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 65% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.73 | -0.51 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | -0.73 | -0.57 |
| residual Sharpe after momentum and reversal | -0.70 | -0.39 |
| Sharpe, gross, returns clipped at ±30% | -0.72 | -0.45 |
| rank IC x 100 | -0.14 | 0.14 |
| IC t-stat | -0.93 | 0.79 |
| P&L t-stat, gross, unsmoothed | -2.24 | -1.71 |
| Sharpe, gross, best-net half-life | -0.74 | -0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.93 | -0.65 |
| best-net half-life | 40 | 60 |
| style R² | 0.60 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.73 | **-0.70** | -0.29 | 0.06 | 0.23 |
| unsmoothed (h0) | -0.73 | -0.70 | -0.29 | 0.06 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.12 | -0.36 | 0.00 | -0.03 | -0.14 | -0.47 | -0.02 | -0.37 | 0.04 | 0.46 | 0.41 | 0.50 | 0.47 | -0.36 | 0.60 | -1.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | -0.73 | -2.63% | 0.38% | 3.0% |
| 2 | -0.97 | -0.77 | -2.67% | 0.31% | 2.5% |
| 5 | -0.98 | -0.78 | -2.68% | 0.30% | 2.3% |
| 10 | -0.96 | -0.76 | -2.63% | 0.29% | 2.3% |
| 20 | -0.96 | -0.76 | -2.62% | 0.28% | 2.2% |
| 40 | -0.93 | -0.74 | -2.55% | 0.28% | 2.2% |
| 60 | -0.94 | -0.75 | -2.59% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.15 | -0.16 | -0.16 | -0.16 | -0.16 | -0.16 | -0.16 | -0.17 | -0.17 | -0.17 | -0.17 | -0.17 | -0.17 | -0.17 | -0.18 | -0.17 | -0.17 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.54 | 0.16 | 0.54 | 0.16 | 0.41 | 0.09 |
| 2013 | 0.32 | -0.77 | -1.19 | -0.77 | -1.19 | -0.09 | -0.45 |
| 2014 | -0.10 | -1.68 | -1.98 | -1.68 | -1.98 | -1.75 | -2.00 |
| 2015 | -0.12 | -1.26 | -1.50 | -1.26 | -1.50 | -1.38 | -1.59 |
| 2016 | 0.45 | 0.93 | 0.70 | 0.93 | 0.70 | 0.89 | 0.70 |
| 2017 | -0.27 | -1.38 | -1.68 | -1.38 | -1.68 | -1.56 | -1.80 |
| 2018 | -0.85 | -1.95 | -2.21 | -1.95 | -2.21 | -1.97 | -2.19 |
| 2019 | -0.22 | -0.04 | -0.29 | -0.04 | -0.29 | -0.21 | -0.43 |
| 2020 | -1.46 | -2.06 | -2.21 | -2.06 | -2.21 | -2.05 | -2.18 |
| 2021 | 0.58 | 0.63 | 0.44 | 0.63 | 0.44 | 0.76 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.73

- Top 1% of name-days: 39% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe -0.72 (return a year -1.95% against -2.00%).
- Against the market: long side -0.74% a year (Sharpe -0.42), short side -1.30% (Sharpe -0.84; positive = its names lagged the market); long share 36%. Raw: long 7.14%, short -9.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | -0.30% | -0.29 | 0.33 |
| mid | 31% | -0.61% | -0.57 | 0.33 |
| high | 54% | -1.09% | -0.81 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | 0.098% | -4.9% | 2307 |
| AMZN@2004-01-02 | AMZN | -0.084% | 4.2% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.077% | 3.8% | 1218 |
| HEES@2006-01-31 | HEES | 0.070% | -3.5% | 2412 |
| WLL@2004-01-02 | WLL | -0.063% | 3.2% | 1542 |
| WHR@2004-01-02 | WHR | 0.062% | -3.1% | 2517 |
| MOXC@2016-11-15 | MOXC | -0.060% | 3.0% | 85 |
| CWEI@2004-01-02 |  | 0.059% | -2.9% | 1222 |
| ADPT@2014-06-25 | ADPT | -0.058% | 2.9% | 275 |
| PANW@2012-07-20 | PANW | -0.057% | 2.9% | 2081 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00209 | 146.0% | 0.3057% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00200 | 112.4% | 0.2247% | -1.1% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | 0.00369 | 50.8% | 0.1875% | -0.9% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00298 | 62.4% | 0.1857% | -0.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00195 | 91.1% | 0.1776% | -0.9% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.00294 | 58.6% | 0.1721% | -0.9% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00282 | -57.4% | -0.1619% | 0.8% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.00440 | -35.6% | -0.1569% | 0.8% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00229 | -67.2% | -0.1541% | 0.8% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | 0.00327 | 46.9% | 0.1535% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.04 | -0.41 |

## Trials

Trials in this window, every evaluation counted: **19,308**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
