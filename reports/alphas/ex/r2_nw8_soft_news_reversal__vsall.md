# r2_nw8_soft_news_reversal__vsall

Main score traded against the market: ungated, every other universe name at 0.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.19 / -0.48 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.05 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1468% / 22% / 2044% |
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -0.63 |
| IC t-stat (Newey-West, 10 lags) | -1.98 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.36% / 0.32% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | 0.05 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.17 | -0.04 |
| residual Sharpe after momentum and reversal | -0.19 | -0.14 |
| Sharpe, gross, returns clipped at ±30% | -0.05 | 0.04 |
| rank IC x 100 | -0.37 | -0.21 |
| IC t-stat | -1.98 | -1.38 |
| P&L t-stat, gross, unsmoothed | -0.57 | -0.13 |
| Sharpe, gross, best-net half-life | -0.02 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.01 | **-0.19** | -0.08 | 0.17 | 0.12 |
| unsmoothed (h0) | -0.17 | -0.48 | 0.02 | 0.34 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.15 | -0.11 | 0.00 | -0.02 | -0.01 | -0.20 | -0.26 | -0.04 | -0.12 | 0.08 | 0.18 | 0.17 | 0.15 | -0.02 | 0.16 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.93 | -0.17 | -7.02% | 6.19% | 49.1% |
| 2 | -1.65 | -0.35 | -5.15% | 3.84% | 30.5% |
| 5 | -1.23 | -0.26 | -3.30% | 2.36% | 18.7% |
| 10 | -0.92 | -0.17 | -2.18% | 1.53% | 12.1% |
| 20 | -0.65 | -0.07 | -1.40% | 1.00% | 7.9% |
| 40 | -0.47 | -0.01 | -0.97% | 0.71% | 5.6% |
| 60 | -0.43 | -0.02 | -0.92% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.51 | -0.36 | -0.13 | 0.13 | 0.08 | 0.19 | 0.07 | -0.01 | -0.23 | -0.14 | -0.39 | -0.19 | -0.47 | -0.44 | -0.52 | -0.56 | -0.25 | -0.10 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.63 | -0.66 | -1.10 | 0.19 | -1.96 | -0.48 | -0.87 |
| 2013 | -0.64 | -1.87 | -2.54 | 0.82 | -1.69 | -1.87 | -2.45 |
| 2014 | -0.56 | 1.05 | 0.26 | -2.40 | -5.12 | 1.51 | 0.78 |
| 2015 | -1.00 | -1.43 | -1.99 | -1.14 | -3.25 | -1.43 | -1.95 |
| 2016 | 1.24 | 1.49 | 0.95 | 2.09 | 0.16 | 1.75 | 1.23 |
| 2017 | 0.45 | 0.61 | 0.15 | 0.01 | -2.41 | 0.41 | 0.03 |
| 2018 | -0.30 | -0.22 | -0.71 | -0.54 | -2.46 | -0.29 | -0.70 |
| 2019 | -0.25 | -0.84 | -1.31 | -0.47 | -2.28 | -0.75 | -1.18 |
| 2020 | -0.79 | 0.32 | -0.01 | 0.50 | -0.61 | 0.02 | -0.29 |
| 2021 | -0.71 | 0.71 | 0.32 | -1.00 | -2.28 | 0.61 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.01

- Top 1% of name-days: -1468% of the gross P&L (22% of the absolute contributions); top 10 names: 2044%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.11% against -0.01%).
- Against the market: long side -0.34% a year (Sharpe -0.21), short side 0.34% (Sharpe 0.16; positive = its names lagged the market); long share 143682%. Raw: long 7.52%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1811% | -0.27% | -0.27 | 0.21 |
| mid | -160% | 0.02% | 0.02 | 0.29 |
| high | -1552% | 0.23% | 0.13 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BODY@2010-10-15 | BODY | -0.113% | 753.0% | 399 |
| MRNA@2018-12-07 | MRNA | -0.111% | 742.2% | 519 |
| AMC@2013-12-18 | AMC | 0.108% | -717.2% | 1491 |
| TACX@2004-01-27 | HMNY | 0.090% | -599.3% | 81 |
| FSLR@2006-11-17 | FSLR | -0.076% | 504.5% | 2517 |
| MU@2004-01-02 | MU | -0.075% | 499.4% | 2517 |
| LYFT@2019-03-29 | LYFT | 0.070% | -470.1% | 442 |
| AMD@2004-01-02 | AMD | -0.069% | 461.8% | 1532 |
| ZM@2019-04-18 | ZM | -0.065% | 436.5% | 442 |
| PLUG@2004-01-02 | PLUG | -0.065% | 433.1% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.02438 | 47.2% | 1.1494% | -767.6% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.02091 | -48.6% | -1.0150% | 677.9% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01838 | -41.2% | 0.7575% | -505.9% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.02847 | -20.0% | -0.5694% | 380.3% |  |
| 2019-06-04 | ZYNE@2015-08-05 | ZYNE | -0.03606 | 12.7% | -0.4585% | 306.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00555 | -81.2% | -0.4501% | 300.6% | yes |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.02075 | -21.1% | 0.4367% | -291.7% |  |
| 2018-07-05 | MJES@2005-01-26 | COOL | 0.03312 | 11.8% | 0.3912% | -261.3% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.00995 | 36.0% | -0.3585% | 239.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00344 | 103.9% | -0.3575% | 238.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: 144% of the gross P&L (47% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.84% against -0.62%).
- Against the market: long side 0.54% a year (Sharpe 0.20), short side -1.15% (Sharpe -0.37; positive = its names lagged the market); long share -90%. Raw: long 6.99%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | 0.02% | 0.01 | 0.18 |
| mid | 33% | -0.20% | -0.10 | 0.23 |
| high | 70% | -0.44% | -0.16 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 |  | 0.198% | -31.9% | 758 |
| NVAX@2004-01-02 | NVAX | 0.153% | -24.5% | 891 |
| TTWO@2004-01-02 | TTWO | 0.138% | -22.2% | 2153 |
| BBBY@2004-01-02 | BBBY | -0.130% | 20.8% | 2132 |
| BLUE@2013-06-19 | BLUE | -0.125% | 20.1% | 1579 |
| BLNK@2018-02-14 | BLNK | -0.124% | 19.9% | 334 |
| RCL@2004-01-02 | RCL | -0.119% | 19.1% | 2153 |
| RARX@2016-10-26 |  | -0.117% | 18.8% | 235 |
| TCB@2004-01-02 |  | 0.115% | -18.4% | 2026 |
| PENN@2004-01-02 | PENN | -0.113% | 18.1% | 2153 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.01397 | 171.6% | 2.3962% | -38.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.01636 | -84.5% | 1.3830% | -22.2% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.01426 | 92.6% | 1.3209% | -21.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.01222 | 101.1% | -1.2359% | 19.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01167 | 95.2% | -1.1109% | 17.9% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.01904 | -48.6% | -0.9245% | 14.9% |  |
| 2018-09-25 | TGTX@2013-05-30 | TGTX | 0.01788 | -44.3% | -0.7926% | 12.7% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.01577 | -48.7% | -0.7681% | 12.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00793 | 96.0% | 0.7607% | -12.2% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.01210 | 62.1% | -0.7517% | 12.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.47 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **64,199**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
