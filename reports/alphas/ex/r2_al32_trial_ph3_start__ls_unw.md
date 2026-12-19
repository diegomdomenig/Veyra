# r2_al32_trial_ph3_start__ls_unw

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1, held 63 sessions; control group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.83 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.78 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 112% / 12% / 30% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.37 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 72% |
| event IC (scored names only), mean / t-stat | -0.0017 / -0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.68 |
| Sharpe, net, traded one session later | 0.71 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 3.91% |
| daily turnover | 3.5% |
| cost-model cost a year | 2.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.26% / 1.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.54.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.32 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.60 | 0.19 |
| residual Sharpe after momentum and reversal | 0.83 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.43 |
| rank IC x 100 | 0.08 | 0.98 |
| IC t-stat | 0.37 | 3.07 |
| P&L t-stat, gross, unsmoothed | 1.83 | 0.62 |
| Sharpe, gross, best-net half-life | 0.80 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.25 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.80 | **0.83** | 0.02 | -0.07 | 0.00 |
| unsmoothed (h0) | 0.60 | 0.64 | -0.03 | -0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | -0.03 | -0.06 | 0.09 | 0.00 | 0.01 | 0.06 | -0.00 | -0.02 | -0.03 | -0.01 | 0.02 | -0.04 | -0.03 | 0.02 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 0.60 | 2.37% | 0.80% | 6.3% |
| 2 | 0.47 | 0.62 | 2.73% | 0.61% | 4.8% |
| 5 | 0.48 | 0.61 | 2.76% | 0.54% | 4.3% |
| 10 | 0.52 | 0.65 | 2.99% | 0.50% | 4.0% |
| 20 | 0.60 | 0.72 | 3.43% | 0.47% | 3.7% |
| 40 | 0.68 | 0.80 | 3.91% | 0.44% | 3.5% |
| 60 | 0.65 | 0.77 | 3.79% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.12 | 0.10 | 0.11 | 0.12 | 0.11 | 0.12 | 0.05 | 0.06 | 0.05 | -0.01 | -0.05 | -0.00 | -0.05 | -0.07 | -0.03 | -0.04 | -0.08 | -0.05 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 0.68 | 0.55 | 0.31 | 0.07 | 0.68 | 0.55 |
| 2013 | 0.31 | 0.67 | 0.55 | 0.75 | 0.55 | 0.67 | 0.55 |
| 2014 | -0.65 | -1.10 | -1.20 | -0.46 | -0.63 | -1.10 | -1.20 |
| 2015 | 0.28 | 1.28 | 1.14 | 0.32 | 0.08 | 1.28 | 1.14 |
| 2016 | 0.08 | 0.24 | 0.10 | -0.35 | -0.53 | 0.24 | 0.10 |
| 2017 | -1.19 | -0.33 | -0.45 | -0.36 | -0.52 | -0.33 | -0.45 |
| 2018 | 0.71 | 2.57 | 2.45 | 1.99 | 1.80 | 2.57 | 2.45 |
| 2019 | 0.57 | 1.80 | 1.70 | 1.68 | 1.51 | 1.80 | 1.70 |
| 2020 | 0.09 | -0.09 | -0.20 | 0.38 | 0.20 | -0.09 | -0.20 |
| 2021 | 0.02 | 2.23 | 2.12 | 1.55 | 1.40 | 2.23 | 2.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.80

- Top 1% of name-days: 112% of the gross P&L (12% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 4.03% against 4.60%).
- Against the market: long side 3.26% a year (Sharpe 0.37), short side 1.32% (Sharpe 0.16; positive = its names lagged the market); long share 71%. Raw: long 11.13%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 2.37% | 0.57 | 0.21 |
| mid | 27% | 1.26% | 0.32 | 0.27 |
| high | 21% | 0.97% | 0.29 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.745% | 16.2% | 695 |
| LLY@2004-01-02 | LLY | 0.518% | 11.3% | 2517 |
| GILD@2004-01-02 | GILD | 0.482% | 10.5% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.468% | 10.2% | 1492 |
| PG@2004-01-02 | PG | -0.458% | -10.0% | 1503 |
| PCYC@2004-01-02 |  | 0.421% | 9.2% | 857 |
| AVII@2004-01-02 | SRPT | -0.416% | -9.1% | 1824 |
| ABT@2004-01-02 | ABT | -0.404% | -8.8% | 2517 |
| MNK@2013-07-01 | MNK | 0.390% | 8.5% | 1302 |
| SGEN@2004-01-02 | SGEN | -0.382% | -8.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.02942 | 101.1% | 2.9746% | 6.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00912 | 295.4% | -2.6935% | -5.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.03601 | 70.5% | 2.5406% | 5.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00856 | 230.9% | 1.9773% | 4.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02665 | 74.1% | 1.9761% | 4.3% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.02536 | -66.0% | 1.6735% | 3.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.01884 | 86.9% | 1.6368% | 3.6% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.02409 | -63.6% | -1.5322% | -3.3% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.03103 | 49.0% | 1.5193% | 3.3% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.03295 | 40.9% | 1.3473% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 113% of the gross P&L (12% of the absolute contributions); top 10 names: 107%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 3.78% against 3.42%).
- Against the market: long side 2.40% a year (Sharpe 0.27), short side 0.97% (Sharpe 0.12; positive = its names lagged the market); long share 71%. Raw: long 10.27%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.58% | 0.42 | 0.19 |
| mid | 16% | 0.55% | 0.14 | 0.27 |
| high | 38% | 1.29% | 0.37 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.557% | 16.3% | 695 |
| ESPR@2013-06-26 | ESPR | 0.556% | 16.3% | 1458 |
| VNDA@2006-04-12 | VNDA | 0.530% | 15.5% | 2098 |
| PCYC@2004-01-02 |  | 0.440% | 12.9% | 783 |
| OPK@2007-06-13 | OPK | 0.415% | 12.1% | 1321 |
| MNK@2013-07-01 | MNK | 0.412% | 12.0% | 1302 |
| LLY@2004-01-02 | LLY | 0.393% | 11.5% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.358% | 10.5% | 2035 |
| ABT@2004-01-02 | ABT | -0.340% | -9.9% | 2517 |
| AKBA@2014-03-20 | AKBA | 0.334% | 9.8% | 168 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01017 | 295.4% | -3.0060% | -8.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.02278 | 101.1% | 2.3032% | 6.7% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03452 | -63.6% | -2.1953% | -6.4% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.03158 | 61.9% | 1.9548% | 5.7% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.02708 | -71.0% | -1.9228% | -5.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02483 | 74.1% | 1.8412% | 5.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02434 | 70.5% | 1.7170% | 5.0% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.02210 | -75.5% | -1.6684% | -4.9% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.02669 | 55.4% | -1.4774% | -4.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01526 | 95.9% | 1.4641% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **79,011**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
