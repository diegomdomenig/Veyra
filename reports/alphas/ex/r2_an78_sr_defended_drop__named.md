# r2_an78_sr_defended_drop__named

As main on named brokers only (anonymous items left out).

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.16 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.02 / -0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1264% / 24% / 702% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.15 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | -0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.32 | -0.42 |
| residual Sharpe after momentum and reversal | -0.16 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | -0.08 |
| rank IC x 100 | 0.01 | 0.03 |
| IC t-stat | 0.15 | 0.56 |
| P&L t-stat, gross, unsmoothed | -1.09 | -1.32 |
| Sharpe, gross, best-net half-life | 0.02 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.02 | **-0.16** | 0.25 | -0.01 | 0.21 |
| unsmoothed (h0) | -0.32 | -0.33 | 0.22 | -0.10 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | 0.16 | -0.01 | 0.03 | -0.02 | 0.45 | 0.00 | 0.23 | 0.05 | -0.22 | -0.20 | -0.21 | -0.21 | 0.14 | 0.24 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | -0.32 | -6.82% | 4.25% | 33.7% |
| 2 | -0.59 | -0.18 | -3.96% | 2.49% | 19.7% |
| 5 | -0.47 | -0.13 | -2.67% | 1.68% | 13.3% |
| 10 | -0.47 | -0.15 | -2.01% | 1.15% | 9.1% |
| 20 | -0.42 | -0.12 | -1.39% | 0.76% | 6.0% |
| 40 | -0.32 | -0.03 | -0.86% | 0.53% | 4.2% |
| 60 | -0.26 | 0.02 | -0.65% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.01 | 0.02 | -0.00 | 0.01 | 0.00 | 0.01 | 0.01 | 0.03 | 0.01 | 0.01 | 0.02 | 0.05 | 0.04 | 0.01 | -0.01 | -0.04 | -0.02 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -1.35 | -1.66 | -0.57 | -1.31 | -1.35 | -1.66 |
| 2013 | 0.05 | -0.24 | -0.63 | -1.12 | -2.11 | -0.24 | -0.63 |
| 2014 | 0.00 | 2.20 | 1.91 | -0.01 | -0.43 | 2.20 | 1.91 |
| 2015 | 0.16 | -0.01 | -0.30 | -0.86 | -1.40 | -0.01 | -0.30 |
| 2016 | -0.18 | -0.45 | -0.77 | 0.16 | -0.54 | -0.45 | -0.77 |
| 2017 | -0.10 | 0.70 | 0.40 | -1.09 | -1.79 | 0.70 | 0.40 |
| 2018 | -0.12 | 0.55 | 0.27 | -0.44 | -1.23 | 0.55 | 0.27 |
| 2019 | 0.00 | -0.73 | -0.99 | -1.05 | -1.86 | -0.73 | -0.99 |
| 2020 | 0.12 | -0.69 | -0.93 | -0.37 | -0.89 | -0.69 | -0.93 |
| 2021 | 0.11 | 0.37 | 0.12 | 1.24 | 0.72 | 0.37 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.02

- Top 1% of name-days: -1264% of the gross P&L (24% of the absolute contributions); top 10 names: 702%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.04% against 0.05%).
- Against the market: long side 0.42% a year (Sharpe 0.21), short side -0.39% (Sharpe -0.20; positive = its names lagged the market); long share 1413%. Raw: long 8.30%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.02% | 0.01 | 0.22 |
| mid | -33% | -0.02% | -0.01 | 0.32 |
| high | 100% | 0.05% | 0.03 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.187% | 391.7% | 172 |
| TSLA@2010-06-29 | TSLA | 0.145% | 303.4% | 2505 |
| WDC@2004-01-02 | WDC | -0.118% | -248.0% | 1929 |
| GPRO@2014-06-26 | GPRO | 0.102% | 212.5% | 1150 |
| MDV@2006-03-15 |  | 0.096% | 201.2% | 1196 |
| FEYE@2013-09-20 | MNDT | 0.090% | 187.6% | 1798 |
| NVDA@2004-01-02 | NVDA | -0.088% | -184.2% | 2517 |
| ENDP@2004-01-02 | ENDP | -0.083% | -172.8% | 1865 |
| AMD@2004-01-02 | AMD | 0.082% | 171.8% | 1194 |
| VVUS@2004-01-02 | VVUS | -0.077% | -161.5% | 628 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01114 | -92.8% | 1.0332% | 216.5% | yes |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.01164 | 51.2% | -0.5964% | -125.0% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01055 | -55.0% | 0.5801% | 121.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.01080 | -51.9% | 0.5601% | 117.4% |  |
| 2015-09-29 | ESPR@2013-06-26 | ESPR | 0.01084 | -47.8% | -0.5179% | -108.5% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.00993 | 49.0% | 0.4863% | 101.9% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.00908 | 52.5% | 0.4769% | 99.9% |  |
| 2021-08-25 | PTIE@2004-01-02 | SAVA | 0.01483 | -31.4% | -0.4654% | -97.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00588 | 74.6% | -0.4387% | -91.9% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | -0.01135 | -37.2% | 0.4224% | 88.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.32

- Top 1% of name-days: 91% of the gross P&L (16% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -2.45% against -2.33%).
- Against the market: long side 0.68% a year (Sharpe 0.13), short side -3.02% (Sharpe -0.48; positive = its names lagged the market); long share -29%. Raw: long 7.88%, short -10.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | -1.54% | -0.36 | 0.21 |
| mid | 18% | -0.43% | -0.10 | 0.31 |
| high | 16% | -0.36% | -0.07 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EB@2018-09-20 | EB | 0.534% | -22.9% | 40 |
| FXCM@2010-12-02 | FXCM | -0.527% | 22.6% | 9 |
| MDV@2006-03-15 | MDVN | 0.434% | -18.6% | 84 |
| SOLR@2008-07-24 | GTAT | 0.419% | -18.0% | 44 |
| CIEN@2004-01-02 | CIEN | -0.341% | 14.7% | 181 |
| TK@2004-01-02 | TK | 0.297% | -12.7% | 63 |
| WVE@2015-11-11 | WVE | -0.296% | 12.7% | 51 |
| OAS@2010-06-17 | OAS | -0.272% | 11.7% | 131 |
| ILMN@2004-01-02 | ILMN | 0.256% | -11.0% | 243 |
| EBAY@2004-01-02 | EBAY | 0.254% | -10.9% | 374 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.08402 | -92.8% | 7.7934% | -33.5% | yes |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.12591 | 33.0% | -4.1610% | 17.9% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.08870 | 45.6% | -4.0469% | 17.4% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.07123 | 51.2% | -3.6503% | 15.7% |  |
| 2021-04-21 | THLD@2005-02-04 | MTEM | 0.33073 | 9.5% | 3.1577% | -13.6% |  |
| 2015-01-23 | FXCM@2010-12-02 | FXCM | -0.12509 | -23.5% | 2.9456% | -12.7% |  |
| 2015-10-22 | LRW@2004-01-02 | TBI | -0.12508 | 20.9% | -2.6126% | 11.2% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.04641 | -49.5% | -2.2958% | 9.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.02610 | 87.0% | 2.2710% | -9.8% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.03977 | -55.7% | -2.2156% | 9.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.07 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **93,977**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
