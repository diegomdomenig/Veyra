# r2_al32_trial_ph3_start__ls_h126_noalias

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; sponsors matched by any rule but the curated alias table (catalogue D7), x = 1 / (1 + n), held 126 sessions; control group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.32 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.33 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 217% / 15% / 157% |
| rank IC (1 session ahead), mean | 0.0081 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 2.84 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0032 / 0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 2.02% |
| daily turnover | 4.2% |
| cost-model cost a year | 4.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.21% / -0.34% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.33 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.32 | 0.29 |
| residual Sharpe after momentum and reversal | 0.32 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.24 |
| rank IC x 100 | 0.81 | 0.05 |
| IC t-stat | 2.84 | 0.18 |
| P&L t-stat, gross, unsmoothed | 1.03 | 0.92 |
| Sharpe, gross, best-net half-life | 0.33 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.26 |
| best-net half-life | 20 | 20 |
| style R² | 0.03 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.33 | **0.32** | 0.23 | -0.08 | 0.02 |
| unsmoothed (h0) | 0.32 | 0.30 | 0.22 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | 0.04 | -0.00 | -0.01 | 0.05 | 0.12 | 0.06 | 0.09 | 0.01 | -0.06 | -0.08 | -0.02 | -0.10 | 0.05 | 0.03 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.32 | 1.77% | 0.73% | 5.8% |
| 2 | 0.13 | 0.23 | 1.12% | 0.62% | 4.9% |
| 5 | 0.14 | 0.23 | 1.16% | 0.58% | 4.6% |
| 10 | 0.21 | 0.30 | 1.74% | 0.55% | 4.3% |
| 20 | 0.24 | 0.33 | 2.02% | 0.53% | 4.2% |
| 40 | 0.23 | 0.32 | 1.92% | 0.52% | 4.1% |
| 60 | 0.10 | 0.19 | 0.80% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.81 | 0.87 | 0.88 | 0.88 | 0.85 | 0.85 | 0.85 | 0.80 | 0.80 | 0.82 | 0.75 | 0.85 | 0.84 | 0.86 | 0.85 | 0.76 | 0.71 | 0.77 | 0.78 | 0.85 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.30 | 0.27 | 0.17 | 0.88 | 0.75 | 0.27 | 0.17 |
| 2013 | 1.75 | 0.06 | -0.01 | 0.51 | 0.41 | 0.06 | -0.01 |
| 2014 | -0.01 | -0.62 | -0.70 | -0.39 | -0.50 | -0.62 | -0.70 |
| 2015 | 0.06 | 1.28 | 1.17 | 0.77 | 0.64 | 1.28 | 1.17 |
| 2016 | 0.28 | 0.16 | 0.06 | -0.05 | -0.18 | 0.16 | 0.06 |
| 2017 | -0.03 | -0.68 | -0.79 | -0.33 | -0.45 | -0.68 | -0.79 |
| 2018 | 1.21 | 1.60 | 1.49 | 1.21 | 1.08 | 1.60 | 1.49 |
| 2019 | 0.47 | 0.36 | 0.26 | 0.71 | 0.60 | 0.36 | 0.26 |
| 2020 | 0.61 | 0.26 | 0.17 | -0.53 | -0.63 | 0.26 | 0.17 |
| 2021 | 1.62 | 1.07 | 0.99 | 0.85 | 0.74 | 1.07 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.33

- Top 1% of name-days: 217% of the gross P&L (15% of the absolute contributions); top 10 names: 157%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 2.44% against 2.80%).
- Against the market: long side 3.21% a year (Sharpe 0.26), short side -0.34% (Sharpe -0.03; positive = its names lagged the market); long share 112%. Raw: long 11.01%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.00% | 0.16 | 0.38 |
| mid | 93% | 2.61% | 0.44 | 0.40 |
| high | -29% | -0.81% | -0.24 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 1.313% | 46.8% | 823 |
| ISIS@2004-01-02 | IONS | 0.918% | 32.7% | 2139 |
| INSY@2013-05-02 | INSY | 0.765% | 27.3% | 1166 |
| ARIA@2004-01-02 |  | 0.514% | 18.3% | 1113 |
| KPTI@2013-11-06 | KPTI | -0.512% | -18.2% | 1455 |
| AXSM@2015-11-19 | AXSM | 0.478% | 17.1% | 695 |
| PCRX@2011-02-03 | PCRX | 0.474% | 16.9% | 2347 |
| AVAN@2008-04-07 | CLDX | -0.454% | -16.2% | 880 |
| TSRO@2012-06-28 |  | 0.452% | 16.1% | 1407 |
| RARE@2014-01-31 | RARE | 0.444% | 15.8% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01779 | 230.9% | 4.1073% | 14.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.04057 | 76.3% | 3.0972% | 11.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.03533 | 86.9% | 3.0687% | 11.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.02892 | 101.1% | 2.9237% | 10.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.02381 | 121.7% | 2.8967% | 10.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00979 | 295.4% | -2.8922% | -10.3% |  |
| 2013-12-23 | TSRO@2012-06-28 | TSRO | 0.10193 | -24.7% | -2.5225% | -9.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.02548 | 95.9% | -2.4449% | -8.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.01179 | 193.5% | -2.2822% | -8.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.02113 | 108.0% | 2.2818% | 8.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 230% of the gross P&L (15% of the absolute contributions); top 10 names: 163%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 3.10% against 2.75%).
- Against the market: long side 2.53% a year (Sharpe 0.21), short side 0.26% (Sharpe 0.02; positive = its names lagged the market); long share 91%. Raw: long 10.07%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.72% | 0.12 | 0.37 |
| mid | 98% | 2.68% | 0.43 | 0.41 |
| high | -24% | -0.65% | -0.19 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 1.549% | 56.3% | 761 |
| INSY@2013-05-02 | INSY | 0.762% | 27.7% | 1165 |
| ISIS@2004-01-02 | IONS | 0.747% | 27.2% | 2045 |
| MGNX@2013-10-10 | MGNX | -0.671% | -24.4% | 1591 |
| ZONA@2004-01-02 | RPRX | 0.592% | 21.5% | 660 |
| ARIA@2004-01-02 |  | 0.520% | 18.9% | 1112 |
| TSRO@2012-06-28 |  | 0.504% | 18.3% | 1393 |
| AXSM@2015-11-19 | AXSM | 0.491% | 17.8% | 695 |
| KPTI@2013-11-06 | KPTI | -0.488% | -17.7% | 1455 |
| SPPI@2004-01-02 | SPPI | 0.483% | 17.6% | 1570 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01436 | 295.4% | -4.2418% | -15.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.03291 | 101.1% | 3.3275% | 12.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.04276 | 76.3% | 3.2646% | 11.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.03518 | 86.9% | 3.0558% | 11.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.02596 | 108.0% | 2.8043% | 10.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.01127 | 230.9% | -2.6035% | -9.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.02084 | 121.7% | 2.5355% | 9.2% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.02888 | -75.5% | -2.1806% | -7.9% |  |
| 2013-12-23 | TSRO@2012-06-28 | TSRO | 0.08742 | -24.7% | -2.1635% | -7.9% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.02884 | -73.5% | -2.1200% | -7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **78,815**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
