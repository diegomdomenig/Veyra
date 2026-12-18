# r2_fc10_cash_vs_accrual_growth__accr_neg

Diagnostic, the complement of __accr: -SUR((ni - cfo) / A1) where net income fell on the year, names outside at 0.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.60 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.49 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 109% / 17% / 8% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.39 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 2.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / 0.35% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.58 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.37 | 0.29 |
| residual Sharpe after momentum and reversal | 0.60 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.55 |
| rank IC x 100 | 0.10 | 0.09 |
| IC t-stat | 2.39 | 2.13 |
| P&L t-stat, gross, unsmoothed | 1.19 | 0.93 |
| Sharpe, gross, best-net half-life | 0.52 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.53 | **0.60** | -0.05 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.37 | 0.37 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.07 | -0.10 | 0.01 | -0.02 | -0.07 | -0.13 | 0.02 | -0.20 | 0.01 | 0.13 | 0.13 | 0.11 | 0.16 | -0.13 | 0.07 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.37 | -0.75% | 1.16% | 9.2% |
| 2 | -0.51 | 0.10 | -0.88% | 0.80% | 6.4% |
| 5 | -0.41 | 0.11 | -0.71% | 0.64% | 5.1% |
| 10 | -0.26 | 0.21 | -0.44% | 0.55% | 4.4% |
| 20 | -0.07 | 0.38 | -0.11% | 0.47% | 3.7% |
| 40 | 0.11 | 0.53 | 0.17% | 0.40% | 3.2% |
| 60 | 0.12 | 0.52 | 0.18% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.06 | 0.05 | 0.05 | 0.03 | 0.02 | 0.05 | 0.04 | 0.05 | 0.05 | 0.05 | 0.06 | 0.08 | 0.09 | 0.08 | 0.07 | 0.07 | 0.06 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 2.00 | 1.66 | 0.36 | -0.27 | 2.17 | 1.84 |
| 2013 | 0.48 | 1.65 | 1.09 | 2.68 | 1.69 | 1.89 | 1.34 |
| 2014 | 0.07 | -0.27 | -0.78 | -0.29 | -1.18 | -0.23 | -0.71 |
| 2015 | 0.05 | -0.04 | -0.53 | 0.49 | -0.43 | -0.00 | -0.48 |
| 2016 | 0.38 | 1.63 | 1.15 | 2.20 | 1.36 | 1.58 | 1.12 |
| 2017 | 0.02 | 1.49 | 1.03 | 2.11 | 1.12 | 1.17 | 0.72 |
| 2018 | 0.13 | 0.28 | -0.14 | -0.18 | -0.94 | 0.32 | -0.09 |
| 2019 | -0.03 | 0.07 | -0.34 | -0.22 | -1.13 | 0.07 | -0.32 |
| 2020 | -0.22 | -2.18 | -2.55 | -2.30 | -2.98 | -2.11 | -2.46 |
| 2021 | 0.09 | 1.62 | 1.23 | 0.43 | -0.25 | 1.46 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.53

- Top 1% of name-days: 109% of the gross P&L (17% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.72% against 0.82%).
- Against the market: long side 0.48% a year (Sharpe 0.30), short side 0.34% (Sharpe 0.23; positive = its names lagged the market); long share 59%. Raw: long 8.35%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.04% | 0.04 | 0.31 |
| mid | 74% | 0.61% | 0.61 | 0.31 |
| high | 20% | 0.17% | 0.18 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | -0.099% | -12.0% | 109 |
| LNC@2004-01-02 | LNC | -0.058% | -7.1% | 2517 |
| TNDM@2013-11-14 | TNDM | 0.057% | 6.9% | 903 |
| ARO@2004-01-02 | ARO | 0.056% | 6.8% | 585 |
| AMHC@2004-01-02 | TVTY | 0.054% | 6.5% | 2114 |
| ESI@2004-01-02 | ESI | 0.053% | 6.4% | 653 |
| ESPR@2013-06-26 | ESPR | 0.050% | 6.0% | 1612 |
| CLR@2007-05-15 | CLR | -0.048% | -5.9% | 2301 |
| BCEI@2011-12-15 |  | 0.048% | 5.8% | 792 |
| SIG@2004-11-16 | SIG | -0.047% | -5.7% | 2099 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00245 | 151.2% | 0.3707% | 4.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00386 | 96.0% | 0.3706% | 4.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00282 | 121.7% | 0.3433% | 4.2% |  |
| 2012-05-11 | MDR@2004-01-02 | MDR | -0.01787 | 15.0% | -0.2674% | -3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00138 | 168.1% | 0.2325% | 2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00073 | 295.4% | -0.2166% | -2.6% |  |
| 2012-08-02 | FSLR@2006-11-17 | FSLR | 0.01015 | 21.1% | 0.2147% | 2.6% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00281 | -73.9% | 0.2078% | 2.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00142 | 145.0% | -0.2055% | -2.5% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | 0.01098 | 18.5% | 0.2036% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 7% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.62% against 0.66%).
- Against the market: long side 0.55% a year (Sharpe 0.28), short side 0.10% (Sharpe 0.05; positive = its names lagged the market); long share 84%. Raw: long 8.41%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.35% | 0.31 | 0.32 |
| mid | 2% | 0.01% | 0.01 | 0.32 |
| high | 45% | 0.30% | 0.26 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | -0.141% | -21.3% | 106 |
| NVAX@2004-01-02 | NVAX | 0.108% | 16.3% | 716 |
| CLF@2004-01-02 | CLF | -0.073% | -11.1% | 1171 |
| FSLR@2006-11-17 | FSLR | -0.073% | -11.1% | 1060 |
| CCXI@2012-02-08 | CCXI | 0.069% | 10.5% | 327 |
| ANR@2005-02-15 | ANR | 0.069% | 10.3% | 371 |
| KNDI@2008-03-18 | KNDI | 0.068% | 10.3% | 603 |
| INSM@2004-01-02 | INSM | 0.061% | 9.2% | 1531 |
| BID@2004-01-02 |  | -0.059% | -8.9% | 1004 |
| CONN@2004-01-02 | CONN | 0.055% | 8.4% | 551 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00497 | 96.0% | 0.4774% | 7.2% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | 0.02552 | 18.5% | 0.4732% | 7.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00353 | 114.4% | 0.4040% | 6.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00238 | 168.1% | 0.3996% | 6.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00259 | 151.2% | 0.3913% | 5.9% |  |
| 2012-02-16 | WDC@2004-01-02 | WDC | -0.05169 | 6.0% | -0.3091% | -4.7% |  |
| 2012-07-24 | DV@2004-01-02 | DV | -0.01163 | -24.5% | 0.2854% | 4.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00277 | 95.9% | -0.2655% | -4.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00154 | 171.6% | -0.2648% | -4.0% |  |
| 2012-03-28 | PNR@2004-01-02 | PNR | 0.01723 | 15.1% | 0.2594% | 3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.07 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **48,862**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
