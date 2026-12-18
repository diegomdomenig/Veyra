# r2_fl31_voluntary_disclosure_abnormal__share

FL31 voluntary share (variant d): the share of voluntary 8-Ks among non-earnings, non-M&A 8-Ks on rows t-126 .. t-1 (2+ filings) minus the same share over the 504 sessions before (4+ filings), else 0.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.01 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.15 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 12% / -103% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.94 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 34% |
| event IC (scored names only), mean / t-stat | 0.0007 / 1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / -0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.10 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.09 | 0.07 |
| residual Sharpe after momentum and reversal | -0.01 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.13 |
| rank IC x 100 | 0.08 | 0.08 |
| IC t-stat | 1.94 | 1.82 |
| P&L t-stat, gross, unsmoothed | 0.29 | 0.22 |
| Sharpe, gross, best-net half-life | -0.10 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.65 |
| best-net half-life | 60 | 5 |
| style R² | 0.05 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.12 | **-0.01** | 0.04 | 0.02 | 0.04 |
| unsmoothed (h0) | 0.09 | -0.04 | 0.04 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.07 | 0.02 | -0.00 | -0.00 | -0.03 | 0.13 | -0.09 | 0.10 | 0.05 | -0.10 | -0.07 | -0.02 | -0.08 | 0.11 | 0.05 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | 0.09 | -0.96% | 0.80% | 6.3% |
| 2 | -0.70 | 0.12 | -0.70% | 0.57% | 4.6% |
| 5 | -0.66 | 0.07 | -0.67% | 0.48% | 3.8% |
| 10 | -0.65 | 0.01 | -0.66% | 0.42% | 3.4% |
| 20 | -0.64 | -0.03 | -0.66% | 0.37% | 3.0% |
| 40 | -0.64 | -0.09 | -0.67% | 0.33% | 2.6% |
| 60 | -0.62 | -0.10 | -0.67% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.09 | 0.09 | 0.07 | 0.07 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.04 | 0.05 | 0.06 | 0.07 | 0.06 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.02 | 0.04 | 0.99 | -0.28 | 0.96 | 0.34 |
| 2013 | 0.19 | 1.19 | 0.23 | 1.25 | 0.00 | 1.05 | 0.43 |
| 2014 | -0.01 | -0.23 | -1.13 | -0.18 | -1.32 | -0.79 | -1.39 |
| 2015 | -0.16 | -0.97 | -1.85 | -0.91 | -2.05 | -0.45 | -1.03 |
| 2016 | -0.04 | -0.27 | -1.09 | -0.50 | -1.53 | -0.86 | -1.39 |
| 2017 | 0.15 | -0.28 | -1.26 | -0.21 | -1.47 | -0.81 | -1.38 |
| 2018 | 0.12 | 0.28 | -0.63 | 0.24 | -0.94 | -0.28 | -0.81 |
| 2019 | 0.08 | 0.00 | -0.82 | -0.05 | -1.10 | 0.54 | -0.02 |
| 2020 | 0.11 | 0.39 | -0.25 | 0.20 | -0.61 | -0.24 | -0.65 |
| 2021 | 0.12 | 0.15 | -0.56 | 0.22 | -0.68 | 0.16 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.12

- Top 1% of name-days: -13% of the gross P&L (12% of the absolute contributions); top 10 names: -103%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.14% against 0.12%).
- Against the market: long side 0.21% a year (Sharpe 0.32), short side -0.07% (Sharpe -0.10; positive = its names lagged the market); long share 153%. Raw: long 8.06%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | 0.15% | 0.24 | 0.32 |
| mid | -195% | -0.24% | -0.32 | 0.33 |
| high | 169% | 0.21% | 0.35 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.082% | -67.1% | 2285 |
| CRC@2014-12-01 | CRC | -0.037% | -30.7% | 943 |
| STRP@2013-08-01 |  | -0.035% | -29.1% | 565 |
| VRX@2004-01-02 | BHC | 0.033% | 27.3% | 2517 |
| RCII@2004-01-02 | RCII | -0.030% | -24.2% | 2517 |
| CWEI@2004-01-02 |  | -0.029% | -24.1% | 1340 |
| OMI@2004-01-02 | OMI | 0.028% | 23.3% | 2367 |
| AMC@2013-12-18 | AMC | -0.028% | -23.3% | 1491 |
| DVN@2004-01-02 | DVN | 0.028% | 22.6% | 2517 |
| HOME@2016-08-04 |  | 0.027% | 22.1% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00092 | 295.4% | 0.2727% | 22.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 230.9% | -0.2210% | -18.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00123 | 134.8% | -0.1662% | -13.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00106 | 151.2% | -0.1602% | -13.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00073 | 172.2% | -0.1263% | -10.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 130.4% | 0.1248% | 10.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00096 | 130.0% | 0.1244% | 10.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00130 | 95.2% | -0.1235% | -10.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00126 | 92.7% | -0.1166% | -9.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00079 | 140.1% | 0.1102% | 9.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: 21% of the gross P&L (12% of the absolute contributions); top 10 names: -136%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.13% against 0.09%).
- Against the market: long side 0.21% a year (Sharpe 0.32), short side -0.11% (Sharpe -0.16; positive = its names lagged the market); long share 208%. Raw: long 8.07%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 121% | 0.11% | 0.16 | 0.32 |
| mid | -289% | -0.25% | -0.34 | 0.33 |
| high | 267% | 0.23% | 0.40 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.080% | -91.7% | 2285 |
| CRC@2014-12-01 | CRC | -0.036% | -41.2% | 943 |
| STRP@2013-08-01 |  | -0.035% | -39.5% | 565 |
| VRX@2004-01-02 | BHC | 0.034% | 38.9% | 2517 |
| RCII@2004-01-02 | RCII | -0.030% | -34.4% | 2517 |
| OMI@2004-01-02 | OMI | 0.029% | 32.8% | 2367 |
| AMC@2013-12-18 | AMC | -0.028% | -32.5% | 1491 |
| LCI@2004-01-02 | LCI | 0.028% | 31.6% | 1639 |
| TWOU@2014-03-28 | TWOU | 0.027% | 31.1% | 1595 |
| CPE@2004-01-02 | CPE | -0.027% | -30.9% | 1426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00090 | 295.4% | 0.2657% | 30.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2255% | -25.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1557% | -17.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00102 | 151.2% | -0.1536% | -17.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 130.4% | 0.1408% | 16.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00079 | 172.2% | -0.1365% | -15.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00094 | 130.0% | 0.1229% | 14.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00127 | 95.2% | -0.1205% | -13.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00058 | 199.7% | -0.1165% | -13.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00116 | 92.7% | -0.1074% | -12.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.02 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **31,824**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
