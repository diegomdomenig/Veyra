# r2_nw39_channel_reaction_drift__h21

Composite, H = 21 (variant c).

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 23% / 10% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.56% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.59 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.05 | 0.09 |
| residual Sharpe after momentum and reversal | 0.47 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.58 |
| rank IC x 100 | 0.10 | 0.14 |
| IC t-stat | 2.30 | 3.17 |
| P&L t-stat, gross, unsmoothed | 0.16 | 0.28 |
| Sharpe, gross, best-net half-life | 0.57 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.47** | 0.18 | -0.01 | 0.13 |
| unsmoothed (h0) | 0.05 | 0.19 | 0.07 | -0.22 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.04 | 0.15 | -0.03 | -0.02 | 0.06 | 0.35 | 0.00 | 0.15 | 0.03 | -0.16 | -0.15 | -0.19 | -0.10 | 0.14 | 0.16 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.05 | -3.23% | 3.19% | 25.3% |
| 2 | -0.63 | 0.04 | -2.16% | 2.04% | 16.2% |
| 5 | -0.53 | 0.06 | -1.58% | 1.51% | 12.0% |
| 10 | -0.36 | 0.14 | -0.98% | 1.11% | 8.8% |
| 20 | -0.12 | 0.31 | -0.30% | 0.79% | 6.3% |
| 40 | 0.15 | 0.52 | 0.34% | 0.59% | 4.7% |
| 60 | 0.23 | 0.57 | 0.51% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.07 | 0.08 | 0.07 | 0.09 | 0.09 | 0.14 | 0.12 | 0.11 | 0.11 | 0.12 | 0.11 | 0.09 | 0.12 | 0.14 | 0.14 | 0.14 | 0.08 | 0.08 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 1.25 | 0.84 | -0.47 | -1.58 | 1.25 | 0.84 |
| 2013 | 0.02 | 0.82 | 0.39 | 1.26 | 0.02 | 0.82 | 0.39 |
| 2014 | 0.14 | -0.53 | -0.89 | -0.69 | -2.03 | -0.53 | -0.89 |
| 2015 | -0.01 | 0.32 | -0.04 | -0.52 | -1.55 | 0.32 | -0.04 |
| 2016 | 0.09 | -1.11 | -1.58 | -0.12 | -1.03 | -1.11 | -1.58 |
| 2017 | 0.15 | 3.22 | 2.85 | 1.46 | 0.47 | 3.22 | 2.85 |
| 2018 | 0.07 | 0.05 | -0.30 | -1.43 | -2.30 | 0.05 | -0.30 |
| 2019 | 0.17 | 1.45 | 1.09 | 0.16 | -0.70 | 1.45 | 1.09 |
| 2020 | 0.42 | -0.10 | -0.37 | 1.11 | 0.50 | -0.10 | -0.37 |
| 2021 | -0.09 | 0.73 | 0.45 | -0.45 | -1.10 | 0.73 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: 27% of the gross P&L (23% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.14% against 1.27%).
- Against the market: long side 0.68% a year (Sharpe 0.26), short side 0.56% (Sharpe 0.25; positive = its names lagged the market); long share 55%. Raw: long 8.56%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.49% | 0.41 | 0.26 |
| mid | 59% | 0.75% | 0.54 | 0.32 |
| high | 2% | 0.02% | 0.02 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.160% | -12.6% | 1847 |
| IPOC@2020-06-12 | CLOV | 0.137% | 10.8% | 128 |
| TSLA@2010-06-29 | TSLA | -0.099% | -7.8% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.096% | 7.5% | 1893 |
| MXL@2010-03-24 | MXL | 0.082% | 6.5% | 1507 |
| MOXC@2016-11-15 | MOXC | -0.081% | -6.4% | 85 |
| ARNA@2004-01-02 | ARNA | 0.079% | 6.3% | 1564 |
| X@2004-01-02 | X | -0.077% | -6.1% | 2517 |
| BYND@2019-05-02 | BYND | 0.076% | 6.0% | 421 |
| BLI@2004-01-02 | BIG | 0.074% | 5.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00500 | 295.4% | -1.4763% | -11.6% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00733 | -91.8% | 0.6732% | 5.3% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00717 | 85.8% | 0.6155% | 4.9% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00774 | 64.4% | 0.4980% | 3.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00324 | 151.2% | 0.4899% | 3.9% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00624 | 76.3% | 0.4765% | 3.8% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | 0.01679 | 26.0% | 0.4367% | 3.4% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | 0.00810 | 46.2% | 0.3740% | 2.9% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00587 | -61.8% | 0.3627% | 2.9% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.00972 | -35.6% | -0.3463% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: -1002% of the gross P&L (16% of the absolute contributions); top 10 names: -211%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.38% against 0.20%).
- Against the market: long side 0.08% a year (Sharpe 0.02), short side 0.11% (Sharpe 0.03; positive = its names lagged the market); long share 41%. Raw: long 7.96%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 400% | 0.82% | 0.38 | 0.22 |
| mid | 110% | 0.22% | 0.09 | 0.30 |
| high | -409% | -0.84% | -0.36 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.357% | -174.4% | 1272 |
| RETA@2016-05-26 | RETA | 0.308% | 150.3% | 183 |
| GME@2004-01-02 | GME | -0.262% | -128.0% | 440 |
| CCXI@2012-02-08 | CCXI | 0.228% | 111.3% | 108 |
| PTIE@2004-01-02 | SAVA | -0.208% | -101.3% | 112 |
| MMR@2004-01-02 | MMR | -0.150% | -73.0% | 79 |
| KMRT@2004-01-02 | SHLD | 0.148% | 72.2% | 663 |
| OMER@2009-10-08 | OMER | -0.136% | -66.5% | 787 |
| PCG@2004-01-02 | PCG | -0.134% | -65.6% | 891 |
| IMMU@2004-01-02 | IMMU | 0.132% | 64.4% | 316 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01869 | 87.0% | -1.6264% | -79.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01060 | 134.8% | -1.4297% | -69.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01888 | 73.9% | -1.3946% | -68.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.01352 | 96.0% | 1.2975% | 63.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01656 | -61.9% | 1.0261% | 50.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01094 | 92.7% | -1.0145% | -49.6% |  |
| 2019-11-18 | I@2013-04-18 | I | 0.02417 | -40.1% | -0.9695% | -47.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01670 | 57.0% | 0.9515% | 46.5% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.01445 | 64.4% | 0.9303% | 45.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00881 | 103.9% | 0.9156% | 44.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.10 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **76,680**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
