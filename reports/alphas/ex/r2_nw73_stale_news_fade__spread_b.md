# r2_nw73_stale_news_fade__spread_b

Post-hoc: as __spread with cut-offs 0.5 / 0.25.

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.88 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.72 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 95% / 31% / 27% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.68 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.35 | 0.39 |
| residual Sharpe after momentum and reversal | 0.88 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.66 |
| rank IC x 100 | -0.00 | 0.01 |
| IC t-stat | -0.00 | 0.30 |
| P&L t-stat, gross, unsmoothed | 1.08 | 1.23 |
| Sharpe, gross, best-net half-life | 0.71 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.72 | **0.88** | -0.00 | -0.12 | 0.03 |
| unsmoothed (h0) | 0.35 | 0.48 | -0.02 | -0.18 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | -0.01 | 0.05 | -0.01 | -0.01 | 0.16 | -0.01 | 0.09 | 0.04 | -0.07 | -0.05 | -0.06 | -0.03 | 0.05 | 0.04 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.87 | 0.35 | -8.36% | 9.67% | 76.7% |
| 2 | -0.97 | 0.60 | -3.03% | 4.65% | 36.9% |
| 5 | -0.55 | 0.72 | -1.30% | 2.76% | 21.9% |
| 10 | -0.31 | 0.71 | -0.61% | 1.76% | 13.9% |
| 20 | -0.08 | 0.71 | -0.15% | 1.12% | 8.9% |
| 40 | 0.07 | 0.69 | 0.11% | 0.78% | 6.2% |
| 60 | 0.16 | 0.71 | 0.27% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.02 | 0.03 | 0.03 | 0.04 | 0.03 | 0.03 | 0.02 | 0.01 | 0.00 | -0.01 | -0.03 | -0.05 | 0.03 | -0.01 | 0.03 | 0.00 | 0.07 | 0.01 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.25 | -1.27 | 0.72 | -1.70 | -0.18 | -0.83 |
| 2013 | -0.03 | 1.49 | -0.16 | -0.02 | -3.03 | 2.15 | 1.49 |
| 2014 | -0.06 | -0.68 | -2.34 | 0.57 | -2.76 | 0.26 | -0.46 |
| 2015 | 0.03 | 0.09 | -1.19 | 0.07 | -2.43 | -0.24 | -0.84 |
| 2016 | 0.03 | 0.32 | -0.81 | -0.90 | -3.17 | 0.65 | 0.04 |
| 2017 | -0.00 | 0.42 | -0.88 | 0.11 | -2.16 | 1.22 | 0.72 |
| 2018 | -0.12 | 0.64 | -0.66 | -0.00 | -2.31 | 0.82 | 0.31 |
| 2019 | -0.18 | 1.41 | 0.19 | -0.05 | -2.09 | 0.13 | -0.37 |
| 2020 | 0.26 | 1.27 | 0.14 | 1.07 | -0.55 | -0.17 | -0.72 |
| 2021 | 0.01 | 1.52 | 0.53 | 1.47 | -0.35 | 2.16 | 1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.72

- Top 1% of name-days: 95% of the gross P&L (31% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.63% against 1.71%).
- Against the market: long side 0.72% a year (Sharpe 0.31), short side 0.98% (Sharpe 0.42; positive = its names lagged the market); long share 42%. Raw: long 8.58%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.57% | 0.46 | 0.17 |
| mid | 29% | 0.50% | 0.31 | 0.29 |
| high | 37% | 0.64% | 0.40 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | 0.088% | 5.2% | 1739 |
| VIR@2019-10-11 | VIR | 0.081% | 4.7% | 247 |
| ROKU@2017-09-28 | ROKU | 0.080% | 4.7% | 818 |
| BKS@2004-01-02 | BKS | -0.079% | -4.6% | 1654 |
| ZONA@2004-01-02 | RPRX | 0.077% | 4.5% | 654 |
| AXSM@2015-11-19 | AXSM | 0.077% | 4.5% | 585 |
| AMC@2013-12-18 | AMC | 0.072% | 4.2% | 1406 |
| ARQL@2004-01-02 |  | 0.072% | 4.2% | 159 |
| NLNK@2011-11-11 | NLNK | -0.069% | -4.1% | 1048 |
| BLUE@2013-06-19 | BLUE | 0.068% | 4.0% | 1777 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00742 | -82.8% | -0.6144% | -3.6% | yes |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00719 | -84.5% | -0.6080% | -3.6% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00616 | 96.0% | -0.5914% | -3.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00515 | 106.0% | 0.5455% | 3.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00572 | 95.2% | 0.5451% | 3.2% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.02571 | -21.1% | 0.5413% | 3.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00727 | 74.3% | 0.5406% | 3.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00748 | 71.9% | -0.5382% | -3.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00438 | 121.7% | 0.5327% | 3.1% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | -0.01237 | 37.3% | -0.4618% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: 105% of the gross P&L (15% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.88% against 1.56%).
- Against the market: long side 0.49% a year (Sharpe 0.13), short side 1.07% (Sharpe 0.28; positive = its names lagged the market); long share 32%. Raw: long 8.34%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.25% | -0.11 | 0.16 |
| mid | 14% | 0.21% | 0.07 | 0.27 |
| high | 103% | 1.60% | 0.54 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 0.238% | 15.3% | 447 |
| AIMT@2015-08-06 | AIMT | -0.233% | -15.0% | 52 |
| ENDP@2004-01-02 | ENDP | -0.224% | -14.4% | 406 |
| TSLA@2010-06-29 | TSLA | 0.197% | 12.7% | 1348 |
| F@2004-01-02 | F | -0.175% | -11.2% | 1241 |
| BLUE@2013-06-19 | BLUE | 0.170% | 10.9% | 296 |
| GME@2004-01-02 | GME | -0.169% | -10.9% | 214 |
| ICPT@2012-10-11 | ICPT | 0.163% | 10.5% | 285 |
| ITEK@2015-02-18 | RCKT | 0.151% | 9.7% | 32 |
| MNTA@2004-06-22 | MNTA | -0.148% | -9.5% | 153 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.05806 | -38.4% | -2.2289% | -14.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.01202 | 171.6% | -2.0628% | -13.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01456 | 92.7% | -1.3498% | -8.7% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | 0.06944 | 18.7% | 1.2953% | 8.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.01186 | 95.2% | 1.1290% | 7.3% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.01313 | 83.4% | 1.0946% | 7.0% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | -0.02764 | -36.0% | 0.9943% | 6.4% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.04645 | 21.2% | -0.9853% | -6.3% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.01649 | -59.5% | -0.9816% | -6.3% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | 0.02695 | -35.8% | -0.9654% | -6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.04 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **84,191**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
