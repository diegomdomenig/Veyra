# r2_an78_sr_defended_drop__z4

As main with the shock threshold z[d] <= -4.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.13 / -0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.25 / -0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 26% / 75% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.75 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0040 / -1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / -0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | -0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.47 | -0.35 |
| residual Sharpe after momentum and reversal | 0.13 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | -0.05 |
| rank IC x 100 | -0.04 | 0.03 |
| IC t-stat | -0.75 | 0.49 |
| P&L t-stat, gross, unsmoothed | -1.57 | -1.18 |
| Sharpe, gross, best-net half-life | 0.26 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **0.13** | 0.25 | -0.02 | 0.18 |
| unsmoothed (h0) | -0.47 | -0.49 | 0.16 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | 0.17 | 0.01 | -0.01 | 0.07 | 0.41 | 0.01 | 0.18 | 0.02 | -0.21 | -0.18 | -0.25 | -0.18 | 0.20 | 0.21 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | -0.47 | -7.99% | 3.92% | 31.1% |
| 2 | -0.55 | -0.21 | -4.21% | 2.38% | 18.9% |
| 5 | -0.54 | -0.24 | -3.35% | 1.59% | 12.6% |
| 10 | -0.52 | -0.25 | -2.55% | 1.10% | 8.7% |
| 20 | -0.24 | 0.01 | -0.94% | 0.74% | 5.9% |
| 40 | -0.11 | 0.15 | -0.33% | 0.52% | 4.2% |
| 60 | 0.00 | 0.26 | 0.01% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | 0.04 | 0.04 | 0.01 | 0.05 | 0.02 | 0.03 | 0.03 | 0.02 | 0.02 | 0.04 | -0.01 | 0.02 | -0.03 | -0.04 | -0.06 | -0.03 | 0.03 | 0.03 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.48 | 0.20 | 0.46 | -0.11 | 0.48 | 0.20 |
| 2013 | -0.11 | 0.33 | 0.03 | -0.87 | -1.48 | 0.33 | 0.03 |
| 2014 | 0.21 | 0.58 | 0.30 | 0.35 | -0.07 | 0.58 | 0.30 |
| 2015 | -0.30 | -0.57 | -0.82 | -1.70 | -2.16 | -0.57 | -0.82 |
| 2016 | -0.40 | -0.49 | -0.77 | -1.14 | -1.78 | -0.49 | -0.77 |
| 2017 | -0.10 | -0.13 | -0.41 | -1.41 | -1.96 | -0.13 | -0.41 |
| 2018 | -0.06 | 0.82 | 0.56 | -0.69 | -1.19 | 0.82 | 0.56 |
| 2019 | 0.14 | 0.42 | 0.19 | 0.65 | 0.08 | 0.42 | 0.19 |
| 2020 | -0.06 | 0.43 | 0.23 | -1.38 | -1.81 | 0.43 | 0.23 |
| 2021 | 0.22 | 0.67 | 0.43 | 0.56 | 0.17 | 0.67 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: -9% of the gross P&L (26% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.64% against 0.71%).
- Against the market: long side 0.76% a year (Sharpe 0.33), short side -0.06% (Sharpe -0.03; positive = its names lagged the market); long share 109%. Raw: long 8.64%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.55% | 0.41 | 0.23 |
| mid | 105% | 0.74% | 0.43 | 0.34 |
| high | -83% | -0.59% | -0.30 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.156% | 22.1% | 2502 |
| HRIw@2016-06-20 | HRI | 0.131% | 18.5% | 449 |
| SOLR@2008-07-24 |  | 0.125% | 17.7% | 270 |
| WDAY@2012-10-12 | WDAY | 0.118% | 16.8% | 1722 |
| VRTV@2014-07-02 | VRTV | 0.111% | 15.7% | 896 |
| ENDP@2004-01-02 | ENDP | -0.109% | -15.5% | 1865 |
| PBYI@2012-10-19 | PBYI | -0.109% | -15.4% | 1845 |
| ETSY@2015-04-16 | ETSY | 0.108% | 15.3% | 1296 |
| WDC@2004-01-02 | WDC | -0.099% | -13.9% | 2517 |
| CCXI@2012-02-08 | CCXI | 0.098% | 13.8% | 165 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00336 | 295.4% | -0.9921% | -14.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00433 | 193.5% | 0.8378% | 11.9% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.01095 | 68.7% | -0.7521% | -10.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00792 | -92.8% | 0.7349% | 10.4% | yes |
| 2019-08-02 | GLUU@2007-03-22 | GLUU | 0.01679 | -36.5% | -0.6127% | -8.7% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00772 | 78.6% | 0.6071% | 8.6% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.01211 | 49.0% | 0.5927% | 8.4% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.01165 | -44.4% | 0.5176% | 7.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00532 | 96.0% | 0.5103% | 7.2% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | 0.00827 | -60.6% | -0.5011% | -7.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.47

- Top 1% of name-days: 64% of the gross P&L (16% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe -0.55 (return a year -4.16% against -3.85%).
- Against the market: long side -1.71% a year (Sharpe -0.27), short side -2.12% (Sharpe -0.33; positive = its names lagged the market); long share 45%. Raw: long 4.03%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | -0.63% | -0.15 | 0.19 |
| mid | 43% | -1.67% | -0.33 | 0.29 |
| high | 40% | -1.55% | -0.27 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MWK@2019-06-12 | ATER | 0.846% | -21.9% | 21 |
| ZFGN@2014-06-19 | ZFGN | -0.486% | 12.6% | 48 |
| NAVI@2014-05-01 | NAVI | -0.453% | 11.8% | 43 |
| LRW@2004-01-02 | TBI | -0.370% | 9.6% | 84 |
| GLOG@2012-03-30 | GLOG | -0.350% | 9.1% | 21 |
| TCDA@2018-06-28 | TCDA | -0.338% | 8.8% | 33 |
| ADNT@2016-10-31 | ADNT | 0.316% | -8.2% | 86 |
| MMR@2004-01-02 | MMR | 0.315% | -8.2% | 20 |
| WVE@2015-11-11 | WVE | -0.306% | 8.0% | 39 |
| VRX@2004-01-02 | VRX | -0.278% | 7.2% | 92 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.07709 | -92.8% | 7.1508% | -18.6% | yes |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.09586 | -50.7% | -4.8612% | 12.6% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.11024 | -40.7% | 4.4832% | -11.6% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | 0.07993 | 52.4% | 4.1860% | -10.9% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.07414 | 51.2% | -3.7999% | 9.9% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.10474 | 35.7% | -3.7400% | 9.7% |  |
| 2018-07-24 | NVRO@2014-11-06 | NVRO | -0.12266 | -26.3% | 3.2260% | -8.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.03678 | 87.0% | 3.2002% | -8.3% |  |
| 2015-10-22 | LRW@2004-01-02 | TBI | -0.14789 | 20.9% | -3.0889% | 8.0% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | 0.07457 | -37.2% | -2.7748% | 7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.04 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **93,879**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
