# r2_fl31_voluntary_disclosure_abnormal__sil_raw

FL31 silence without the habit: -min(sessions since the firm's last voluntary 8-K, 252), ranked only among firms with 6+ voluntary 8-Ks on rows t-504 .. t-1 (others neutral).

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.05 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.04 / -0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 252% / 16% / 348% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.90 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -0.85% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.78% / 0.70% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.12 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.28 | -0.41 |
| residual Sharpe after momentum and reversal | -0.05 | -0.14 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | -0.12 |
| rank IC x 100 | -0.00 | -0.02 |
| IC t-stat | -0.00 | -0.46 |
| P&L t-stat, gross, unsmoothed | -0.90 | -1.34 |
| Sharpe, gross, best-net half-life | -0.05 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.60 |
| best-net half-life | 20 | 20 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.05 | **-0.05** | 0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.28 | -0.25 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | 0.00 | -0.01 | -0.00 | -0.08 | 0.00 | -0.03 | -0.04 | 0.07 | 0.02 | -0.01 | -0.00 | -0.02 | -0.01 | 0.02 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.34 | -0.28 | -2.06% | 1.38% | 10.9% |
| 2 | -0.97 | -0.16 | -1.45% | 0.97% | 7.7% |
| 5 | -0.79 | -0.09 | -1.18% | 0.78% | 6.2% |
| 10 | -0.64 | -0.05 | -0.97% | 0.65% | 5.2% |
| 20 | -0.54 | -0.05 | -0.85% | 0.52% | 4.2% |
| 40 | -0.55 | -0.14 | -0.89% | 0.42% | 3.3% |
| 60 | -0.58 | -0.20 | -0.94% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.02 | 0.02 | 0.01 | 0.01 | 0.01 | -0.00 | -0.01 | -0.03 | -0.01 | -0.02 | -0.02 | -0.01 | -0.02 | -0.03 | -0.01 | -0.02 | -0.02 | -0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.28 | -0.34 | -0.27 | -1.50 | 0.21 | -0.29 |
| 2013 | 0.09 | 0.62 | -0.07 | 0.05 | -1.26 | 0.62 | 0.03 |
| 2014 | -0.06 | -0.76 | -1.47 | -1.73 | -3.01 | -0.49 | -1.09 |
| 2015 | -0.04 | -1.20 | -1.82 | -0.53 | -1.63 | -1.41 | -1.94 |
| 2016 | 0.03 | 0.36 | -0.19 | 0.41 | -0.63 | 0.49 | 0.02 |
| 2017 | -0.08 | -0.00 | -0.66 | -0.30 | -1.48 | 0.05 | -0.50 |
| 2018 | 0.00 | 0.61 | 0.05 | -0.25 | -1.24 | 0.69 | 0.21 |
| 2019 | -0.05 | 0.62 | -0.04 | 0.41 | -0.65 | 0.53 | -0.04 |
| 2020 | -0.19 | -1.04 | -1.59 | -1.24 | -2.16 | -0.94 | -1.37 |
| 2021 | 0.16 | 0.17 | -0.31 | 0.48 | -0.33 | 0.04 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.05

- Top 1% of name-days: 252% of the gross P&L (16% of the absolute contributions); top 10 names: 348%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.06% against -0.07%).
- Against the market: long side -0.78% a year (Sharpe -0.53), short side 0.71% (Sharpe 0.47; positive = its names lagged the market); long share 1109%. Raw: long 7.08%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -417% | 0.30% | 0.30 | 0.29 |
| mid | 339% | -0.24% | -0.22 | 0.32 |
| high | 178% | -0.13% | -0.13 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.082% | 114.6% | 2200 |
| VIA.B@2004-01-02 | VIAC | 0.073% | -102.2% | 2333 |
| AMC@2013-12-18 | AMC | -0.069% | 97.1% | 1305 |
| ATI@2004-01-02 | ATI | -0.067% | 94.0% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.059% | -82.3% | 695 |
| OMI@2004-01-02 | OMI | 0.058% | -80.9% | 506 |
| ALNY@2004-05-28 | ALNY | -0.057% | 79.9% | 2484 |
| DAR@2004-01-02 | DAR | -0.055% | 77.1% | 2517 |
| CRC@2014-12-01 | CRC | -0.055% | 77.0% | 864 |
| JUNO@2014-12-19 |  | -0.053% | 74.4% | 315 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00299 | 199.7% | 0.5970% | -83.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00296 | 171.6% | -0.5075% | 71.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00213 | 134.8% | -0.2878% | 40.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00265 | 98.0% | 0.2600% | -36.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00359 | 71.9% | -0.2583% | 36.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00267 | 95.2% | -0.2544% | 35.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00261 | 92.4% | -0.2411% | 33.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00270 | 86.9% | 0.2346% | -32.8% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00286 | 80.4% | -0.2300% | 32.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00233 | 97.6% | -0.2277% | 31.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: 3% of the gross P&L (12% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.39% against -0.43%).
- Against the market: long side -1.13% a year (Sharpe -0.75), short side 0.69% (Sharpe 0.47; positive = its names lagged the market); long share 258%. Raw: long 6.74%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | 0.18% | 0.17 | 0.29 |
| mid | 120% | -0.52% | -0.48 | 0.32 |
| high | 21% | -0.09% | -0.09 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.094% | -21.8% | 713 |
| VIA.B@2004-01-02 | VIAC | 0.077% | -18.0% | 884 |
| EVH@2015-06-05 | EVH | -0.064% | 14.9% | 1058 |
| NLNK@2011-11-11 | NLNK | -0.064% | 14.9% | 1049 |
| AMC@2013-12-18 | AMC | -0.060% | 14.0% | 1305 |
| SM@2004-01-02 | SM | 0.059% | -13.8% | 2307 |
| ATI@2004-01-02 | ATI | -0.058% | 13.4% | 2290 |
| X@2004-01-02 | X | 0.056% | -13.0% | 1415 |
| CCXI@2012-02-08 | CCXI | 0.054% | -12.5% | 437 |
| ESPR@2013-06-26 | ESPR | 0.051% | -11.9% | 1599 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00308 | 230.9% | 0.7111% | -16.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00237 | 199.7% | 0.4727% | -11.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00227 | 171.6% | -0.3901% | 9.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00154 | 193.5% | -0.2984% | 7.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00155 | 172.2% | -0.2677% | 6.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00270 | 95.2% | -0.2573% | 6.0% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00337 | 71.9% | 0.2421% | -5.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00243 | 96.0% | 0.2335% | -5.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00264 | -85.4% | -0.2255% | 5.3% | yes |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00290 | 76.6% | -0.2223% | 5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.02 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **32,734**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
