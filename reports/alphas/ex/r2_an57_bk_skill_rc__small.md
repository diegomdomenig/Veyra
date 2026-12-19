# r2_an57_bk_skill_rc__small

As main, ranks 1,001-2,000 only (market cap at t-1).

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.33 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.40 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 35% / 34% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 1.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.64 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 9.4% |
| cost-model cost a year | 6.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.25% / -0.46% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.38 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.20 | 0.21 |
| residual Sharpe after momentum and reversal | 0.33 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.44 |
| rank IC x 100 | 0.09 | 0.11 |
| IC t-stat | 1.72 | 2.24 |
| P&L t-stat, gross, unsmoothed | 0.64 | 0.67 |
| Sharpe, gross, best-net half-life | 0.36 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.12 |
| best-net half-life | 5 | 5 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.36 | **0.33** | 0.15 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.20 | 0.19 | 0.14 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.03 | 0.02 | -0.00 | 0.03 | -0.08 | 0.12 | -0.03 | 0.03 | 0.03 | -0.06 | -0.09 | -0.03 | -0.04 | 0.01 | 0.04 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.20 | -1.52% | 2.43% | 19.3% |
| 2 | -0.04 | 0.29 | -0.21% | 1.53% | 12.1% |
| 5 | 0.07 | 0.36 | 0.35% | 1.18% | 9.4% |
| 10 | 0.06 | 0.32 | 0.27% | 0.94% | 7.4% |
| 20 | -0.03 | 0.22 | -0.12% | 0.73% | 5.8% |
| 40 | -0.17 | 0.07 | -0.60% | 0.58% | 4.6% |
| 60 | -0.28 | -0.04 | -0.92% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.12 | 0.12 | 0.13 | 0.11 | 0.11 | 0.11 | 0.12 | 0.13 | 0.12 | 0.10 | 0.14 | 0.16 | 0.12 | 0.11 | 0.08 | 0.10 | 0.08 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.33 | 0.06 | 0.33 | -0.18 | 0.33 | 0.06 |
| 2013 | 0.19 | 0.84 | 0.49 | 1.21 | 0.63 | 0.84 | 0.49 |
| 2014 | -0.15 | 0.78 | 0.46 | 0.89 | 0.37 | 0.78 | 0.46 |
| 2015 | -0.03 | 0.49 | 0.17 | 1.18 | 0.67 | 0.49 | 0.17 |
| 2016 | 0.40 | 0.45 | 0.12 | 0.30 | -0.28 | 0.45 | 0.12 |
| 2017 | 0.03 | -0.44 | -0.76 | -0.32 | -0.84 | -0.44 | -0.76 |
| 2018 | -0.05 | -0.21 | -0.49 | -1.48 | -1.95 | -0.21 | -0.49 |
| 2019 | 0.20 | 1.33 | 1.09 | 0.79 | 0.42 | 1.33 | 1.09 |
| 2020 | -0.06 | -0.62 | -0.87 | -0.66 | -1.04 | -0.62 | -0.87 |
| 2021 | 0.24 | 0.76 | 0.50 | 0.26 | -0.17 | 0.76 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.36

- Top 1% of name-days: 18% of the gross P&L (35% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.87% against 1.79%).
- Against the market: long side 2.25% a year (Sharpe 0.50), short side -0.46% (Sharpe -0.10; positive = its names lagged the market); long share 126%. Raw: long 10.12%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 1.69% | 0.53 | 0.44 |
| mid | -7% | -0.12% | -0.03 | 0.47 |
| high | 12% | 0.22% | 0.09 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOLD@2007-05-31 | FOLD | 0.379% | 21.2% | 1565 |
| BOLD@2016-07-20 |  | 0.246% | 13.8% | 373 |
| SGMS@2004-01-02 | SGMS | -0.232% | -13.0% | 2323 |
| ENPH@2012-03-30 | ENPH | -0.225% | -12.6% | 869 |
| CLB@2004-01-02 | CLB | 0.216% | 12.1% | 769 |
| XEC@2004-01-02 |  | 0.213% | 12.0% | 423 |
| LEAP@2005-06-29 |  | 0.203% | 11.4% | 564 |
| GEOY@2006-09-14 |  | -0.199% | -11.1% | 283 |
| ATRA@2014-10-16 | ATRA | 0.195% | 10.9% | 1333 |
| HGSI@2004-01-02 |  | -0.185% | -10.3% | 134 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02209 | 97.6% | -2.1566% | -12.1% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.03861 | -53.5% | 2.0666% | 11.6% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.03649 | 54.5% | -1.9873% | -11.1% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.02710 | 62.4% | 1.6901% | 9.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.01508 | 106.0% | 1.5981% | 9.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.01779 | 85.8% | -1.5265% | -8.6% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.02209 | 65.0% | -1.4347% | -8.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.01275 | 112.4% | 1.4328% | 8.0% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.01955 | 68.7% | 1.3429% | 7.5% |  |
| 2019-07-31 | ENPH@2012-03-30 | ENPH | -0.03474 | 30.0% | -1.0431% | -5.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: -70% of the gross P&L (14% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.32% against 1.16%).
- Against the market: long side 2.94% a year (Sharpe 0.58), short side -1.78% (Sharpe -0.33; positive = its names lagged the market); long share 254%. Raw: long 10.82%, short -9.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 113% | 1.30% | 0.34 | 0.44 |
| mid | -74% | -0.85% | -0.21 | 0.47 |
| high | 61% | 0.70% | 0.25 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOLD@2007-05-31 | FOLD | 0.474% | 41.1% | 299 |
| BOLD@2016-07-20 |  | 0.295% | 25.5% | 152 |
| MYGN@2004-01-02 | MYGN | -0.273% | -23.6% | 588 |
| EPZM@2013-05-31 | EPZM | 0.266% | 23.1% | 336 |
| GEOY@2006-09-14 | GEOY | -0.250% | -21.6% | 152 |
| ACIA@2016-05-13 | ACIA | 0.247% | 21.4% | 355 |
| ANF@2004-01-02 | ANF | 0.247% | 21.4% | 776 |
| TGI@2004-01-02 | TGI | 0.246% | 21.3% | 410 |
| ICPT@2012-10-11 | ICPT | -0.245% | -21.2% | 456 |
| SGMS@2004-01-02 | SGMS | -0.244% | -21.1% | 372 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.04925 | -53.5% | 2.6363% | 22.8% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.04576 | 54.5% | -2.4920% | -21.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.02052 | 106.0% | 2.1743% | 18.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.01498 | 130.4% | -1.9536% | -16.9% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.03022 | -54.2% | 1.6371% | 14.2% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.02340 | 68.7% | 1.6069% | 13.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.01864 | 85.8% | -1.5994% | -13.9% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.02366 | 62.4% | 1.4753% | 12.8% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | 0.03719 | -36.0% | -1.3381% | -11.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.01152 | 112.4% | 1.2948% | 11.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.03 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **93,613**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
