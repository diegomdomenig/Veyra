# r2_fl31_voluntary_disclosure_abnormal__z

FL31 abnormal voluntary disclosure: (V - base) / sqrt(base + 1), V the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 63; z-transformed.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.06 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.04 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 114% / 15% / -25% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.32 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 20% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / 0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.18 | -0.21 |
| residual Sharpe after momentum and reversal | 0.06 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.03 |
| rank IC x 100 | 0.01 | -0.02 |
| IC t-stat | 0.32 | -0.55 |
| P&L t-stat, gross, unsmoothed | -0.59 | -0.69 |
| Sharpe, gross, best-net half-life | 0.13 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.13 | **0.06** | 0.04 | 0.01 | 0.02 |
| unsmoothed (h0) | -0.18 | -0.22 | 0.02 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | -0.00 | -0.03 | 0.05 | -0.04 | 0.12 | -0.05 | 0.05 | 0.06 | -0.05 | -0.08 | -0.04 | -0.10 | 0.05 | 0.04 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | -0.18 | -1.34% | 0.89% | 7.0% |
| 2 | -0.99 | -0.19 | -1.11% | 0.64% | 5.1% |
| 5 | -0.88 | -0.16 | -0.98% | 0.55% | 4.4% |
| 10 | -0.75 | -0.10 | -0.85% | 0.49% | 3.9% |
| 20 | -0.63 | -0.04 | -0.73% | 0.43% | 3.4% |
| 40 | -0.48 | 0.05 | -0.57% | 0.38% | 3.0% |
| 60 | -0.36 | 0.13 | -0.45% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.03 | 0.02 | 0.03 | 0.02 | 0.02 | 0.02 | 0.01 | 0.01 | 0.01 | 0.00 | 0.02 | 0.01 | 0.00 | -0.01 | -0.00 | 0.00 | 0.01 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.58 | 1.08 | 0.94 | -0.15 | 1.58 | 1.08 |
| 2013 | -0.22 | 0.26 | -0.29 | -1.86 | -3.10 | 0.26 | -0.29 |
| 2014 | 0.18 | 0.42 | -0.19 | 1.22 | -0.02 | 0.42 | -0.19 |
| 2015 | -0.08 | 0.55 | -0.02 | -0.56 | -1.67 | 0.55 | -0.02 |
| 2016 | -0.20 | -1.16 | -1.67 | -1.47 | -2.50 | -1.16 | -1.67 |
| 2017 | 0.11 | -0.19 | -0.73 | 0.10 | -0.93 | -0.19 | -0.73 |
| 2018 | 0.08 | 0.03 | -0.48 | 0.14 | -0.91 | 0.03 | -0.48 |
| 2019 | -0.09 | -0.08 | -0.63 | -0.87 | -1.84 | -0.08 | -0.63 |
| 2020 | 0.03 | -0.09 | -0.47 | 0.63 | -0.19 | -0.09 | -0.47 |
| 2021 | 0.04 | 0.21 | -0.23 | -0.34 | -1.25 | 0.21 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.13

- Top 1% of name-days: 114% of the gross P&L (15% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.04% against 0.16%).
- Against the market: long side -0.08% a year (Sharpe -0.09), short side 0.26% (Sharpe 0.33; positive = its names lagged the market); long share -46%. Raw: long 7.76%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.10% | 0.13 | 0.31 |
| mid | -103% | -0.16% | -0.17 | 0.33 |
| high | 139% | 0.22% | 0.26 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.068% | -43.7% | 2285 |
| AMC@2013-12-18 | AMC | -0.053% | -34.2% | 1491 |
| CRC@2014-12-01 | CRC | -0.052% | -33.3% | 943 |
| PRTA@2012-12-21 | PRTA | 0.049% | 31.3% | 1911 |
| NKTR@2004-01-02 | NKTR | 0.048% | 30.6% | 2517 |
| APPY@2007-08-28 | RIOT | -0.047% | -30.5% | 439 |
| FOLD@2007-05-31 | FOLD | 0.046% | 29.6% | 1783 |
| WTW@2004-01-02 | WW | -0.045% | -29.2% | 2411 |
| NVAX@2004-01-02 | NVAX | 0.043% | 27.9% | 985 |
| MSTR@2004-01-02 | MSTR | 0.042% | 26.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00247 | 199.7% | 0.4934% | 31.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00138 | 295.4% | 0.4076% | 26.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00396 | 86.9% | 0.3441% | 22.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00240 | 95.2% | -0.2286% | -14.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00204 | 108.0% | 0.2206% | 14.2% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00350 | 59.9% | 0.2096% | 13.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00214 | 87.0% | 0.1861% | 12.0% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00394 | 46.8% | 0.1843% | 11.9% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00186 | 92.5% | -0.1720% | -11.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00094 | 171.6% | -0.1616% | -10.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: -159% of the gross P&L (15% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.19% against -0.20%).
- Against the market: long side -0.25% a year (Sharpe -0.27), short side 0.09% (Sharpe 0.13; positive = its names lagged the market); long share 155%. Raw: long 7.58%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | -0.09% | -0.12 | 0.30 |
| mid | 80% | -0.16% | -0.21 | 0.33 |
| high | -24% | 0.05% | 0.07 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.046% | 22.7% | 943 |
| GME@2004-01-02 | GME | -0.044% | 21.6% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.043% | -21.2% | 1911 |
| ZONA@2004-01-02 | RPRX | 0.039% | -19.3% | 674 |
| OMI@2004-01-02 | OMI | 0.039% | -19.0% | 2367 |
| ZGNX@2010-11-23 | ZGNX | -0.038% | 18.8% | 1574 |
| VECO@2004-01-02 | VECO | 0.035% | -17.5% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.035% | -17.2% | 2517 |
| RDFN@2017-07-28 | RDFN | 0.033% | -16.4% | 861 |
| AMC@2013-12-18 | AMC | -0.031% | 15.5% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00153 | 199.7% | 0.3053% | -15.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00154 | 172.2% | -0.2657% | 13.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00121 | 193.5% | -0.2342% | 11.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00228 | 92.6% | 0.2115% | -10.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00156 | 130.4% | 0.2033% | -10.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00216 | 86.9% | 0.1872% | -9.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00226 | 81.4% | 0.1838% | -9.1% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | 0.00225 | -64.7% | -0.1453% | 7.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00147 | 95.2% | -0.1400% | 6.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00110 | 124.5% | -0.1366% | 6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.05 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **31,866**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
