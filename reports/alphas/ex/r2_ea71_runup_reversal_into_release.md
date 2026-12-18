# r2_ea71_runup_reversal_into_release

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 3, W(2), regular reporters, weighted by 0.5 + the percentile rank of JR (earnings-day moves over ordinary days); ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.13 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.03 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -181% / 37% / 169% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.05 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -2.92 |
| annual return, net of 5 bps | -2.67% |
| daily turnover | 21.9% |
| cost-model cost a year | 14.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / -0.69% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.35 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.02 | 0.35 |
| residual Sharpe after momentum and reversal | -0.13 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.42 |
| rank IC x 100 | 0.05 | 0.17 |
| IC t-stat | 0.61 | 1.95 |
| P&L t-stat, gross, unsmoothed | 0.05 | 1.02 |
| Sharpe, gross, best-net half-life | 0.04 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.27 |
| best-net half-life | 2 | 2 |
| style R² | 0.06 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.04 | **-0.13** | -0.02 | 0.29 | 0.05 |
| unsmoothed (h0) | 0.02 | -0.07 | -0.03 | 0.29 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.06 | 0.01 | -0.08 | 0.04 | 0.00 | -0.01 | -0.23 | 0.00 | -0.06 | 0.04 | 0.03 | 0.04 | 0.02 | -0.00 | 0.06 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.02 | -6.09% | 6.14% | 48.7% |
| 2 | -0.56 | 0.04 | -2.67% | 2.75% | 21.9% |
| 5 | -0.75 | -0.01 | -2.04% | 1.87% | 14.9% |
| 10 | -0.88 | -0.18 | -2.08% | 1.49% | 11.8% |
| 20 | -0.63 | -0.17 | -1.17% | 0.66% | 5.2% |
| 40 | -0.65 | -0.27 | -1.15% | 0.49% | 3.9% |
| 60 | -0.69 | -0.33 | -1.22% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | -0.04 | -0.04 | 0.17 | -0.01 | -0.01 | -0.01 | 0.07 | 0.06 | 0.03 | -0.01 | 0.13 | -0.00 | -0.01 | -0.11 | -0.16 | -0.03 | 0.09 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.03 | 0.63 | -0.36 | -0.45 | -1.58 | 0.63 | -0.36 |
| 2015 | 0.01 | -1.20 | -2.06 | -0.19 | -1.32 | -1.20 | -2.06 |
| 2016 | 0.26 | 0.45 | -0.28 | -0.86 | -1.69 | 0.45 | -0.28 |
| 2017 | 0.08 | 0.74 | -0.06 | 0.30 | -0.42 | 0.74 | -0.06 |
| 2018 | 0.20 | 0.14 | -0.63 | 1.44 | 0.51 | 0.14 | -0.63 |
| 2019 | -0.45 | -1.35 | -1.94 | -1.28 | -1.80 | -1.35 | -1.94 |
| 2020 | 0.14 | 0.39 | -0.13 | 0.12 | -0.63 | 0.39 | -0.13 |
| 2021 | 0.12 | 0.94 | 0.23 | 1.64 | 0.67 | 0.94 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.04

- Top 1% of name-days: -181% of the gross P&L (37% of the absolute contributions); top 10 names: 169%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.13% against 0.21%).
- Against the market: long side 0.90% a year (Sharpe 0.25), short side -0.69% (Sharpe -0.18; positive = its names lagged the market); long share 422%. Raw: long 4.50%, short -4.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.04% | -0.01 | 0.16 |
| mid | -233% | -0.50% | -0.20 | 0.16 |
| high | 349% | 0.75% | 0.28 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | -0.311% | -145.1% | 252 |
| PETX@2013-06-27 | PETX | 0.256% | 119.3% | 121 |
| PSTG@2015-10-07 | PSTG | -0.247% | -115.3% | 184 |
| SFIX@2017-11-17 | SFIX | 0.233% | 109.0% | 31 |
| LE@2014-04-07 | LE | 0.221% | 103.0% | 86 |
| PANW@2012-07-20 | PANW | 0.221% | 103.0% | 251 |
| YEXT@2017-04-13 | YEXT | -0.207% | -96.7% | 82 |
| FLXN@2014-02-12 | FLXN | -0.206% | -96.2% | 108 |
| FRAN@2011-07-22 | FRAN | 0.202% | 94.5% | 18 |
| DOCU@2018-04-27 | DOCU | 0.199% | 92.9% | 51 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-14 | PETX@2013-06-27 | PETX | -0.10412 | -23.5% | 2.4420% | 114.2% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.04397 | -54.4% | 2.3922% | 111.9% |  |
| 2019-12-06 | YEXT@2017-04-13 | YEXT | 0.14306 | -14.1% | -2.0167% | -94.3% |  |
| 2015-03-13 | ANAC@2010-11-24 | ANAC | -0.12920 | 14.7% | -1.9013% | -88.9% |  |
| 2019-05-22 | PSTG@2015-10-07 | PSTG | 0.06403 | -24.8% | -1.5852% | -74.1% |  |
| 2019-03-13 | VRA@2010-10-21 | VRA | -0.07032 | 21.8% | -1.5347% | -71.8% |  |
| 2020-12-09 | MTSC@2004-01-02 | MTSC | 0.02733 | 51.8% | 1.4166% | 66.2% |  |
| 2019-12-06 | ZUMZ@2005-05-06 | ZUMZ | -0.08613 | 16.1% | -1.3838% | -64.7% |  |
| 2016-12-08 | MW@2004-01-02 | TLRD | -0.03409 | 39.7% | -1.3523% | -63.2% |  |
| 2019-12-05 | TLYS@2012-05-04 | TLYS | 0.07989 | 16.8% | 1.3395% | 62.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: -1270% of the gross P&L (27% of the absolute contributions); top 10 names: 1572%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.51% against 0.15%).
- Against the market: long side 0.08% a year (Sharpe 0.01), short side 0.09% (Sharpe 0.01; positive = its names lagged the market); long share 48%. Raw: long 3.82%, short -3.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -277% | -0.40% | -0.07 | 0.12 |
| mid | -285% | -0.42% | -0.09 | 0.12 |
| high | 661% | 0.97% | 0.23 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZAGG@2009-11-10 | ZAGG | 0.658% | 450.4% | 36 |
| JWN@2004-01-02 | JWN | 0.603% | 412.5% | 66 |
| NMBL@2013-12-13 | NMBL | 0.468% | 320.2% | 20 |
| FRAN@2011-07-22 | FRAN | 0.450% | 307.8% | 4 |
| DLTR@2004-01-02 | DLTR | 0.392% | 268.0% | 57 |
| LOCO@2014-07-25 | LOCO | 0.367% | 251.2% | 55 |
| GIII@2004-01-02 | GIII | -0.357% | -244.2% | 20 |
| DOMO@2018-06-29 | DOMO | 0.307% | 210.2% | 11 |
| VRA@2010-10-21 | VRA | -0.303% | -207.5% | 13 |
| SLW@2005-07-06 | WPM | -0.288% | -197.0% | 69 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.09993 | -54.4% | 5.4370% | 372.5% |  |
| 2019-08-22 | JWN@2004-01-02 | JWN | 0.33523 | 15.9% | 5.3177% | 364.3% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.09944 | 46.3% | 4.6020% | 315.3% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.07804 | 50.9% | -3.9712% | -272.1% |  |
| 2016-12-06 | FRAN@2011-07-22 | FRAN | 0.11236 | 28.8% | 3.2321% | 221.4% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.09138 | 33.8% | -3.0887% | -211.6% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.07289 | 40.0% | -2.9146% | -199.7% |  |
| 2018-11-28 | CHS@2004-01-02 | CHS | -0.08398 | -34.6% | 2.9027% | 198.9% |  |
| 2019-03-08 | LOCO@2014-07-25 | LOCO | -0.16426 | -17.1% | 2.8049% | 192.2% |  |
| 2018-12-06 | METH@2004-01-09 | MEI | -0.13771 | -19.8% | 2.7286% | 186.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.01 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **68,364**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
