# r2_pa1_etf_resid_s__r2hi

PA1 only where the best-fit (SPY, ETF) R^2 is above 0.4: names an ETF can really hedge.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.64 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.93 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 16% / 4% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.85 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 6.1% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.33% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.92 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.77 | 0.82 |
| residual Sharpe after momentum and reversal | 0.64 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.93 |
| rank IC x 100 | 0.13 | 0.18 |
| IC t-stat | 1.63 | 2.08 |
| P&L t-stat, gross, unsmoothed | 1.85 | 2.13 |
| Sharpe, gross, best-net half-life | 0.75 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.29 |
| best-net half-life | 40 | 40 |
| style R² | 0.25 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.92 | **0.64** | -0.02 | 0.28 | 0.29 |
| unsmoothed (h0) | 0.77 | 0.31 | 0.02 | 0.47 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.25 | 0.02 | -0.08 | 0.02 | 0.22 | -0.24 | -0.32 | -0.03 | -0.18 | 0.07 | 0.18 | 0.15 | 0.04 | -0.03 | 0.25 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | 0.77 | -2.34% | 3.99% | 31.6% |
| 2 | -0.11 | 0.89 | -0.24% | 1.93% | 15.3% |
| 5 | 0.10 | 0.92 | 0.20% | 1.39% | 11.0% |
| 10 | 0.14 | 0.86 | 0.26% | 1.12% | 8.9% |
| 20 | 0.17 | 0.81 | 0.31% | 0.93% | 7.4% |
| 40 | 0.18 | 0.75 | 0.31% | 0.77% | 6.1% |
| 60 | 0.15 | 0.67 | 0.26% | 0.70% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.14 | 0.15 | 0.12 | 0.13 | 0.14 | 0.12 | 0.09 | 0.04 | 0.07 | 0.08 | 0.08 | 0.09 | 0.06 | 0.08 | 0.08 | 0.07 | 0.04 | 0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.44 | 0.08 | 2.03 | -1.55 | 1.47 | 0.77 |
| 2013 | 0.13 | -0.15 | -1.56 | 0.63 | -3.06 | -0.15 | -1.10 |
| 2014 | 0.17 | -0.82 | -1.76 | -1.17 | -3.41 | -1.57 | -2.07 |
| 2015 | 0.12 | 0.08 | -1.08 | 1.10 | -1.61 | -0.25 | -0.87 |
| 2016 | 0.09 | 1.01 | -0.02 | 0.51 | -1.92 | 1.43 | 0.76 |
| 2017 | -0.08 | 0.17 | -0.93 | -0.42 | -3.20 | 0.87 | 0.23 |
| 2018 | 0.10 | 0.66 | -0.44 | 0.99 | -1.90 | 0.05 | -0.64 |
| 2019 | -0.08 | 2.23 | 1.14 | 0.13 | -2.43 | 2.41 | 1.73 |
| 2020 | 0.27 | 1.90 | 1.50 | 1.82 | 1.09 | 1.82 | 1.46 |
| 2021 | 0.39 | 2.12 | 1.18 | 1.62 | -0.52 | 1.25 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.92

- Top 1% of name-days: 59% of the gross P&L (16% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.80% against 1.83%).
- Against the market: long side 1.02% a year (Sharpe 0.50), short side 0.82% (Sharpe 0.42; positive = its names lagged the market); long share 55%. Raw: long 8.87%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.35% | 0.37 | 0.26 |
| mid | 45% | 0.82% | 0.84 | 0.32 |
| high | 36% | 0.65% | 0.53 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.059% | -3.2% | 2517 |
| HP@2004-01-02 | HP | 0.051% | 2.8% | 2517 |
| PETD@2004-01-02 | PDCE | 0.047% | 2.6% | 2517 |
| QEPw@2010-06-16 | QEP | 0.045% | 2.5% | 1907 |
| FOLD@2007-05-31 | FOLD | -0.043% | -2.3% | 1599 |
| IDIX@2004-07-22 |  | -0.041% | -2.3% | 106 |
| WLL@2004-01-02 | WLL | -0.040% | -2.2% | 2078 |
| TMSTw@2014-06-19 | TMST | 0.039% | 2.1% | 1156 |
| MDR@2004-01-02 | MDR | 0.038% | 2.1% | 1576 |
| UCO@2004-01-02 | AROC | 0.037% | 2.0% | 2011 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00171 | 229.0% | -0.3905% | -2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00199 | 170.8% | 0.3401% | 1.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00224 | 92.6% | -0.2073% | -1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00182 | 112.2% | -0.2040% | -1.1% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00232 | 80.4% | 0.1865% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00105 | 171.6% | 0.1796% | 1.0% |  |
| 2017-11-07 | FPRX@2013-09-18 | FPRX | -0.00426 | -40.9% | 0.1741% | 1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00159 | 108.0% | -0.1722% | -0.9% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00313 | 51.7% | 0.1616% | 0.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00220 | 68.1% | -0.1494% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.91% against 1.90%).
- Against the market: long side 1.02% a year (Sharpe 0.47), short side 0.88% (Sharpe 0.41; positive = its names lagged the market); long share 54%. Raw: long 8.88%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.50% | 0.48 | 0.26 |
| mid | 36% | 0.69% | 0.58 | 0.32 |
| high | 37% | 0.70% | 0.52 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.053% | -2.8% | 2496 |
| WOR@2004-01-02 | WOR | -0.047% | -2.5% | 2262 |
| AHC@2004-01-02 | HES | 0.046% | 2.4% | 2512 |
| OAS@2010-06-17 | OAS | -0.045% | -2.4% | 1817 |
| HP@2004-01-02 | HP | 0.044% | 2.3% | 2512 |
| SPN@2004-01-02 | SPN | 0.044% | 2.3% | 1758 |
| QEPw@2010-06-16 | QEP | 0.042% | 2.2% | 1822 |
| MTX@2004-01-02 | MTX | -0.041% | -2.1% | 2298 |
| DSW@2005-06-29 | DBI | 0.040% | 2.1% | 1169 |
| ITMN@2004-01-02 | ITMN | 0.039% | 2.1% | 470 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00233 | 170.8% | 0.3984% | 2.1% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00153 | 229.0% | -0.3504% | -1.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00223 | 121.7% | 0.2713% | 1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00216 | 112.2% | -0.2421% | -1.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00265 | 89.7% | -0.2376% | -1.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00208 | 92.6% | -0.1930% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00107 | 171.6% | 0.1829% | 1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00162 | 108.0% | -0.1747% | -0.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00193 | 85.3% | -0.1649% | -0.9% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00318 | 51.7% | 0.1645% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.09 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **1,066**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
