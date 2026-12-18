# r2_fc22_profit_crossing__r13_dn_h20

Down-crossings after a short run: net_income_q < 0 at the release after 1-3 consecutive profits (not 4 or more), score -min(|net_income_q| / assets[1] / 0.01, 1), held 20 sessions; up-events and other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.25 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.17 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -471% / 19% / -132% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.18 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0043 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.25% / 0.63% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 38% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.14 | 0.06 |
| residual Sharpe after momentum and reversal | 0.25 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.15 |
| rank IC x 100 | -0.38 | -0.04 |
| IC t-stat | -1.18 | -0.16 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.19 |
| Sharpe, gross, best-net half-life | 0.22 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **0.25** | 0.04 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.14 | 0.11 | 0.03 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | 0.04 | 0.04 | -0.06 | -0.05 | 0.09 | 0.09 | 0.12 | 0.02 | -0.05 | -0.15 | -0.05 | -0.20 | 0.00 | 0.07 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.14 | -0.83% | 0.98% | 7.8% |
| 2 | -0.44 | 0.07 | -0.77% | 0.79% | 6.3% |
| 5 | -0.43 | 0.06 | -0.78% | 0.75% | 6.0% |
| 10 | -0.66 | -0.19 | -1.30% | 0.76% | 6.0% |
| 20 | -0.55 | -0.13 | -1.21% | 0.69% | 5.4% |
| 40 | -0.17 | 0.18 | -0.30% | 0.36% | 2.8% |
| 60 | -0.12 | 0.22 | -0.20% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.35 | -0.37 | -0.30 | -0.30 | -0.33 | -0.34 | -0.10 | -0.04 | 0.30 | 0.39 | 0.31 | 0.38 | 0.38 | 0.27 | 0.15 | 0.02 | -0.15 | -0.27 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.58 | 0.11 | -0.26 | -0.03 | -0.82 | 0.11 | -0.26 |
| 2013 | 0.17 | -0.78 | -1.20 | -0.31 | -1.12 | -0.78 | -1.20 |
| 2014 | -1.15 | -1.58 | -1.93 | -0.91 | -1.59 | -1.58 | -1.93 |
| 2015 | -0.49 | 0.06 | -0.29 | 1.80 | 1.07 | 0.06 | -0.29 |
| 2016 | 0.51 | 1.09 | 0.72 | -1.05 | -1.77 | 1.09 | 0.72 |
| 2017 | -0.12 | 0.19 | -0.16 | 1.14 | 0.33 | 0.19 | -0.16 |
| 2018 | 1.77 | 1.25 | 0.89 | -0.22 | -1.01 | 1.25 | 0.89 |
| 2019 | -0.48 | 0.44 | 0.09 | 1.28 | 0.53 | 0.44 | 0.09 |
| 2020 | -1.05 | -0.47 | -0.74 | 0.20 | -0.14 | -0.47 | -0.74 |
| 2021 | -1.62 | 2.04 | 1.70 | -0.29 | -0.81 | 2.04 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: -471% of the gross P&L (19% of the absolute contributions); top 10 names: -132%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.28% against 0.38%).
- Against the market: long side -0.25% a year (Sharpe -0.17), short side 0.63% (Sharpe 0.30; positive = its names lagged the market); long share -67%. Raw: long 7.62%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.27% | 0.24 | 0.40 |
| mid | 169% | 0.65% | 0.59 | 0.34 |
| high | -141% | -0.54% | -0.66 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCw@2015-06-19 | CC | -0.105% | -27.3% | 1362 |
| CD@2004-01-02 | CAR | -0.100% | -26.1% | 2517 |
| ROKU@2017-09-28 | ROKU | -0.091% | -23.8% | 796 |
| ANAC@2010-11-24 |  | -0.076% | -19.9% | 548 |
| LGF@2004-01-02 | LGF.A | -0.072% | -18.7% | 2496 |
| DPII@2004-01-02 | INFI | 0.070% | 18.1% | 962 |
| RDN@2004-01-02 | RDN | -0.067% | -17.6% | 2238 |
| BCEI@2011-12-15 |  | -0.064% | -16.7% | 1548 |
| ZU@2013-11-15 |  | 0.061% | 15.9% | 249 |
| DWRE@2012-03-15 |  | -0.061% | -15.9% | 861 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00658 | 68.6% | -0.4515% | -11.8% |  |
| 2015-02-12 | ZU@2013-11-15 | ZU | -0.01327 | -27.0% | 0.3582% | 9.3% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00537 | 65.4% | -0.3515% | -9.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00395 | 83.0% | -0.3274% | -8.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00107 | 295.4% | 0.3172% | 8.3% |  |
| 2015-08-17 | ZU@2013-11-15 | ZU | -0.00572 | 49.1% | -0.2808% | -7.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00213 | 120.1% | -0.2564% | -6.7% |  |
| 2019-01-07 | ROKU@2017-09-28 | ROKU | -0.01021 | 25.1% | -0.2559% | -6.7% |  |
| 2019-06-17 | BID@2004-01-02 | BID | -0.00426 | 58.6% | -0.2497% | -6.5% |  |
| 2012-08-01 | SREV@2011-03-25 | SREV | -0.00832 | -29.3% | 0.2433% | 6.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: -551% of the gross P&L (36% of the absolute contributions); top 10 names: 163%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.30% against 0.25%).
- Against the market: long side -0.09% a year (Sharpe -0.06), short side 0.34% (Sharpe 0.15; positive = its names lagged the market); long share -38%. Raw: long 1.81%, short -1.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.02% | -0.02 | 0.15 |
| mid | 54% | 0.13% | 0.11 | 0.13 |
| high | 55% | 0.14% | 0.15 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.135% | 54.9% | 944 |
| DVN@2004-01-02 | DVN | 0.104% | 42.5% | 944 |
| NBL@2004-01-02 | NBL | 0.091% | 37.0% | 837 |
| TEN@2004-01-02 | TEN | 0.089% | 36.4% | 830 |
| MXWL@2004-01-02 | MXWL | -0.082% | -33.4% | 329 |
| DSW@2005-06-29 | DBI | -0.075% | -30.5% | 790 |
| CRC@2014-12-01 | CRC | 0.071% | 28.8% | 360 |
| CD@2004-01-02 | CAR | -0.070% | -28.6% | 944 |
| UCTT@2004-03-25 | UCTT | 0.069% | 28.3% | 443 |
| RTRX@2014-01-10 | TVTX | 0.068% | 27.7% | 619 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00879 | 85.2% | -0.7490% | -30.5% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00874 | 70.5% | -0.6156% | -25.1% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00863 | 65.2% | -0.5623% | -22.9% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00871 | 60.8% | -0.5296% | -21.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00724 | 68.6% | -0.4967% | -20.2% |  |
| 2020-03-24 | ERI@2014-09-22 | ERI | -0.01048 | 44.2% | -0.4625% | -18.8% |  |
| 2020-03-26 | ACHC@2011-11-01 | ACHC | -0.01353 | 31.0% | -0.4189% | -17.1% |  |
| 2020-03-17 | PCR@2004-01-02 | TPC | -0.00884 | -45.4% | 0.4014% | 16.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00243 | 146.0% | 0.3547% | 14.5% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.00877 | 38.8% | -0.3398% | -13.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.47 | -0.10 | -0.61 |

## Trials

Trials in this window, every evaluation counted: **69,638**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
