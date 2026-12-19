# r2_al32_trial_ph3_start__d42

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held from 42 to 104 sessions after the registration.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.63 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 126% / 14% / 129% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | -0.0072 / -1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 2.06% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.02% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.52 | 0.21 |
| residual Sharpe after momentum and reversal | 0.63 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.35 |
| rank IC x 100 | 0.20 | 1.05 |
| IC t-stat | 1.22 | 3.31 |
| P&L t-stat, gross, unsmoothed | 1.78 | 0.68 |
| Sharpe, gross, best-net half-life | 0.56 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.63** | -0.06 | -0.08 | 0.01 |
| unsmoothed (h0) | 0.52 | 0.59 | -0.09 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | -0.05 | -0.01 | 0.07 | -0.02 | -0.07 | 0.11 | -0.02 | -0.01 | -0.04 | -0.04 | 0.04 | -0.05 | -0.00 | 0.03 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.35 | 0.52 | 1.79% | 0.68% | 5.4% |
| 2 | 0.33 | 0.48 | 1.69% | 0.53% | 4.2% |
| 5 | 0.27 | 0.41 | 1.38% | 0.48% | 3.8% |
| 10 | 0.26 | 0.40 | 1.33% | 0.44% | 3.5% |
| 20 | 0.34 | 0.48 | 1.69% | 0.41% | 3.3% |
| 40 | 0.41 | 0.54 | 1.97% | 0.38% | 3.0% |
| 60 | 0.43 | 0.56 | 2.06% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.23 | 0.22 | 0.20 | 0.18 | 0.12 | 0.12 | 0.08 | 0.05 | 0.08 | 0.08 | 0.07 | 0.06 | 0.01 | 0.04 | 0.07 | 0.09 | 0.11 | 0.13 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.19 | 0.06 | 0.63 | 0.47 | 0.19 | 0.06 |
| 2013 | 0.43 | 1.27 | 1.15 | 0.87 | 0.70 | 1.27 | 1.15 |
| 2014 | -0.08 | 0.30 | 0.17 | -0.36 | -0.55 | 0.30 | 0.17 |
| 2015 | -0.66 | 1.70 | 1.57 | 1.54 | 1.35 | 1.70 | 1.57 |
| 2016 | 0.60 | -0.16 | -0.30 | -0.16 | -0.33 | -0.16 | -0.30 |
| 2017 | -0.02 | -0.05 | -0.19 | -0.95 | -1.15 | -0.05 | -0.19 |
| 2018 | 0.41 | 2.10 | 1.95 | 1.71 | 1.52 | 2.10 | 1.95 |
| 2019 | 0.57 | 0.33 | 0.19 | 1.15 | 0.95 | 0.33 | 0.19 |
| 2020 | -0.39 | -0.36 | -0.46 | -1.04 | -1.20 | -0.36 | -0.46 |
| 2021 | 1.00 | 0.55 | 0.44 | 1.75 | 1.59 | 0.55 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: 126% of the gross P&L (14% of the absolute contributions); top 10 names: 129%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 2.48% against 2.67%).
- Against the market: long side 3.02% a year (Sharpe 0.38), short side -0.33% (Sharpe -0.05; positive = its names lagged the market); long share 112%. Raw: long 10.87%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 1.68% | 0.50 | 0.22 |
| mid | 10% | 0.27% | 0.09 | 0.27 |
| high | 27% | 0.73% | 0.27 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GILD@2004-01-02 | GILD | 0.424% | 15.8% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.422% | 15.8% | 695 |
| LLY@2004-01-02 | LLY | 0.405% | 15.1% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.397% | 14.9% | 1595 |
| JAZZ@2007-06-01 | JAZZ | 0.381% | 14.2% | 2517 |
| AMGN@2004-01-02 | AMGN | 0.310% | 11.6% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.300% | 11.2% | 1742 |
| MED@2004-01-02 | MED | 0.275% | 10.3% | 1738 |
| ABBVw@2012-12-10 | ABBV | 0.272% | 10.2% | 2035 |
| CELG@2004-01-02 |  | 0.261% | 9.7% | 1992 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01382 | 230.9% | 3.1914% | 11.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.03329 | 86.9% | 2.8918% | 10.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.03693 | 76.3% | 2.8192% | 10.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00713 | 295.4% | -2.1065% | -7.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02666 | 70.5% | 1.8806% | 7.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01353 | 121.7% | 1.6461% | 6.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00689 | 199.7% | -1.3758% | -5.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.01375 | 97.6% | 1.3423% | 5.0% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.01630 | -73.5% | -1.1982% | -4.5% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.01550 | 74.3% | 1.1519% | 4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: 200% of the gross P&L (16% of the absolute contributions); top 10 names: 93%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 2.48% against 2.72%).
- Against the market: long side 2.69% a year (Sharpe 0.32), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 10.57%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.95% | 0.59 | 0.21 |
| mid | 13% | 0.36% | 0.11 | 0.28 |
| high | 15% | 0.41% | 0.13 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCRX@2011-02-03 | PCRX | 0.358% | 13.2% | 2347 |
| GILD@2004-01-02 | GILD | 0.329% | 12.1% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.327% | 12.0% | 695 |
| LLY@2004-01-02 | LLY | 0.322% | 11.9% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.320% | 11.8% | 2245 |
| SGEN@2004-01-02 | SGEN | -0.310% | -11.4% | 2517 |
| PCYC@2004-01-02 |  | 0.309% | 11.4% | 857 |
| JAZZ@2007-06-01 | JAZZ | 0.305% | 11.2% | 2517 |
| VIR@2019-10-11 | VIR | 0.301% | 11.1% | 315 |
| VRTX@2004-01-02 | VRTX | 0.266% | 9.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.03437 | 97.6% | 3.3557% | 12.4% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.03176 | 76.3% | 2.4245% | 8.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.02550 | 86.9% | 2.2149% | 8.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02804 | 70.5% | 1.9784% | 7.3% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03016 | -63.6% | -1.9180% | -7.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00526 | 295.4% | -1.5548% | -5.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01998 | 74.1% | 1.4814% | 5.5% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.01866 | 74.3% | 1.3867% | 5.1% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.02866 | 40.9% | 1.1720% | 4.3% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.01850 | 63.2% | 1.1698% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.41 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **78,374**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
