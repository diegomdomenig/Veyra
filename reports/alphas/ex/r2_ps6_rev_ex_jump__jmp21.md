# r2_ps6_rev_ex_jump__jmp21

Heavy-volume jumps of the last 21 days carried with linear decay, + z (drift over weeks, as after news), neutral elsewhere.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.12** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.14 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.10 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -127% / 15% / 101% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.66 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.06% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | 0.07 |
| residual Sharpe after momentum and reversal | -0.14 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.14 |
| rank IC x 100 | -0.05 | -0.03 |
| IC t-stat | -0.66 | -0.37 |
| P&L t-stat, gross, unsmoothed | -0.19 | 0.23 |
| Sharpe, gross, best-net half-life | 0.12 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.12 | **-0.14** | 0.33 | -0.04 | 0.51 |
| unsmoothed (h0) | -0.06 | 0.22 | 0.13 | -0.40 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.20 | 0.10 | 0.01 | 0.01 | -0.08 | 0.67 | 0.03 | 0.20 | 0.23 | -0.22 | -0.28 | -0.22 | -0.14 | 0.16 | 0.53 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | -0.06 | -3.45% | 2.98% | 23.7% |
| 2 | -1.08 | -0.35 | -3.26% | 1.96% | 15.6% |
| 5 | -1.12 | -0.47 | -2.89% | 1.43% | 11.3% |
| 10 | -1.03 | -0.47 | -2.30% | 1.02% | 8.1% |
| 20 | -0.72 | -0.26 | -1.49% | 0.71% | 5.6% |
| 40 | -0.37 | 0.01 | -0.75% | 0.52% | 4.1% |
| 60 | -0.22 | 0.12 | -0.46% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.04 | -0.06 | -0.05 | -0.06 | -0.06 | -0.05 | -0.04 | 0.02 | 0.01 | 0.00 | -0.00 | 0.01 | -0.01 | -0.00 | -0.01 | 0.02 | 0.03 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.61 | -0.59 | -0.99 | -2.19 | -3.55 | -0.59 | -0.99 |
| 2013 | 0.31 | 1.54 | 1.08 | 3.37 | 1.93 | 1.54 | 1.08 |
| 2014 | -0.01 | 0.23 | -0.14 | 0.69 | -0.31 | 0.23 | -0.14 |
| 2015 | 0.26 | 0.57 | 0.26 | 1.25 | 0.14 | 0.57 | 0.26 |
| 2016 | -0.09 | -1.20 | -1.57 | 0.64 | -0.42 | -1.20 | -1.57 |
| 2017 | 0.16 | 0.77 | 0.41 | 0.56 | -0.74 | 0.77 | 0.41 |
| 2018 | -0.01 | 1.04 | 0.70 | -0.64 | -1.83 | 1.04 | 0.70 |
| 2019 | -0.07 | -1.04 | -1.38 | -0.09 | -1.14 | -1.04 | -1.38 |
| 2020 | -0.28 | -0.95 | -1.23 | -0.55 | -1.10 | -0.95 | -1.23 |
| 2021 | -0.12 | 1.18 | 0.90 | -1.69 | -2.40 | 1.18 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.12

- Top 1% of name-days: -127% of the gross P&L (15% of the absolute contributions); top 10 names: 101%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.21% against 0.25%).
- Against the market: long side 0.22% a year (Sharpe 0.14), short side 0.06% (Sharpe 0.05; positive = its names lagged the market); long share 78%. Raw: long 8.04%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 145% | 0.36% | 0.41 | 0.33 |
| mid | 24% | 0.06% | 0.06 | 0.35 |
| high | -69% | -0.17% | -0.16 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.111% | 44.5% | 2235 |
| IRTC@2016-10-20 | IRTC | 0.053% | 21.3% | 1038 |
| PRTA@2012-12-21 | PRTA | 0.050% | 20.0% | 1729 |
| MSTR@2004-01-02 | MSTR | 0.049% | 19.8% | 2517 |
| IPOC@2020-06-12 | CLOV | -0.047% | -19.0% | 123 |
| PBYI@2012-10-19 | PBYI | -0.040% | -16.2% | 1968 |
| NVDA@2004-01-02 | NVDA | 0.038% | 15.4% | 2517 |
| FTCH@2018-09-21 | FTCH | 0.038% | 15.3% | 534 |
| SOLR@2008-07-24 |  | 0.037% | 15.0% | 471 |
| CCw@2015-06-19 | CC | -0.037% | -14.9% | 1382 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00183 | 295.4% | -0.5419% | -21.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00433 | 103.9% | 0.4496% | 18.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00167 | 170.8% | -0.2851% | -11.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00190 | 134.8% | 0.2564% | 10.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00219 | -92.8% | 0.2027% | 8.1% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00169 | 119.6% | -0.2017% | -8.1% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00284 | -60.0% | -0.1701% | -6.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00172 | 92.7% | 0.1595% | 6.4% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00297 | 52.7% | 0.1563% | 6.3% |  |
| 2021-03-08 | GME@2004-01-02 | GME | 0.00377 | 41.2% | 0.1553% | 6.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: -352% of the gross P&L (15% of the absolute contributions); top 10 names: -62%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.57% against -0.22%).
- Against the market: long side -1.00% a year (Sharpe -0.32), short side 0.76% (Sharpe 0.28; positive = its names lagged the market); long share 423%. Raw: long 6.86%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -73% | 0.16% | 0.08 | 0.33 |
| mid | -139% | 0.31% | 0.15 | 0.35 |
| high | 312% | -0.69% | -0.38 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.180% | -81.7% | 667 |
| WVE@2015-11-11 | WVE | 0.157% | -71.1% | 168 |
| RETA@2016-05-26 | RETA | 0.144% | -65.6% | 208 |
| HRTX@2014-01-23 | HRTX | -0.115% | 52.4% | 349 |
| MNTA@2004-06-22 | MNTA | -0.111% | 50.6% | 514 |
| TLRY@2018-07-19 | TLRY | -0.108% | 49.3% | 230 |
| ARCT@2017-11-16 | ARCT | -0.105% | 47.5% | 73 |
| IMMU@2004-01-02 | IMMU | -0.101% | 45.9% | 275 |
| BLDP@2004-01-02 | BLDP | 0.100% | -45.4% | 108 |
| OSTK@2004-01-02 | OSTK | 0.098% | -44.4% | 563 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00964 | 134.8% | 1.2998% | -59.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.01078 | 92.7% | 0.9994% | -45.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00449 | 193.5% | 0.8679% | -39.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01348 | 57.0% | 0.7682% | -34.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00784 | 96.0% | -0.7523% | 34.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00752 | 99.8% | -0.7500% | 34.1% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.01114 | 65.4% | 0.7288% | -33.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00796 | -87.3% | 0.6951% | -31.6% | yes |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00866 | -72.0% | 0.6234% | -28.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00824 | 74.6% | -0.6148% | 27.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.02 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **2,410**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
