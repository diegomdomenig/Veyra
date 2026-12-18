# r2_fl31_voluntary_disclosure_abnormal__skip10

FL31 abnormal voluntary disclosure: (V - base) / sqrt(base + 1), V the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-73 .. t-11 (the last 10 sessions skipped: the short-lived filing effect left out), base its count over the 504 sessions before scaled to 63.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -94% / 13% / -37% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 20% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.04 | -0.05 |
| residual Sharpe after momentum and reversal | 0.22 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.09 |
| rank IC x 100 | 0.04 | 0.03 |
| IC t-stat | 1.00 | 0.62 |
| P&L t-stat, gross, unsmoothed | -0.12 | -0.15 |
| Sharpe, gross, best-net half-life | 0.32 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.22** | 0.06 | 0.00 | 0.07 |
| unsmoothed (h0) | -0.04 | -0.16 | 0.03 | 0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.07 | 0.14 | -0.02 | 0.01 | -0.04 | 0.24 | -0.06 | 0.16 | -0.00 | -0.14 | -0.19 | -0.14 | -0.24 | 0.14 | 0.13 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | -0.04 | -1.04% | 0.75% | 6.0% |
| 2 | -0.85 | 0.01 | -0.81% | 0.56% | 4.5% |
| 5 | -0.69 | 0.08 | -0.67% | 0.49% | 3.9% |
| 10 | -0.56 | 0.15 | -0.55% | 0.45% | 3.6% |
| 20 | -0.45 | 0.19 | -0.47% | 0.41% | 3.2% |
| 40 | -0.31 | 0.25 | -0.34% | 0.37% | 2.9% |
| 60 | -0.20 | 0.32 | -0.23% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.05 | 0.05 | 0.03 | 0.05 | 0.06 | 0.06 | 0.06 | 0.07 | 0.07 | 0.08 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.07 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.77 | 0.10 | 0.49 | -0.79 | 0.77 | 0.10 |
| 2013 | -0.23 | 0.47 | -0.18 | -1.43 | -2.76 | 0.47 | -0.18 |
| 2014 | 0.27 | 0.43 | -0.17 | 1.25 | 0.03 | 0.43 | -0.17 |
| 2015 | -0.13 | 0.07 | -0.53 | -1.40 | -2.59 | 0.07 | -0.53 |
| 2016 | -0.22 | -0.82 | -1.38 | -1.41 | -2.47 | -0.82 | -1.38 |
| 2017 | 0.19 | 0.12 | -0.48 | 0.51 | -0.59 | 0.12 | -0.48 |
| 2018 | 0.19 | 1.13 | 0.59 | 0.67 | -0.42 | 1.13 | 0.59 |
| 2019 | -0.05 | 0.99 | 0.43 | -0.59 | -1.66 | 0.99 | 0.43 |
| 2020 | 0.06 | 0.69 | 0.30 | 0.72 | -0.09 | 0.69 | 0.30 |
| 2021 | 0.12 | -0.47 | -0.92 | 0.29 | -0.61 | -0.47 | -0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: -94% of the gross P&L (13% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.30% against 0.36%).
- Against the market: long side 0.13% a year (Sharpe 0.19), short side 0.25% (Sharpe 0.31; positive = its names lagged the market); long share 35%. Raw: long 7.99%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.22% | 0.32 | 0.33 |
| mid | 15% | 0.06% | 0.07 | 0.33 |
| high | 24% | 0.09% | 0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.094% | -25.9% | 2285 |
| AMC@2013-12-18 | AMC | -0.038% | -10.4% | 1491 |
| WTW@2004-01-02 | WW | -0.036% | -10.0% | 2411 |
| NKTR@2004-01-02 | NKTR | 0.036% | 10.0% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.036% | -9.8% | 2181 |
| FOLD@2007-05-31 | FOLD | 0.034% | 9.3% | 1783 |
| BWS@2004-01-02 | CAL | -0.033% | -9.1% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.033% | 8.9% | 985 |
| APPY@2007-08-28 | RIOT | -0.033% | -8.9% | 439 |
| ACAD@2004-05-27 | ACAD | 0.032% | 8.7% | 2245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00151 | 295.4% | 0.4447% | 12.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00127 | 145.0% | -0.1840% | -5.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00135 | 134.8% | -0.1820% | -5.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00190 | 95.2% | -0.1808% | -5.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1746% | -4.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00194 | 86.9% | 0.1684% | 4.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 230.9% | -0.1629% | -4.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00170 | 92.5% | -0.1573% | -4.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00132 | 108.0% | 0.1423% | 3.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00135 | 103.9% | -0.1407% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 845% of the gross P&L (12% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.09% against -0.03%).
- Against the market: long side -0.09% a year (Sharpe -0.14), short side 0.08% (Sharpe 0.13; positive = its names lagged the market); long share 3803%. Raw: long 7.76%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -67% | 0.02% | 0.04 | 0.31 |
| mid | -145% | 0.05% | 0.08 | 0.33 |
| high | 312% | -0.11% | -0.18 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.048% | 138.6% | 2285 |
| CRC@2014-12-01 | CRC | -0.038% | 109.9% | 943 |
| ATI@2004-01-02 | ATI | -0.031% | 90.6% | 2517 |
| RCII@2004-01-02 | RCII | -0.030% | 86.8% | 2517 |
| ZONA@2004-01-02 | RPRX | 0.029% | -85.4% | 674 |
| PBYI@2012-10-19 | PBYI | 0.029% | -84.8% | 1951 |
| AGIO@2013-07-24 | AGIO | 0.028% | -80.5% | 1868 |
| OMI@2004-01-02 | OMI | 0.026% | -74.6% | 2367 |
| GMCR@2004-01-02 |  | -0.025% | 73.3% | 1068 |
| VRX@2004-01-02 | BHC | 0.025% | -71.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00087 | 295.4% | 0.2566% | -74.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00073 | 230.9% | -0.1696% | 49.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1403% | 40.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00078 | 172.2% | -0.1348% | 39.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00087 | 134.8% | -0.1174% | 34.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00103 | 108.0% | 0.1113% | -32.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00116 | 95.2% | -0.1105% | 32.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00081 | 130.0% | 0.1057% | -30.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00073 | 140.1% | -0.1024% | 29.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00110 | 92.6% | 0.1019% | -29.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.12 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **31,530**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
