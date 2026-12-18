# r2_al32_trial_ph3_start__h126

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held 126 sessions.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.58 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.61 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 161% / 14% / 76% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.49 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 80% |
| event IC (scored names only), mean / t-stat | -0.0081 / -1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 2.08% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.09% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.37 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.43 | 0.21 |
| residual Sharpe after momentum and reversal | 0.58 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.50 |
| rank IC x 100 | 0.41 | 0.92 |
| IC t-stat | 2.49 | 3.49 |
| P&L t-stat, gross, unsmoothed | 1.40 | 0.68 |
| Sharpe, gross, best-net half-life | 0.53 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.28 |
| best-net half-life | 20 | 20 |
| style R² | 0.02 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.53 | **0.58** | -0.04 | -0.06 | 0.00 |
| unsmoothed (h0) | 0.43 | 0.45 | -0.03 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | -0.03 | 0.02 | 0.03 | 0.01 | -0.04 | 0.09 | 0.01 | -0.02 | -0.06 | -0.04 | 0.02 | -0.04 | 0.01 | 0.02 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.43 | 1.41% | 0.54% | 4.2% |
| 2 | 0.28 | 0.42 | 1.44% | 0.45% | 3.6% |
| 5 | 0.31 | 0.44 | 1.58% | 0.42% | 3.3% |
| 10 | 0.37 | 0.49 | 1.86% | 0.40% | 3.2% |
| 20 | 0.41 | 0.53 | 2.08% | 0.39% | 3.1% |
| 40 | 0.40 | 0.52 | 2.04% | 0.38% | 3.0% |
| 60 | 0.40 | 0.52 | 2.03% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.42 | 0.41 | 0.40 | 0.40 | 0.36 | 0.36 | 0.31 | 0.31 | 0.34 | 0.34 | 0.35 | 0.35 | 0.33 | 0.35 | 0.34 | 0.34 | 0.33 | 0.32 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 0.83 | 0.71 | 0.93 | 0.78 | 0.83 | 0.71 |
| 2013 | 1.42 | 2.25 | 2.12 | 1.93 | 1.78 | 2.25 | 2.12 |
| 2014 | 0.35 | -0.08 | -0.21 | -0.10 | -0.26 | -0.08 | -0.21 |
| 2015 | 0.17 | 1.43 | 1.29 | 0.92 | 0.75 | 1.43 | 1.29 |
| 2016 | -0.16 | -1.02 | -1.17 | -1.43 | -1.61 | -1.02 | -1.17 |
| 2017 | -0.45 | -1.11 | -1.24 | -0.89 | -1.05 | -1.11 | -1.24 |
| 2018 | 0.82 | 1.96 | 1.82 | 1.55 | 1.38 | 1.96 | 1.82 |
| 2019 | 0.68 | 0.60 | 0.46 | 1.27 | 1.11 | 0.60 | 0.46 |
| 2020 | -0.27 | -0.20 | -0.31 | -0.78 | -0.92 | -0.20 | -0.31 |
| 2021 | 1.19 | 0.85 | 0.74 | 0.96 | 0.83 | 0.85 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.53

- Top 1% of name-days: 161% of the gross P&L (14% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 2.66% against 2.72%).
- Against the market: long side 3.09% a year (Sharpe 0.35), short side -0.33% (Sharpe -0.04; positive = its names lagged the market); long share 112%. Raw: long 10.92%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.13% | 0.33 | 0.25 |
| mid | 14% | 0.38% | 0.11 | 0.31 |
| high | 45% | 1.21% | 0.44 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.461% | 16.9% | 857 |
| AXSM@2015-11-19 | AXSM | 0.397% | 14.6% | 695 |
| JAZZ@2007-06-01 | JAZZ | 0.369% | 13.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.355% | -13.0% | 2328 |
| TSRO@2012-06-28 |  | 0.341% | 12.5% | 1407 |
| AGIO@2013-07-24 | AGIO | -0.337% | -12.4% | 1868 |
| REGN@2004-01-02 | REGN | 0.306% | 11.2% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.301% | 11.1% | 1762 |
| INSY@2013-05-02 | INSY | 0.292% | 10.7% | 1176 |
| BSX@2004-01-02 | BSX | 0.292% | 10.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01392 | 230.9% | 3.2138% | 11.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.02589 | 97.6% | 2.5271% | 9.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01759 | 121.7% | 2.1398% | 7.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00695 | 295.4% | -2.0546% | -7.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01003 | 199.7% | -2.0032% | -7.4% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.02370 | 76.3% | 1.8090% | 6.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.01964 | 86.9% | 1.7063% | 6.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00533 | 281.1% | -1.4971% | -5.5% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.01971 | -73.5% | -1.4483% | -5.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.01961 | 70.5% | 1.3832% | 5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: 179% of the gross P&L (14% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 2.47% against 2.19%).
- Against the market: long side 2.22% a year (Sharpe 0.25), short side -0.02% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 10.07%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.85% | 0.25 | 0.25 |
| mid | 7% | 0.15% | 0.04 | 0.31 |
| high | 54% | 1.19% | 0.43 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.576% | 26.2% | 857 |
| TSRO@2012-06-28 |  | 0.408% | 18.6% | 1407 |
| REGN@2004-01-02 | REGN | 0.369% | 16.8% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.367% | 16.7% | 1762 |
| AXSM@2015-11-19 | AXSM | 0.363% | 16.6% | 695 |
| JAZZ@2007-06-01 | JAZZ | 0.352% | 16.1% | 2517 |
| AGIO@2013-07-24 | AGIO | -0.316% | -14.4% | 1868 |
| ALNY@2004-05-28 | ALNY | -0.301% | -13.7% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.293% | 13.4% | 1913 |
| AVII@2004-01-02 | SRPT | -0.292% | -13.3% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.02479 | 97.6% | 2.4205% | 11.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00730 | 295.4% | -2.1566% | -9.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01496 | 121.7% | 1.8193% | 8.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.01776 | 101.1% | 1.7954% | 8.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.02150 | 76.3% | 1.6411% | 7.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.01827 | 86.9% | 1.5874% | 7.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00550 | 281.1% | -1.5454% | -7.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.01408 | 108.0% | 1.5206% | 6.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00751 | 199.7% | -1.4999% | -6.8% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.01928 | -73.5% | -1.4168% | -6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.48 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **33,826**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
