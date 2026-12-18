# r2_ea71_runup_reversal_into_release__nojr

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 3, W(2), regular reporters, no JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.08** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.10 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.06 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -93% / 36% / 122% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 0.81 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.01 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -2.92 |
| annual return, net of 5 bps | -2.49% |
| daily turnover | 21.8% |
| cost-model cost a year | 14.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / -0.56% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | 0.38 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | -0.00 | 0.38 |
| residual Sharpe after momentum and reversal | -0.10 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.45 |
| rank IC x 100 | 0.07 | 0.12 |
| IC t-stat | 0.81 | 1.41 |
| P&L t-stat, gross, unsmoothed | -0.01 | 1.09 |
| Sharpe, gross, best-net half-life | 0.08 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.25 |
| best-net half-life | 2 | 2 |
| style R² | 0.07 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.08 | **-0.10** | -0.02 | 0.30 | 0.06 |
| unsmoothed (h0) | -0.00 | -0.10 | -0.03 | 0.30 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.07 | 0.02 | -0.08 | 0.03 | -0.01 | -0.00 | -0.24 | 0.00 | -0.05 | 0.05 | 0.03 | 0.03 | 0.02 | -0.01 | 0.07 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | -0.00 | -6.28% | 6.14% | 48.8% |
| 2 | -0.53 | 0.08 | -2.49% | 2.74% | 21.8% |
| 5 | -0.72 | 0.02 | -1.96% | 1.86% | 14.8% |
| 10 | -0.82 | -0.12 | -1.95% | 1.48% | 11.8% |
| 20 | -0.60 | -0.15 | -1.12% | 0.66% | 5.2% |
| 40 | -0.63 | -0.25 | -1.13% | 0.49% | 3.9% |
| 60 | -0.68 | -0.33 | -1.21% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.12 | -0.04 | -0.04 | 0.18 | 0.01 | -0.00 | -0.02 | 0.04 | 0.10 | 0.05 | -0.02 | 0.15 | -0.03 | -0.02 | -0.07 | -0.16 | 0.00 | 0.09 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.14 | 0.63 | -0.33 | -0.63 | -1.75 | 0.63 | -0.33 |
| 2015 | -0.00 | -1.17 | -2.05 | -0.33 | -1.47 | -1.17 | -2.05 |
| 2016 | 0.30 | 0.42 | -0.33 | -1.09 | -1.97 | 0.42 | -0.33 |
| 2017 | 0.16 | 0.95 | 0.15 | 0.43 | -0.30 | 0.95 | 0.15 |
| 2018 | 0.16 | 0.21 | -0.58 | 1.71 | 0.78 | 0.21 | -0.58 |
| 2019 | -0.36 | -1.17 | -1.78 | -1.18 | -1.73 | -1.17 | -1.78 |
| 2020 | 0.17 | 0.43 | -0.10 | -0.10 | -0.86 | 0.43 | -0.10 |
| 2021 | 0.11 | 0.72 | 0.01 | 1.43 | 0.44 | 0.72 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.08

- Top 1% of name-days: -93% of the gross P&L (36% of the absolute contributions); top 10 names: 122%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.29% against 0.38%).
- Against the market: long side 0.95% a year (Sharpe 0.27), short side -0.56% (Sharpe -0.14; positive = its names lagged the market); long share 241%. Raw: long 4.55%, short -4.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.01% | -0.00 | 0.16 |
| mid | -123% | -0.47% | -0.19 | 0.16 |
| high | 225% | 0.86% | 0.33 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | -0.321% | -84.0% | 252 |
| LE@2014-04-07 | LE | 0.274% | 71.8% | 86 |
| PETX@2013-06-27 | PETX | 0.255% | 66.9% | 121 |
| NTNX@2016-09-30 | NTNX | 0.243% | 63.7% | 145 |
| SFIX@2017-11-17 | SFIX | 0.237% | 62.2% | 31 |
| VET@2013-03-12 | VET | -0.219% | -57.4% | 41 |
| PSTG@2015-10-07 | PSTG | -0.207% | -54.3% | 184 |
| FIVE@2012-07-19 | FIVE | 0.202% | 52.9% | 86 |
| FRAN@2011-07-22 | FRAN | 0.198% | 51.7% | 18 |
| GIII@2004-01-02 | GIII | -0.196% | -51.3% | 86 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-14 | PETX@2013-06-27 | PETX | -0.10351 | -23.5% | 2.4276% | 63.7% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.04147 | -54.4% | 2.2563% | 59.2% |  |
| 2015-03-13 | ANAC@2010-11-24 | ANAC | -0.13487 | 14.7% | -1.9847% | -52.0% |  |
| 2019-12-06 | YEXT@2017-04-13 | YEXT | 0.12630 | -14.1% | -1.7803% | -46.7% |  |
| 2019-12-06 | ZUMZ@2005-05-06 | ZUMZ | -0.10134 | 16.1% | -1.6282% | -42.7% |  |
| 2019-12-05 | TLYS@2012-05-04 | TLYS | 0.09274 | 16.8% | 1.5549% | 40.8% |  |
| 2019-03-13 | VRA@2010-10-21 | VRA | -0.06963 | 21.8% | -1.5196% | -39.9% |  |
| 2020-12-09 | MTSC@2004-01-02 | MTSC | 0.02906 | 51.8% | 1.5065% | 39.5% |  |
| 2016-12-08 | MW@2004-01-02 | TLRD | -0.03410 | 39.7% | -1.3528% | -35.5% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.03929 | 33.8% | -1.3279% | -34.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.00

- Top 1% of name-days: 5164% of the gross P&L (27% of the absolute contributions); top 10 names: -5218%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.38% against -0.04%).
- Against the market: long side -0.22% a year (Sharpe -0.04), short side 0.20% (Sharpe 0.03; positive = its names lagged the market); long share 1547%. Raw: long 3.52%, short -3.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 771% | -0.31% | -0.05 | 0.12 |
| mid | 1078% | -0.43% | -0.09 | 0.12 |
| high | -1749% | 0.69% | 0.16 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZAGG@2009-11-10 | ZAGG | 0.644% | -1624.3% | 36 |
| JWN@2004-01-02 | JWN | 0.531% | -1338.1% | 66 |
| NMBL@2013-12-13 | NMBL | 0.453% | -1143.0% | 20 |
| FRAN@2011-07-22 | FRAN | 0.413% | -1042.2% | 4 |
| GIII@2004-01-02 | GIII | -0.393% | 990.8% | 20 |
| DLTR@2004-01-02 | DLTR | 0.367% | -924.5% | 57 |
| DDS@2004-01-02 | DDS | 0.358% | -902.5% | 72 |
| LOCO@2014-07-25 | LOCO | 0.323% | -814.6% | 55 |
| FD@2004-01-02 | M | -0.316% | 797.8% | 65 |
| SLW@2005-07-06 | WPM | -0.310% | 782.3% | 69 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.09886 | -54.4% | 5.3791% | -1357.7% |  |
| 2019-08-22 | JWN@2004-01-02 | JWN | 0.32308 | 15.9% | 5.1249% | -1293.5% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.09213 | 46.3% | 4.2638% | -1076.2% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.07587 | 50.9% | -3.8608% | 974.5% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.10369 | 33.8% | -3.5049% | 884.6% |  |
| 2018-11-28 | CHS@2004-01-02 | CHS | -0.08546 | -34.6% | 2.9537% | -745.5% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.07258 | 40.0% | -2.9021% | 732.5% |  |
| 2017-11-10 | IMMU@2004-01-02 | IMMU | 0.15190 | 18.8% | 2.8518% | -719.8% |  |
| 2020-03-13 | AAVL@2014-07-31 | ADVM | 0.09629 | 29.4% | 2.8356% | -715.7% |  |
| 2016-12-06 | FRAN@2011-07-22 | FRAN | 0.09301 | 28.8% | 2.6754% | -675.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.12 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **68,574**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
