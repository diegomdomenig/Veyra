# r2_xs11_uncovered_filing__spread

Uncovered filings follow z0, covered ones fade it (-z0); decayed over 15 sessions from t0+2.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.14** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.19 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -19% / 24% / -29% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.72 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.31 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.40% / 0.30% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.18 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.01 | -0.05 |
| residual Sharpe after momentum and reversal | 0.19 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.28 |
| rank IC x 100 | 0.04 | 0.05 |
| IC t-stat | 0.79 | 1.02 |
| P&L t-stat, gross, unsmoothed | -0.04 | -0.14 |
| Sharpe, gross, best-net half-life | -0.06 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.14 | **0.19** | -0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | -0.01 | 0.03 | -0.04 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.04 | 0.02 | 0.01 | 0.03 | -0.01 | -0.01 | -0.00 | -0.06 | -0.00 | -0.01 | 0.02 | -0.00 | -0.04 | 0.01 | 0.02 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.59 | -0.01 | -4.30% | 4.01% | 31.8% |
| 2 | -1.06 | 0.11 | -2.49% | 2.51% | 19.9% |
| 5 | -0.86 | 0.14 | -1.73% | 1.76% | 14.0% |
| 10 | -0.72 | 0.14 | -1.25% | 1.25% | 9.9% |
| 20 | -0.63 | 0.10 | -0.96% | 0.86% | 6.8% |
| 40 | -0.62 | -0.01 | -0.88% | 0.62% | 4.9% |
| 60 | -0.62 | -0.06 | -0.87% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.03 | 0.07 | 0.01 | 0.03 | 0.02 | 0.05 | 0.07 | 0.06 | 0.07 | 0.05 | 0.01 | -0.01 | -0.00 | 0.06 | 0.07 | 0.05 | 0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | -0.59 | -1.57 | 0.03 | -1.56 | -0.61 | -1.25 |
| 2013 | 0.30 | 1.67 | 0.56 | 1.03 | -1.19 | 0.65 | -0.07 |
| 2014 | -0.31 | -0.82 | -1.90 | -1.87 | -3.77 | -1.48 | -2.12 |
| 2015 | 0.03 | 0.85 | -0.03 | 0.85 | -1.01 | -0.03 | -0.67 |
| 2016 | 0.31 | 0.80 | -0.14 | 2.58 | 0.83 | 0.07 | -0.51 |
| 2017 | 0.11 | -0.39 | -1.33 | -0.91 | -2.48 | -1.46 | -2.06 |
| 2018 | -0.08 | -1.34 | -2.27 | -0.66 | -2.40 | -0.99 | -1.52 |
| 2019 | 0.06 | 0.56 | -0.30 | -0.15 | -1.77 | 0.60 | 0.03 |
| 2020 | -0.01 | 0.30 | -0.30 | 0.50 | -0.60 | 0.90 | 0.47 |
| 2021 | 0.08 | 0.25 | -0.50 | -1.23 | -2.54 | 0.82 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.14

- Top 1% of name-days: -19% of the gross P&L (24% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.40% against 0.24%).
- Against the market: long side -0.74% a year (Sharpe -0.52), short side 0.97% (Sharpe 0.72; positive = its names lagged the market); long share -317%. Raw: long 7.11%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.13% | 0.11 | 0.30 |
| mid | -24% | -0.06% | -0.05 | 0.33 |
| high | 73% | 0.18% | 0.18 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.113% | -46.3% | 2273 |
| CTMX@2015-10-08 | CTMX | -0.064% | -26.2% | 761 |
| QDEL@2004-01-02 | QDEL | 0.063% | 25.8% | 2517 |
| IMMU@2004-01-02 |  | -0.061% | -24.8% | 926 |
| ASPS@2009-08-10 | ASPS | 0.059% | 24.1% | 2186 |
| ONNN@2004-01-02 | ON | -0.059% | -24.1% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.055% | 22.3% | 1951 |
| MRTX@2013-07-15 | MRTX | -0.054% | -21.9% | 1065 |
| CDIS@2004-01-02 | HLX | 0.052% | 21.2% | 1939 |
| RIG@2004-01-02 | RIG | 0.050% | 20.3% | 1936 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00426 | 134.8% | -0.5742% | -23.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00461 | 87.7% | -0.4042% | -16.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00507 | 74.6% | 0.3779% | 15.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00407 | 92.7% | -0.3777% | -15.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00208 | 172.2% | -0.3589% | -14.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00477 | 74.3% | -0.3546% | -14.5% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00707 | -48.4% | -0.3424% | -14.0% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00599 | 50.6% | -0.3031% | -12.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00436 | 67.9% | -0.2960% | -12.1% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | 0.00536 | -54.2% | -0.2904% | -11.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 3401% of the gross P&L (15% of the absolute contributions); top 10 names: 1264%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.60% against -0.04%).
- Against the market: long side -0.85% a year (Sharpe -0.41), short side 0.76% (Sharpe 0.36; positive = its names lagged the market); long share 979%. Raw: long 7.00%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -410% | 0.15% | 0.08 | 0.30 |
| mid | 1503% | -0.53% | -0.30 | 0.33 |
| high | -994% | 0.35% | 0.22 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.228% | 640.2% | 520 |
| AMC@2013-12-18 | AMC | -0.136% | 382.4% | 355 |
| VVUS@2004-01-02 | VVUS | -0.132% | 372.0% | 300 |
| AERI@2013-10-25 | AERI | -0.118% | 331.5% | 312 |
| ZGNX@2010-11-23 | ZGNX | -0.113% | 318.5% | 313 |
| AAVL@2014-07-31 | ADVM | -0.113% | 317.8% | 299 |
| CDIS@2004-01-02 | HLX | 0.107% | -299.8% | 596 |
| PENN@2004-01-02 | PENN | 0.098% | -275.7% | 705 |
| URI@2004-01-02 | URI | 0.096% | -271.3% | 904 |
| ERI@2014-09-22 | CZR | 0.089% | -251.3% | 388 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00843 | 172.2% | -1.4517% | 408.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01188 | 77.5% | -0.9210% | 259.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00548 | 134.8% | -0.7393% | 208.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00754 | 95.2% | -0.7182% | 202.2% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.01139 | -57.8% | -0.6579% | 185.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00869 | 74.6% | 0.6484% | -182.6% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.01052 | 57.0% | -0.5993% | 168.7% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00919 | -63.6% | -0.5850% | 164.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00623 | 92.7% | -0.5776% | 162.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00651 | 87.7% | -0.5709% | 160.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.05 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **16,172**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
