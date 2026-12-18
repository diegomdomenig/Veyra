# r2_ea71_runup_reversal_into_release__1530

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 3 ending at 15:30 of t (the partial day t and t-2, t-1), W(2), regular reporters, JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.36** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.24 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.41 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 32% / 65% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 0.70 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.40 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -2.22 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 20.0% |
| cost-model cost a year | 12.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.99% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 32% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.38 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | -0.13 | -0.03 |
| residual Sharpe after momentum and reversal | 0.24 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.42 |
| rank IC x 100 | 0.07 | 0.15 |
| IC t-stat | 0.70 | 1.49 |
| P&L t-stat, gross, unsmoothed | -0.40 | -0.08 |
| Sharpe, gross, best-net half-life | 0.36 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.18 |
| best-net half-life | 2 | 2 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.36 | **0.24** | -0.04 | 0.23 | 0.04 |
| unsmoothed (h0) | -0.13 | -0.19 | -0.06 | 0.17 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.05 | -0.01 | -0.03 | 0.02 | -0.01 | -0.02 | -0.18 | 0.01 | -0.05 | 0.05 | 0.04 | -0.00 | 0.04 | -0.01 | 0.04 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | -0.13 | -6.26% | 5.24% | 41.6% |
| 2 | -0.19 | 0.36 | -0.90% | 2.51% | 20.0% |
| 5 | -0.40 | 0.32 | -1.07% | 1.79% | 14.2% |
| 10 | -0.48 | 0.24 | -1.19% | 1.62% | 12.9% |
| 20 | -0.69 | -0.25 | -1.39% | 0.70% | 5.6% |
| 40 | -0.82 | -0.47 | -1.51% | 0.45% | 3.6% |
| 60 | -0.89 | -0.56 | -1.63% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.24 | 0.08 | 0.04 | 0.07 | 0.04 | -0.05 | 0.00 | 0.00 | 0.03 | 0.04 | 0.06 | 0.05 | -0.05 | -0.10 | 0.01 | -0.12 | -0.17 | -0.05 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.17 | -0.31 | -1.13 | -1.32 | -2.23 | -0.31 | -1.13 |
| 2015 | 0.22 | -1.43 | -2.53 | -1.25 | -2.33 | -1.43 | -2.53 |
| 2016 | 0.39 | 0.65 | -0.00 | 0.31 | -0.53 | 0.65 | -0.00 |
| 2017 | 0.07 | 0.46 | -0.54 | -0.27 | -1.34 | 0.46 | -0.54 |
| 2018 | 0.12 | -0.05 | -0.65 | 0.32 | -0.57 | -0.05 | -0.65 |
| 2019 | -0.37 | -0.63 | -1.25 | -1.06 | -1.62 | -0.63 | -1.25 |
| 2020 | 0.44 | 1.68 | 1.08 | 1.02 | 0.26 | 1.68 | 1.08 |
| 2021 | -0.36 | 1.36 | 0.94 | 0.27 | -0.87 | 1.36 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.36

- Top 1% of name-days: 33% of the gross P&L (32% of the absolute contributions); top 10 names: 65%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.85% against 1.72%).
- Against the market: long side 0.74% a year (Sharpe 0.21), short side 0.99% (Sharpe 0.24; positive = its names lagged the market); long share 43%. Raw: long 3.45%, short -1.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | -0.26% | -0.09 | 0.14 |
| mid | 43% | 0.74% | 0.30 | 0.14 |
| high | 72% | 1.23% | 0.46 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JWN@2004-01-02 | JWN | 0.432% | 25.1% | 194 |
| YEXT@2017-04-13 | YEXT | -0.310% | -18.0% | 55 |
| MW@2004-01-02 | TLRD | 0.268% | 15.6% | 30 |
| DOCU@2018-04-27 | DOCU | 0.264% | 15.4% | 21 |
| ESTC@2018-10-05 | ESTC | 0.246% | 14.3% | 33 |
| DOMO@2018-06-29 | DOMO | 0.222% | 12.9% | 21 |
| CTR@2004-01-02 | CATO | -0.217% | -12.6% | 100 |
| LE@2014-04-07 | LE | 0.215% | 12.5% | 27 |
| IRF@2004-01-02 | IRF | -0.200% | -11.7% | 34 |
| AMBA@2012-10-10 | AMBA | 0.191% | 11.1% | 76 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-22 | JWN@2004-01-02 | JWN | 0.24427 | 15.9% | 3.8749% | 22.6% |  |
| 2018-12-06 | METH@2004-01-09 | MEI | -0.13880 | -19.8% | 2.7503% | 16.0% |  |
| 2016-12-08 | MW@2004-01-02 | TLRD | 0.06835 | 39.7% | 2.7117% | 15.8% |  |
| 2021-12-03 | DOCU@2018-04-27 | DOCU | -0.05790 | -42.2% | 2.4447% | 14.2% |  |
| 2019-12-06 | YEXT@2017-04-13 | YEXT | 0.14590 | -14.1% | -2.0566% | -12.0% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.04214 | 47.2% | -1.9895% | -11.6% |  |
| 2019-08-23 | JWN@2004-01-02 | JWN | 0.26505 | -7.1% | -1.8790% | -10.9% |  |
| 2021-12-03 | SPWH@2014-04-17 | SPWH | -0.09389 | -19.7% | 1.8457% | 10.7% |  |
| 2021-12-03 | DOMO@2018-06-29 | DOMO | -0.06306 | -25.9% | 1.6349% | 9.5% |  |
| 2019-08-21 | JWN@2004-01-02 | JWN | 0.24783 | 5.5% | 1.3697% | 8.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 333% of the gross P&L (23% of the absolute contributions); top 10 names: 122%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.09% against -0.95%).
- Against the market: long side -1.01% a year (Sharpe -0.20), short side 0.07% (Sharpe 0.01; positive = its names lagged the market); long share 107%. Raw: long 1.18%, short -2.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | -0.48% | -0.11 | 0.10 |
| mid | 1% | -0.01% | -0.00 | 0.10 |
| high | 48% | -0.45% | -0.14 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FL@2004-01-02 | FL | -0.442% | 46.8% | 34 |
| VRAY@2016-03-31 | VRAY | -0.415% | 43.8% | 8 |
| MYGN@2004-01-02 | MYGN | -0.381% | 40.3% | 89 |
| KRNT@2015-04-02 | KRNT | -0.358% | 37.9% | 29 |
| NVAX@2004-01-02 | NVAX | -0.353% | 37.4% | 13 |
| SONO@2018-08-02 | SONO | -0.318% | 33.6% | 27 |
| VSAT@2004-01-02 | VSAT | 0.290% | -30.7% | 86 |
| GES@2004-01-02 | GES | 0.282% | -29.8% | 6 |
| METH@2004-01-09 | MEI | 0.279% | -29.5% | 16 |
| ECPG@2004-01-02 | ECPG | 0.258% | -27.3% | 66 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.10538 | 33.8% | -3.5618% | 37.7% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.06249 | 50.9% | -3.1799% | 33.7% |  |
| 2018-05-25 | FL@2004-01-02 | FL | -0.15222 | 20.2% | -3.0681% | 32.5% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.04901 | 62.5% | -3.0648% | 32.4% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.05292 | -54.0% | -2.8583% | 30.3% |  |
| 2019-03-05 | ADMS@2014-04-10 | ADMS | -0.07896 | -32.8% | 2.5931% | -27.4% |  |
| 2018-12-06 | METH@2004-01-09 | MEI | -0.13059 | -19.8% | 2.5876% | -27.4% |  |
| 2015-08-26 | EXPR@2010-05-13 | EXPR | -0.12163 | 19.8% | -2.4111% | 25.5% |  |
| 2016-11-11 | NVDA@2004-01-02 | NVDA | 0.07970 | 29.8% | 2.3755% | -25.1% |  |
| 2016-03-03 | CIEN@2004-01-02 | CIEN | 0.11714 | -18.0% | -2.1041% | 22.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.04 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **68,714**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
