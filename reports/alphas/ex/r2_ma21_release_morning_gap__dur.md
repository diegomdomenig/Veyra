# r2_ma21_release_morning_gap__dur

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: the standard all-day exposure Bw(DUR) in place of the event exposure x TLT's overnight shock, orthogonal to e_on, hold 1 (catalogue doubt test).

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.77** |
| Sharpe, gross, unsmoothed | -0.47 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.65 / -0.52 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.76 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 13% / 18% |
| rank IC (1 session ahead), mean | -0.0056 |
| IC information ratio, annualised | -1.79 |
| IC t-stat (Newey-West, 10 lags) | -2.85 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0062 / -2.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.59 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 0.09% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.76 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | -0.47 | -0.54 |
| residual Sharpe after momentum and reversal | 0.65 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.78 |
| rank IC x 100 | -0.56 | -0.84 |
| IC t-stat | -2.85 | -3.19 |
| P&L t-stat, gross, unsmoothed | -1.59 | -1.70 |
| Sharpe, gross, best-net half-life | 0.77 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.36 |
| best-net half-life | 20 | 20 |
| style R² | 0.31 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.77 | **0.65** | 0.18 | 0.01 | 0.18 |
| unsmoothed (h0) | -0.47 | -0.52 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.18 | 0.24 | 0.08 | -0.05 | 0.11 | 0.38 | -0.03 | 0.32 | -0.02 | -0.24 | -0.26 | -0.32 | -0.24 | 0.26 | 0.31 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.67 | -0.47 | -4.68% | 4.21% | 33.4% |
| 2 | -2.19 | -0.33 | -3.69% | 2.99% | 23.8% |
| 5 | -1.55 | -0.35 | -3.06% | 2.16% | 17.1% |
| 10 | 0.01 | 0.67 | 0.01% | 1.01% | 8.0% |
| 20 | 0.24 | 0.77 | 0.46% | 0.75% | 6.0% |
| 40 | 0.22 | 0.66 | 0.43% | 0.59% | 4.7% |
| 60 | 0.20 | 0.61 | 0.39% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.56 | -0.44 | -0.04 | -0.19 | 0.15 | 0.01 | 0.04 | 0.45 | 0.06 | -0.29 | 0.14 | 0.01 | -0.01 | -0.06 | -0.28 | -0.05 | -0.37 | 0.04 | 0.11 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.52 | 0.42 | 0.38 | -6.38 | 1.52 | 0.42 |
| 2013 | -0.24 | 0.53 | -0.36 | 0.08 | -6.35 | 0.53 | -0.36 |
| 2014 | -0.88 | 1.40 | 0.54 | -1.07 | -7.80 | 1.40 | 0.54 |
| 2015 | 0.44 | 1.89 | 1.39 | 0.43 | -4.38 | 1.89 | 1.39 |
| 2016 | -1.55 | -0.86 | -1.69 | -1.10 | -5.94 | -0.86 | -1.69 |
| 2017 | -0.71 | 0.44 | -0.41 | 0.09 | -6.48 | 0.44 | -0.41 |
| 2018 | -0.50 | 1.48 | 0.93 | -0.27 | -6.33 | 1.48 | 0.93 |
| 2019 | -1.44 | 0.79 | 0.29 | -1.73 | -4.78 | 0.79 | 0.29 |
| 2020 | -0.49 | 2.24 | 1.97 | -0.40 | -2.89 | 2.24 | 1.97 |
| 2021 | -0.45 | -0.86 | -1.27 | -0.40 | -4.57 | -0.86 | -1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.77

- Top 1% of name-days: 50% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.44% against 1.47%).
- Against the market: long side 1.37% a year (Sharpe 1.27), short side 0.09% (Sharpe 0.06; positive = its names lagged the market); long share 94%. Raw: long 9.24%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.00 | 0.31 |
| mid | 28% | 0.41% | 0.44 | 0.33 |
| high | 72% | 1.06% | 0.98 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LPI@2011-12-15 | LPI | 0.112% | 7.6% | 1277 |
| AGEN@2004-01-02 | AGEN | -0.060% | -4.1% | 17 |
| NVAX@2004-01-02 | NVAX | 0.057% | 3.9% | 971 |
| ARWR@2004-09-03 | ARWR | 0.055% | 3.7% | 1107 |
| AGYS@2004-01-02 | AGYS | 0.054% | 3.7% | 440 |
| NBR@2004-01-02 | NBR | -0.054% | -3.7% | 2074 |
| EXEL@2004-01-02 | EXEL | 0.046% | 3.1% | 1644 |
| OSTK@2004-01-02 | OSTK | 0.045% | 3.1% | 2178 |
| ARNA@2004-01-02 | ARNA | 0.044% | 3.0% | 1614 |
| SM@2004-01-02 | SM | -0.042% | -2.9% | 2303 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-27 | LPI@2011-12-15 | LPI | 0.02427 | 12.9% | 0.3127% | 2.1% |  |
| 2016-12-15 | PIR@2004-01-02 | PIR | 0.00969 | 32.3% | 0.3124% | 2.1% |  |
| 2021-08-23 | LPI@2011-12-15 | LPI | 0.02428 | 12.5% | 0.3047% | 2.1% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.00737 | 37.5% | 0.2761% | 1.9% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00628 | 37.8% | -0.2374% | -1.6% |  |
| 2021-09-02 | LPI@2011-12-15 | LPI | 0.02443 | 9.1% | 0.2212% | 1.5% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | 0.00706 | 28.7% | 0.2027% | 1.4% |  |
| 2020-08-24 | NBR@2004-01-02 | NBR | 0.01066 | 17.8% | 0.1896% | 1.3% |  |
| 2020-08-18 | NBR@2004-01-02 | NBR | 0.01068 | -17.0% | -0.1816% | -1.2% |  |
| 2021-08-13 | LPI@2011-12-15 | LPI | 0.02494 | -7.1% | -0.1772% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.47

- Top 1% of name-days: -45% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -0.37% against -0.42%).
- Against the market: long side -0.25% a year (Sharpe -0.42), short side -0.16% (Sharpe -0.28; positive = its names lagged the market); long share 61%. Raw: long 0.75%, short -1.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | -0.07% | -0.22 | 0.06 |
| mid | 39% | -0.16% | -0.44 | 0.06 |
| high | 44% | -0.18% | -0.36 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.018% | 4.3% | 436 |
| CYTK@2004-04-29 | CYTK | -0.015% | 3.6% | 169 |
| MTDR@2012-02-02 | MTDR | -0.014% | 3.4% | 317 |
| WPXw@2011-12-12 | WPX | -0.014% | 3.4% | 311 |
| RRGB@2004-01-02 | RRGB | 0.012% | -2.8% | 479 |
| SPWRA@2008-09-30 | SPWR | 0.012% | -2.8% | 446 |
| CARA@2014-01-31 | CARA | -0.011% | 2.7% | 244 |
| ICPT@2012-10-11 | ICPT | -0.011% | 2.7% | 321 |
| RAD@2004-01-02 | RAD | 0.011% | -2.6% | 227 |
| WTW@2004-01-02 | WW | 0.011% | -2.5% | 459 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | SM@2004-01-02 | SM | 0.00195 | -61.3% | -0.1193% | 2.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00104 | 99.8% | -0.1034% | 2.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00122 | -84.5% | 0.1033% | -2.5% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00158 | -64.1% | -0.1011% | 2.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00130 | 60.8% | -0.0793% | 1.9% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00211 | 37.3% | 0.0789% | -1.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00060 | 119.6% | -0.0716% | 1.7% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00131 | 50.9% | -0.0664% | 1.6% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00098 | 64.9% | -0.0636% | 1.5% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | 0.00094 | -62.3% | -0.0584% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.46 | -0.81 |

## Trials

Trials in this window, every evaluation counted: **41,666**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
