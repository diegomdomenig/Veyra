# r2_al32_trial_ph3_start__newcond

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; only registrations with a condition key new to the company's Phase 3 trials of the previous 945 sessions, x = 1 / (1 + n), held 63 sessions.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.42 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 260% / 14% / 260% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.84% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.03 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | -0.03 |
| residual Sharpe after momentum and reversal | 0.42 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.22 |
| rank IC x 100 | 0.21 | 1.21 |
| IC t-stat | 1.21 | 3.59 |
| P&L t-stat, gross, unsmoothed | 0.57 | -0.10 |
| Sharpe, gross, best-net half-life | 0.34 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.34 | **0.42** | -0.04 | -0.10 | 0.01 |
| unsmoothed (h0) | 0.18 | 0.25 | -0.06 | -0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | -0.04 | -0.06 | 0.12 | -0.03 | -0.05 | 0.12 | -0.04 | -0.01 | -0.04 | -0.01 | 0.03 | -0.03 | -0.02 | 0.04 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.18 | -0.04% | 0.71% | 5.6% |
| 2 | 0.00 | 0.16 | 0.01% | 0.54% | 4.3% |
| 5 | -0.03 | 0.12 | -0.15% | 0.48% | 3.8% |
| 10 | -0.03 | 0.12 | -0.13% | 0.45% | 3.6% |
| 20 | 0.03 | 0.17 | 0.13% | 0.41% | 3.3% |
| 40 | 0.11 | 0.25 | 0.50% | 0.38% | 3.0% |
| 60 | 0.20 | 0.34 | 0.90% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.23 | 0.21 | 0.23 | 0.26 | 0.21 | 0.18 | 0.14 | 0.15 | 0.15 | 0.10 | 0.05 | 0.07 | 0.03 | 0.03 | 0.05 | 0.04 | 0.02 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 0.17 | 0.02 | 1.26 | 1.02 | 0.17 | 0.02 |
| 2013 | 0.34 | 0.56 | 0.42 | 0.95 | 0.75 | 0.56 | 0.42 |
| 2014 | -0.06 | -0.15 | -0.28 | 0.66 | 0.46 | -0.15 | -0.28 |
| 2015 | -0.55 | 1.13 | 0.96 | 0.31 | 0.08 | 1.13 | 0.96 |
| 2016 | 0.71 | -0.96 | -1.11 | -1.36 | -1.55 | -0.96 | -1.11 |
| 2017 | -0.93 | -2.28 | -2.44 | -2.59 | -2.79 | -2.28 | -2.44 |
| 2018 | 0.84 | 2.89 | 2.75 | 0.86 | 0.67 | 2.89 | 2.75 |
| 2019 | 0.97 | 1.67 | 1.54 | 1.14 | 0.97 | 1.67 | 1.54 |
| 2020 | -0.27 | -0.70 | -0.82 | -0.66 | -0.84 | -0.70 | -0.82 |
| 2021 | 0.33 | 0.92 | 0.80 | 1.37 | 1.21 | 0.92 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.34

- Top 1% of name-days: 260% of the gross P&L (14% of the absolute contributions); top 10 names: 260%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.87% against 1.51%).
- Against the market: long side 1.84% a year (Sharpe 0.24), short side -0.33% (Sharpe -0.05; positive = its names lagged the market); long share 122%. Raw: long 9.71%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | 1.45% | 0.48 | 0.21 |
| mid | 9% | 0.13% | 0.04 | 0.26 |
| high | -5% | -0.07% | -0.03 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.726% | 48.0% | 695 |
| LLY@2004-01-02 | LLY | 0.493% | 32.6% | 2517 |
| PCYC@2004-01-02 |  | 0.439% | 29.0% | 857 |
| BTAI@2018-03-08 | BTAI | 0.433% | 28.6% | 442 |
| AMGN@2004-01-02 | AMGN | 0.336% | 22.2% | 2517 |
| GILD@2004-01-02 | GILD | 0.316% | 20.9% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.312% | 20.6% | 1762 |
| PFE@2004-01-02 | PFE | 0.302% | 20.0% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.292% | 19.3% | 2035 |
| MED@2004-01-02 | MED | 0.288% | 19.0% | 1738 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01152 | 230.9% | 2.6598% | 17.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00612 | 295.4% | -1.8073% | -12.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02558 | 70.5% | 1.8046% | 11.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00743 | 199.7% | -1.4834% | -9.8% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.02330 | -63.6% | -1.4814% | -9.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01839 | 74.1% | 1.3637% | 9.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00430 | 281.1% | -1.2081% | -8.0% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.02115 | 49.0% | 1.0355% | 6.9% |  |
| 2018-11-06 | ASTM@2004-01-02 | VCEL | 0.02324 | 44.3% | 1.0289% | 6.8% |  |
| 2018-08-29 | GKOS@2015-06-25 | GKOS | 0.02437 | 40.3% | 0.9825% | 6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: 424% of the gross P&L (17% of the absolute contributions); top 10 names: 193%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 1.49% against 0.92%).
- Against the market: long side 0.94% a year (Sharpe 0.11), short side -0.03% (Sharpe -0.00; positive = its names lagged the market); long share 104%. Raw: long 8.80%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 135% | 1.24% | 0.39 | 0.19 |
| mid | -14% | -0.13% | -0.04 | 0.26 |
| high | -21% | -0.19% | -0.06 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.578% | 62.7% | 857 |
| ESPR@2013-06-26 | ESPR | 0.534% | 58.0% | 1762 |
| VNDA@2006-04-12 | VNDA | 0.457% | 49.6% | 2098 |
| AVII@2004-01-02 | SRPT | -0.410% | -44.6% | 2328 |
| ITCI@2014-01-31 | ITCI | -0.380% | -41.3% | 1595 |
| LLY@2004-01-02 | LLY | 0.355% | 38.6% | 2517 |
| RDUS@2014-06-06 | RDUS | -0.337% | -36.6% | 1660 |
| ISIS@2004-01-02 | IONS | 0.329% | 35.8% | 2517 |
| RARX@2016-10-26 |  | 0.326% | 35.3% | 274 |
| BTAI@2018-03-08 | BTAI | 0.323% | 35.0% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.03263 | 101.1% | 3.2987% | 35.9% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03362 | -63.6% | -2.1380% | -23.2% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.02848 | 61.9% | 1.7633% | 19.2% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.02317 | -75.5% | -1.7494% | -19.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.02418 | 64.9% | 1.5686% | 17.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00503 | 295.4% | -1.4873% | -16.2% |  |
| 2021-07-19 | CYTK@2004-04-29 | CYTK | 0.03335 | 40.4% | 1.3477% | 14.7% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.03286 | 40.9% | 1.3433% | 14.6% |  |
| 2018-02-20 | MDXG@2013-04-25 | MDXG | 0.03138 | -39.5% | -1.2404% | -13.5% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.02203 | 49.0% | 1.0786% | 11.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.44 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **79,193**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
