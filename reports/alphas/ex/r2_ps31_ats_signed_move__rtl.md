# r2_ps31_ats_signed_move__rtl

Trade-size split from the tick summary: g = -3 R(sub-penny retail volume share shock) (retail-driven moves faded).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.10** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.00 / -0.50 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.13 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 219% / 13% / -87% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -1.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.38 |
| Sharpe, net, traded one session later | -1.07 |
| Sharpe, net of the cost model ($100M) | -2.51 |
| annual return, net of 5 bps | -1.92% |
| daily turnover | 11.2% |
| cost-model cost a year | 3.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.31% / 0.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.23 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.20 | -0.18 |
| residual Sharpe after momentum and reversal | -0.00 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.26 |
| rank IC x 100 | -0.04 | -0.04 |
| IC t-stat | -1.01 | -0.95 |
| P&L t-stat, gross, unsmoothed | -0.60 | -0.59 |
| Sharpe, gross, best-net half-life | -0.15 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.08 | -0.69 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.10 | **-0.00** | -0.12 | 0.12 | 0.25 |
| unsmoothed (h0) | -0.20 | -0.50 | -0.02 | 0.11 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.19 | -0.18 | -0.03 | 0.06 | -0.07 | -0.61 | -0.14 | -0.27 | -0.13 | 0.29 | 0.35 | 0.26 | 0.30 | -0.19 | 0.47 | -1.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.53 | -0.20 | -11.39% | 10.93% | 86.8% |
| 2 | -5.37 | -0.03 | -6.51% | 6.22% | 49.4% |
| 5 | -3.47 | 0.09 | -4.43% | 4.29% | 34.0% |
| 10 | -2.38 | 0.10 | -3.25% | 3.13% | 24.9% |
| 20 | -1.67 | 0.01 | -2.50% | 2.27% | 18.0% |
| 40 | -1.25 | -0.11 | -2.09% | 1.66% | 13.2% |
| 60 | -1.08 | -0.15 | -1.92% | 1.41% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.07 | -0.00 | 0.02 | 0.03 | -0.01 | 0.00 | -0.02 | -0.02 | 0.00 | -0.05 | -0.01 | -0.01 | -0.00 | -0.00 | -0.04 | 0.04 | 0.03 | 0.06 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.06 | -3.39 | 0.10 | -13.20 | -1.01 | -2.29 |
| 2013 | 0.02 | -0.49 | -3.81 | -1.70 | -15.79 | -0.68 | -1.90 |
| 2014 | -0.21 | -0.70 | -3.64 | -2.13 | -14.99 | -0.95 | -2.15 |
| 2015 | -0.24 | -1.24 | -3.80 | -0.77 | -12.22 | -0.42 | -1.39 |
| 2016 | -0.13 | 1.17 | -1.43 | -0.07 | -9.69 | 2.08 | 0.99 |
| 2017 | 0.16 | 0.04 | -3.00 | 1.18 | -11.06 | -0.75 | -1.77 |
| 2018 | 0.10 | 0.06 | -2.86 | 0.87 | -9.88 | -0.74 | -1.89 |
| 2019 | -0.10 | 0.32 | -2.24 | -0.41 | -11.54 | 0.93 | -0.03 |
| 2020 | 0.09 | 1.11 | -0.36 | 0.70 | -5.60 | 0.38 | -0.22 |
| 2021 | -0.18 | -0.20 | -2.57 | -0.91 | -11.17 | -0.97 | -1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.10

- Top 1% of name-days: 219% of the gross P&L (13% of the absolute contributions); top 10 names: -87%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.18% against 0.14%).
- Against the market: long side 0.12% a year (Sharpe 0.15), short side 0.03% (Sharpe 0.04; positive = its names lagged the market); long share 78%. Raw: long 7.98%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.02% | 0.03 | 0.33 |
| mid | 169% | 0.23% | 0.31 | 0.33 |
| high | -87% | -0.12% | -0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.039% | -28.2% | 2211 |
| APA@2004-01-02 | APA | 0.039% | 28.1% | 2494 |
| W@2014-10-02 | W | -0.031% | -22.9% | 1537 |
| CDIS@2004-01-02 | HLX | -0.031% | -22.7% | 1927 |
| TLRY@2018-07-19 | TLRY | -0.031% | -22.5% | 549 |
| MGNX@2013-10-10 | MGNX | -0.028% | -20.7% | 1705 |
| SIG@2004-11-16 | SIG | 0.028% | 20.6% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.026% | 18.8% | 2169 |
| PLUG@2004-01-02 | PLUG | -0.026% | -18.7% | 347 |
| BTE@2006-03-27 | BTE | -0.025% | -18.4% | 957 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00167 | 146.0% | 0.2438% | 17.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 230.9% | -0.2364% | -17.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00129 | 134.8% | -0.1737% | -12.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00196 | 84.4% | -0.1652% | -12.1% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00266 | 59.9% | -0.1595% | -11.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00132 | 120.1% | 0.1591% | 11.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00138 | 112.4% | -0.1550% | -11.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00149 | 95.9% | 0.1427% | 10.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00123 | 114.4% | -0.1410% | -10.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00123 | 112.2% | -0.1378% | -10.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: -66% of the gross P&L (11% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.15% against -0.21%).
- Against the market: long side -0.12% a year (Sharpe -0.17), short side -0.09% (Sharpe -0.15; positive = its names lagged the market); long share 56%. Raw: long 7.76%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 168% | -0.36% | -0.46 | 0.34 |
| mid | 29% | -0.06% | -0.09 | 0.33 |
| high | -97% | 0.20% | 0.35 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.034% | -16.0% | 884 |
| DNJR@2018-03-20 | BTBT | -0.033% | 15.4% | 153 |
| NTLA@2016-05-06 | NTLA | 0.031% | -14.8% | 1011 |
| VNDA@2006-04-12 | VNDA | -0.031% | 14.6% | 2060 |
| MGNX@2013-10-10 | MGNX | -0.027% | 12.6% | 1705 |
| PCR@2004-01-02 | TPC | 0.026% | -12.3% | 2517 |
| PLAY@2014-10-10 | PLAY | -0.026% | 12.1% | 1537 |
| ABFS@2004-01-02 | ARCB | 0.026% | -12.1% | 2517 |
| SABR@2014-04-17 | SABR | 0.026% | -12.1% | 1664 |
| GLUU@2007-03-22 |  | 0.025% | -11.9% | 683 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 230.9% | -0.2237% | 10.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00100 | 193.5% | 0.1941% | -9.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00085 | 171.6% | -0.1456% | 6.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00079 | 168.1% | 0.1327% | -6.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00101 | 130.0% | -0.1318% | 6.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00090 | 146.0% | 0.1313% | -6.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00088 | 145.0% | 0.1270% | -6.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00097 | 121.7% | 0.1186% | -5.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00120 | 95.2% | -0.1138% | 5.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00113 | 99.8% | 0.1132% | -5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.13 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **27,554**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
