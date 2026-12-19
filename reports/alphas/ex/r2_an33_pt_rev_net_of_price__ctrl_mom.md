# r2_an33_pt_rev_net_of_price__ctrl_mom

Control: the stock's own 42-session log return through t-1 on the main's names.

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.53** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.53 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 27% / 50% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 1.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 2.13% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.00% / 0.93% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.11 | -0.11 |
| residual Sharpe after momentum and reversal | 0.53 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.34 |
| rank IC x 100 | 0.12 | 0.14 |
| IC t-stat | 1.36 | 1.33 |
| P&L t-stat, gross, unsmoothed | -0.33 | -0.38 |
| Sharpe, gross, best-net half-life | 0.53 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.53 | **0.53** | 0.94 | -0.16 | 0.63 |
| unsmoothed (h0) | -0.11 | 0.13 | 0.49 | -0.78 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.22 | 0.09 | 0.06 | -0.06 | -0.09 | 0.73 | 0.09 | 0.26 | 0.28 | -0.28 | -0.31 | -0.24 | -0.21 | 0.20 | 0.64 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | -0.11 | -3.91% | 2.95% | 23.4% |
| 2 | -0.33 | -0.05 | -2.11% | 1.55% | 12.3% |
| 5 | -0.18 | 0.05 | -1.08% | 1.13% | 9.0% |
| 10 | -0.05 | 0.14 | -0.29% | 0.89% | 7.1% |
| 20 | 0.15 | 0.31 | 0.88% | 0.70% | 5.6% |
| 40 | 0.37 | 0.51 | 2.03% | 0.56% | 4.4% |
| 60 | 0.39 | 0.53 | 2.13% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.10 | 0.15 | 0.15 | 0.18 | 0.20 | 0.19 | 0.19 | 0.16 | 0.16 | 0.16 | 0.17 | 0.15 | 0.17 | 0.16 | 0.21 | 0.20 | 0.20 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.57 | 0.42 | -0.19 | -0.81 | 0.57 | 0.42 |
| 2013 | 0.14 | 1.39 | 1.19 | 0.07 | -0.84 | 1.39 | 1.19 |
| 2014 | 0.13 | 1.28 | 1.10 | 2.63 | 2.08 | 1.28 | 1.10 |
| 2015 | 0.38 | 1.52 | 1.39 | 0.40 | -0.07 | 1.52 | 1.39 |
| 2016 | -0.03 | -0.90 | -1.08 | -0.10 | -0.60 | -0.90 | -1.08 |
| 2017 | -0.04 | 0.71 | 0.58 | 0.32 | -0.03 | 0.71 | 0.58 |
| 2018 | 0.13 | 1.25 | 1.09 | -0.80 | -1.46 | 1.25 | 1.09 |
| 2019 | 0.11 | -1.02 | -1.18 | -0.32 | -1.03 | -1.02 | -1.18 |
| 2020 | 0.03 | 0.23 | 0.14 | -1.47 | -1.78 | 0.23 | 0.14 |
| 2021 | 0.27 | 0.81 | 0.67 | -0.71 | -1.29 | 0.81 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.53

- Top 1% of name-days: -0% of the gross P&L (27% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 2.65% against 2.89%).
- Against the market: long side 2.00% a year (Sharpe 0.50), short side 0.93% (Sharpe 0.27; positive = its names lagged the market); long share 68%. Raw: long 9.83%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.52% | 0.29 | 0.18 |
| mid | 30% | 0.87% | 0.33 | 0.32 |
| high | 52% | 1.50% | 0.47 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | 0.233% | 8.1% | 40 |
| NVDA@2004-01-02 | NVDA | 0.206% | 7.1% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.202% | 7.0% | 2226 |
| VSI@2009-10-28 | VSI | 0.199% | 6.9% | 1469 |
| CWEI@2004-01-02 |  | -0.175% | -6.0% | 1340 |
| DEPO@2004-01-02 | ASRT | 0.168% | 5.8% | 392 |
| CLVS@2011-11-16 | CLVS | 0.167% | 5.8% | 1913 |
| SPWRA@2008-09-30 | SPWR | 0.149% | 5.2% | 2331 |
| PCYC@2004-01-02 |  | 0.146% | 5.0% | 857 |
| AMD@2004-01-02 | AMD | 0.143% | 4.9% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01593 | 140.1% | 2.2321% | 7.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00849 | 145.0% | 1.2304% | 4.3% |  |
| 2017-06-19 | CLVS@2011-11-16 | CLVS | 0.02152 | 46.5% | 1.0014% | 3.5% |  |
| 2017-08-09 | VSI@2009-10-28 | VSI | -0.02438 | -36.5% | 0.8889% | 3.1% |  |
| 2015-08-14 | AAVL@2014-07-31 | AAVL | -0.03197 | -27.6% | 0.8832% | 3.1% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.01560 | -55.7% | -0.8692% | -3.0% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.01609 | 52.5% | 0.8446% | 2.9% |  |
| 2018-01-24 | PBYI@2012-10-19 | PBYI | -0.02742 | -28.8% | 0.7904% | 2.7% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.01522 | 50.0% | -0.7618% | -2.6% |  |
| 2018-01-09 | NKTR@2004-01-02 | NKTR | 0.04110 | 18.5% | 0.7611% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: 111% of the gross P&L (24% of the absolute contributions); top 10 names: -201%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.91% against -0.71%).
- Against the market: long side 0.31% a year (Sharpe 0.07), short side -1.05% (Sharpe -0.21; positive = its names lagged the market); long share -42%. Raw: long 8.00%, short -8.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | 0.12% | 0.05 | 0.14 |
| mid | 215% | -1.53% | -0.47 | 0.30 |
| high | -98% | 0.70% | 0.17 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.562% | -78.6% | 687 |
| SOLR@2008-07-24 |  | 0.355% | -49.6% | 155 |
| AERI@2013-10-25 | AERI | -0.258% | 36.1% | 425 |
| FSLR@2006-11-17 | FSLR | 0.255% | -35.6% | 1104 |
| PCYC@2004-01-02 | PCYC | 0.250% | -35.0% | 419 |
| TROX@2012-06-18 | TROX | 0.247% | -34.6% | 135 |
| MRTX@2013-07-15 | MRTX | 0.220% | -30.8% | 503 |
| TDSC@2004-01-02 | DDD | 0.206% | -28.8% | 808 |
| FOSL@2004-01-02 | FOSL | -0.201% | 28.2% | 316 |
| ACOR@2006-02-10 | ACOR | -0.201% | 28.2% | 151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-10-03 | ZYNE@2015-08-05 | ZYNE | -0.19916 | 12.5% | -2.4981% | 35.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.03261 | 73.9% | 2.4083% | -33.8% |  |
| 2017-09-29 | ZYNE@2015-08-05 | ZYNE | -0.20867 | -11.4% | 2.3873% | -33.5% |  |
| 2018-01-09 | NKTR@2004-01-02 | NKTR | 0.09615 | 18.5% | 1.7807% | -25.0% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.02818 | -51.9% | 1.4611% | -20.5% |  |
| 2015-11-06 | ZSPH@2014-06-18 | ZSPH | 0.03141 | 40.6% | 1.2767% | -17.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00891 | 140.1% | 1.2482% | -17.5% |  |
| 2017-03-31 | ACOR@2006-02-10 | ACOR | 0.05804 | -21.5% | -1.2476% | 17.5% |  |
| 2017-06-27 | OMER@2009-10-08 | OMER | 0.13273 | -9.4% | -1.2422% | 17.4% |  |
| 2017-06-28 | OMER@2009-10-08 | OMER | 0.12055 | -9.5% | -1.1427% | 16.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.07 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **91,751**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
