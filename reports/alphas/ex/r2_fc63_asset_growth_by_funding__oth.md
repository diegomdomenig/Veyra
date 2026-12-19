# r2_fc63_asset_growth_by_funding__oth

-(dA - ext - ret): growth that neither external nor retained funds explain (stock-paid deals, operating liabilities), clipped +-3; growers only (SD4(AX) / AX[4] > 0.05); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.27** |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / -0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.28 / -0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 16% / -21% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -2.09 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0027 / -2.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -1.21% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.26% / -0.41% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.27 | -0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.55 | -0.34 |
| residual Sharpe after momentum and reversal | -0.07 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.28 | -0.10 |
| rank IC x 100 | -0.19 | -0.10 |
| IC t-stat | -2.09 | -0.88 |
| P&L t-stat, gross, unsmoothed | -1.67 | -1.02 |
| Sharpe, gross, best-net half-life | -0.27 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.27 | **-0.07** | -0.28 | -0.01 | 0.26 |
| unsmoothed (h0) | -0.55 | -0.41 | -0.28 | -0.00 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | -0.43 | 0.03 | 0.06 | -0.25 | -0.49 | 0.01 | -0.41 | 0.13 | 0.38 | 0.39 | 0.51 | 0.35 | -0.43 | 0.60 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | -0.55 | -2.21% | 0.55% | 4.4% |
| 2 | -0.81 | -0.54 | -2.08% | 0.44% | 3.5% |
| 5 | -0.79 | -0.53 | -1.99% | 0.40% | 3.2% |
| 10 | -0.75 | -0.50 | -1.89% | 0.38% | 3.0% |
| 20 | -0.69 | -0.44 | -1.70% | 0.35% | 2.7% |
| 40 | -0.57 | -0.34 | -1.39% | 0.32% | 2.5% |
| 60 | -0.50 | -0.27 | -1.21% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.19 | -0.19 | -0.18 | -0.18 | -0.17 | -0.17 | -0.16 | -0.17 | -0.16 | -0.16 | -0.16 | -0.15 | -0.16 | -0.16 | -0.16 | -0.16 | -0.17 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.76 | 0.36 | -0.44 | -0.98 | 0.76 | 0.36 |
| 2013 | -0.11 | 0.11 | -0.26 | -0.18 | -0.66 | 0.11 | -0.26 |
| 2014 | -0.21 | -1.25 | -1.56 | -1.81 | -2.22 | -1.25 | -1.56 |
| 2015 | -0.44 | -0.35 | -0.59 | -0.15 | -0.45 | -0.35 | -0.59 |
| 2016 | 0.42 | 2.14 | 1.91 | 1.95 | 1.61 | 2.14 | 1.91 |
| 2017 | -0.56 | -1.04 | -1.37 | -1.20 | -1.62 | -1.04 | -1.37 |
| 2018 | -0.23 | -0.78 | -1.02 | -0.75 | -1.09 | -0.78 | -1.02 |
| 2019 | -0.13 | -1.31 | -1.58 | -0.83 | -1.23 | -1.31 | -1.58 |
| 2020 | -0.75 | -1.67 | -1.83 | -2.11 | -2.30 | -1.67 | -1.83 |
| 2021 | 0.23 | 1.00 | 0.82 | 0.44 | 0.18 | 1.00 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.27

- Top 1% of name-days: 64% of the gross P&L (16% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.66% against -0.65%).
- Against the market: long side -0.26% a year (Sharpe -0.24), short side -0.41% (Sharpe -0.18; positive = its names lagged the market); long share 38%. Raw: long 7.61%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -134% | 0.87% | 0.83 | 0.31 |
| mid | 112% | -0.73% | -0.57 | 0.35 |
| high | 121% | -0.79% | -0.76 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | 0.070% | -10.7% | 366 |
| UBNT@2011-10-14 | UI | 0.066% | -10.0% | 2307 |
| DXCM@2005-04-14 | DXCM | -0.062% | 9.5% | 2480 |
| MKTX@2004-11-05 | MKTX | 0.059% | -9.1% | 2483 |
| NTLA@2016-05-06 | NTLA | 0.059% | -9.0% | 957 |
| PANW@2012-07-20 | PANW | -0.056% | 8.6% | 2081 |
| LTHM@2018-10-11 | LTHM | 0.050% | -7.7% | 541 |
| PTC@2004-01-02 | PAR | -0.050% | 7.6% | 442 |
| NBIX@2004-01-02 | NBIX | 0.050% | -7.6% | 2370 |
| ALGN@2004-01-02 | ALGN | -0.049% | 7.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00152 | 281.1% | -0.4263% | 6.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00130 | 295.4% | 0.3834% | -5.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00345 | 68.6% | 0.2364% | -3.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00183 | 121.7% | 0.2223% | -3.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00336 | -62.9% | -0.2113% | 3.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00182 | 112.2% | 0.2037% | -3.1% |  |
| 2021-02-08 | APPY@2007-08-28 | RIOT | 0.00479 | 40.2% | 0.1926% | -3.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00188 | 101.1% | -0.1904% | 2.9% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00297 | -61.9% | -0.1840% | 2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00122 | 145.0% | -0.1769% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.55

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe -0.53 (return a year -1.32% against -1.41%).
- Against the market: long side -0.52% a year (Sharpe -0.43), short side -0.89% (Sharpe -0.35; positive = its names lagged the market); long share 37%. Raw: long 7.34%, short -8.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -44% | 0.61% | 0.53 | 0.31 |
| mid | 70% | -0.98% | -0.75 | 0.35 |
| high | 74% | -1.04% | -0.88 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.077% | -5.5% | 1239 |
| APPY@2007-08-28 | RIOT | 0.075% | -5.3% | 366 |
| TSLA@2010-06-29 | TSLA | -0.064% | 4.5% | 2238 |
| ICPT@2012-10-11 | ICPT | -0.062% | 4.4% | 1269 |
| MKTX@2004-11-05 | MKTX | 0.060% | -4.3% | 2170 |
| PANW@2012-07-20 | PANW | -0.057% | 4.1% | 2008 |
| STMP@2004-01-02 |  | -0.055% | 3.9% | 2171 |
| SOLR@2008-07-24 |  | -0.049% | 3.5% | 164 |
| EXAS@2004-01-02 | EXAS | -0.049% | 3.5% | 2116 |
| DXCM@2005-04-14 | DXCM | -0.049% | 3.5% | 2099 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00197 | 295.4% | 0.5809% | -4.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00151 | 281.1% | -0.4257% | 3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00199 | 146.0% | 0.2906% | -2.1% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00328 | 72.9% | 0.2389% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00122 | 171.6% | -0.2100% | 1.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00222 | -92.8% | -0.2061% | 1.5% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00183 | 112.2% | 0.2053% | -1.5% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00306 | -62.9% | -0.1923% | 1.4% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00290 | 66.2% | -0.1918% | 1.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00184 | 101.1% | -0.1861% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.29 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **88,454**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
