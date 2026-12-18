# r2_pa7_resid_on_id_split__on_s

The overnight leg alone (follow, 5 full sessions), only in the least liquid third (gated).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.22** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.22 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.07 / -0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -78% / 15% / 73% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.03 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.83 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.33 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -2.21 |
| annual return, net of 5 bps | -1.22% |
| daily turnover | 7.4% |
| cost-model cost a year | 3.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / 0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.24 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.26 | -0.14 |
| residual Sharpe after momentum and reversal | 0.22 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.09 |
| rank IC x 100 | -0.00 | -0.01 |
| IC t-stat | -0.03 | -0.17 |
| P&L t-stat, gross, unsmoothed | -0.83 | -0.44 |
| Sharpe, gross, best-net half-life | -0.02 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.55 |
| best-net half-life | 40 | 40 |
| style R² | 0.13 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.22 | **0.22** | 0.05 | -0.03 | 0.02 |
| unsmoothed (h0) | -0.26 | -0.17 | 0.00 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.10 | -0.03 | -0.03 | 0.05 | 0.27 | -0.08 | 0.09 | 0.17 | -0.03 | -0.07 | -0.05 | -0.07 | 0.10 | 0.13 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.10 | -0.26 | -7.45% | 6.72% | 53.4% |
| 2 | -2.14 | 0.08 | -3.91% | 3.82% | 30.3% |
| 5 | -1.33 | 0.22 | -2.50% | 2.66% | 21.1% |
| 10 | -0.93 | 0.20 | -1.78% | 1.92% | 15.2% |
| 20 | -0.69 | 0.13 | -1.33% | 1.34% | 10.6% |
| 40 | -0.64 | -0.02 | -1.22% | 0.93% | 7.4% |
| 60 | -0.70 | -0.17 | -1.34% | 0.76% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.05 | 0.04 | 0.04 | 0.08 | 0.03 | 0.01 | -0.01 | 0.01 | 0.03 | -0.04 | -0.00 | -0.05 | 0.05 | 0.02 | 0.04 | 0.06 | 0.07 | 0.05 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | -0.28 | -2.18 | -2.59 | -6.88 | 0.90 | 0.17 |
| 2013 | 0.02 | 0.65 | -1.27 | 0.22 | -4.60 | -0.21 | -0.95 |
| 2014 | -0.12 | -0.93 | -3.08 | -0.34 | -4.97 | -1.09 | -1.85 |
| 2015 | -0.17 | -0.63 | -2.23 | -1.39 | -5.22 | -1.12 | -1.82 |
| 2016 | 0.26 | 0.22 | -1.41 | 1.32 | -2.70 | -0.79 | -1.45 |
| 2017 | 0.16 | 2.53 | 0.92 | 2.00 | -2.18 | 1.33 | 0.69 |
| 2018 | 0.09 | -0.75 | -2.40 | -0.55 | -4.60 | -1.27 | -1.96 |
| 2019 | -0.10 | 0.12 | -1.31 | -1.71 | -5.18 | -0.88 | -1.57 |
| 2020 | 0.08 | 0.03 | -1.01 | -0.36 | -2.94 | 0.60 | 0.19 |
| 2021 | 0.09 | 1.04 | -0.57 | 1.05 | -3.55 | 1.40 | 0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.22

- Top 1% of name-days: -78% of the gross P&L (15% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.13% against 0.41%).
- Against the market: long side 0.29% a year (Sharpe 0.12), short side 0.11% (Sharpe 0.04; positive = its names lagged the market); long share 73%. Raw: long 8.18%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 119% | 0.49% | 0.26 | 0.98 |
| mid | -18% | -0.07% | -0.28 | 0.02 |
| high | -1% | -0.00% | -0.21 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.122% | 29.7% | 1259 |
| LXU@2004-01-02 | LXU | -0.080% | -19.4% | 1592 |
| ZGNX@2010-11-23 | ZGNX | 0.077% | 18.6% | 1453 |
| MHO@2004-01-02 | MHO | -0.065% | -15.8% | 2517 |
| DERM@2014-10-03 |  | 0.064% | 15.5% | 711 |
| TALO@2018-05-10 | TALO | 0.063% | 15.4% | 545 |
| YELL@2004-01-02 | YRCW | -0.062% | -15.1% | 1303 |
| LE@2014-04-07 | LE | 0.062% | 15.1% | 1658 |
| XONE@2013-02-07 |  | 0.060% | 14.6% | 1056 |
| PTLA@2013-05-22 |  | 0.059% | 14.4% | 927 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00473 | 193.5% | 0.9154% | 22.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00396 | 172.2% | 0.6819% | 16.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00352 | 130.0% | 0.4578% | 11.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00185 | 230.9% | 0.4263% | 10.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00470 | -75.9% | -0.3567% | -8.7% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00423 | -82.8% | -0.3501% | -8.5% | yes |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00312 | 106.0% | 0.3308% | 8.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00221 | 146.0% | 0.3226% | 7.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00381 | 84.4% | 0.3215% | 7.8% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00365 | -81.4% | -0.2974% | -7.2% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.26

- Top 1% of name-days: 149% of the gross P&L (11% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -0.58% against -0.48%).
- Against the market: long side -0.29% a year (Sharpe -0.11), short side -0.19% (Sharpe -0.08; positive = its names lagged the market); long share 60%. Raw: long 7.59%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | -0.45% | -0.25 | 1.00 |
| mid | 7% | -0.03% | -0.18 | 0.00 |
| high | -0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.081% | -16.8% | 1006 |
| XONE@2013-02-07 |  | 0.067% | -13.9% | 951 |
| MHO@2004-01-02 | MHO | -0.062% | 12.9% | 2395 |
| MGNX@2013-10-10 | MGNX | 0.060% | -12.5% | 1363 |
| RAVN@2004-01-02 | RAVN | -0.060% | 12.5% | 2390 |
| MXWL@2004-01-02 | MXWL | 0.060% | -12.5% | 893 |
| CTMX@2015-10-08 | CTMX | 0.057% | -11.9% | 902 |
| GFF@2004-01-02 | GFF | -0.057% | 11.8% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.055% | 11.4% | 275 |
| HEES@2006-01-31 | HEES | 0.055% | -11.4% | 2318 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00255 | 230.9% | 0.5898% | -12.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00244 | 193.5% | 0.4714% | -9.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00261 | 130.4% | -0.3401% | 7.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00269 | 95.1% | -0.2553% | 5.3% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00378 | 66.2% | 0.2502% | -5.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00197 | 121.7% | -0.2391% | 5.0% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00281 | -81.4% | -0.2287% | 4.8% | yes |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.00435 | -50.7% | -0.2204% | 4.6% |  |
| 2016-06-07 | LDRH@2013-10-09 | LDRH | 0.00345 | 63.8% | 0.2203% | -4.6% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | 0.00332 | 65.2% | 0.2161% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.01 | nan |

## Trials

Trials in this window, every evaluation counted: **20,876**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
