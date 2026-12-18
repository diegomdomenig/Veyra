# r2_ps14_liq_matched_horizon_rev__fast_z10

-Z_10 to t-1 only in the fastest third (slow < 1/3): the sharp test.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.33 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.75 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 110% / 18% / -2% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.26 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 16.5% |
| cost-model cost a year | 7.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / 1.58% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.46 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.55 | 0.44 |
| residual Sharpe after momentum and reversal | 0.33 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.53 |
| rank IC x 100 | -0.03 | -0.05 |
| IC t-stat | -0.26 | -0.42 |
| P&L t-stat, gross, unsmoothed | 1.47 | 1.28 |
| Sharpe, gross, best-net half-life | 0.63 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.10 |
| best-net half-life | 5 | 10 |
| style R² | 0.41 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.63 | **0.33** | -0.23 | 0.76 | 0.39 |
| unsmoothed (h0) | 0.55 | -0.11 | -0.10 | 1.18 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.32 | 0.03 | -0.09 | 0.05 | 0.22 | -0.17 | -0.52 | -0.00 | -0.26 | 0.13 | 0.23 | 0.13 | 0.16 | -0.01 | 0.41 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.55 | -2.72% | 5.42% | 43.0% |
| 2 | 0.01 | 0.62 | 0.03% | 2.82% | 22.4% |
| 5 | 0.16 | 0.63 | 0.76% | 2.08% | 16.5% |
| 10 | 0.15 | 0.53 | 0.75% | 1.60% | 12.7% |
| 20 | -0.03 | 0.26 | -0.13% | 1.22% | 9.7% |
| 40 | -0.25 | -0.02 | -1.33% | 0.95% | 7.6% |
| 60 | -0.36 | -0.16 | -1.95% | 0.85% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.05 | -0.00 | -0.03 | -0.06 | -0.03 | -0.01 | -0.06 | -0.05 | -0.00 | -0.04 | -0.11 | -0.14 | -0.13 | -0.11 | -0.12 | -0.12 | -0.16 | -0.09 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 2.40 | 1.63 | 1.96 | -0.05 | 2.40 | 1.63 |
| 2013 | 0.20 | -1.19 | -1.99 | -0.12 | -2.27 | -1.19 | -1.99 |
| 2014 | -0.33 | -0.73 | -1.29 | -0.95 | -2.38 | -0.73 | -1.29 |
| 2015 | -0.47 | -0.32 | -0.84 | -0.73 | -2.02 | -0.32 | -0.84 |
| 2016 | 0.09 | 1.96 | 1.36 | 0.67 | -0.82 | 1.96 | 1.36 |
| 2017 | 0.13 | 1.13 | 0.35 | 0.98 | -0.92 | 1.13 | 0.35 |
| 2018 | 0.22 | 0.18 | -0.57 | 2.28 | 0.28 | 0.18 | -0.57 |
| 2019 | -0.33 | 0.62 | -0.01 | -0.85 | -2.43 | 0.62 | -0.01 |
| 2020 | 0.15 | 1.20 | 0.96 | 1.58 | 1.07 | 1.20 | 0.96 |
| 2021 | 0.06 | 0.90 | 0.52 | 0.47 | -0.37 | 0.90 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.63

- Top 1% of name-days: 110% of the gross P&L (18% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 3.52% against 3.09%).
- Against the market: long side 1.50% a year (Sharpe 0.30), short side 1.58% (Sharpe 0.43; positive = its names lagged the market); long share 49%. Raw: long 9.38%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.59% | 0.35 | 0.25 |
| mid | 57% | 1.77% | 0.78 | 0.40 |
| high | 24% | 0.73% | 0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.122% | -4.0% | 2014 |
| BOOT@2014-10-30 | BOOT | -0.092% | -3.0% | 1471 |
| INSM@2004-01-02 | INSM | 0.088% | 2.8% | 2055 |
| ITCI@2014-01-31 | ITCI | -0.071% | -2.3% | 1595 |
| MUR@2004-01-02 | MUR | 0.070% | 2.3% | 2517 |
| TGI@2004-01-02 | TGI | 0.069% | 2.2% | 2517 |
| INGN@2014-02-14 | INGN | -0.068% | -2.2% | 1616 |
| RAD@2004-01-02 | RAD | 0.067% | 2.2% | 1488 |
| MNK@2013-07-01 | MNK | -0.067% | -2.2% | 1302 |
| CRBP@2015-04-16 | CRBP | 0.066% | 2.1% | 859 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00439 | 281.1% | -1.2340% | -4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00424 | 193.5% | -0.8201% | -2.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00557 | 95.2% | -0.5304% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00217 | 230.9% | -0.5000% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00340 | 134.8% | -0.4587% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00405 | 112.4% | -0.4558% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00151 | 295.4% | -0.4451% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00250 | 171.6% | 0.4297% | 1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00326 | 130.4% | 0.4254% | 1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00293 | 140.1% | 0.4106% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 76% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 3.25% against 2.95%).
- Against the market: long side 1.57% a year (Sharpe 0.29), short side 1.39% (Sharpe 0.36; positive = its names lagged the market); long share 53%. Raw: long 9.45%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.55% | 0.28 | 0.25 |
| mid | 57% | 1.68% | 0.69 | 0.40 |
| high | 25% | 0.73% | 0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.110% | -3.7% | 1149 |
| ICPT@2012-10-11 | ICPT | -0.086% | -2.9% | 1984 |
| INSM@2004-01-02 | INSM | 0.082% | 2.8% | 1548 |
| GME@2004-01-02 | GME | -0.076% | -2.6% | 2284 |
| DSW@2005-06-29 | DBI | 0.068% | 2.3% | 1823 |
| MGNX@2013-10-10 | MGNX | 0.068% | 2.3% | 1502 |
| AAVL@2014-07-31 | ADVM | 0.068% | 2.3% | 650 |
| MXWL@2004-01-02 | MXWL | -0.065% | -2.2% | 765 |
| MWK@2019-06-12 | ATER | -0.063% | -2.1% | 169 |
| CRC@2014-12-01 | CRC | 0.062% | 2.1% | 943 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00311 | 281.1% | -0.8734% | -3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00350 | 193.5% | -0.6766% | -2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00329 | 134.8% | -0.4433% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00301 | 145.0% | 0.4368% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00248 | 171.6% | 0.4249% | 1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00245 | 172.2% | 0.4219% | 1.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00320 | 112.4% | -0.3601% | -1.2% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00442 | 81.1% | -0.3583% | -1.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00397 | 87.0% | 0.3453% | 1.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00354 | 95.1% | -0.3361% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.07 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **5,560**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
