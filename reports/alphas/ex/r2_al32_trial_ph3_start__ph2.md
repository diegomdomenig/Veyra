# r2_al32_trial_ph3_start__ph2

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; control: Phase 2 registrations instead, x = 1 / (1 + the company's Phase 2 trials of the previous 756 sessions), held 63 sessions.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 175% / 14% / 81% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 2.29 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | -0.0118 / -1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 3.1% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.07% / -0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.21 |
| residual Sharpe after momentum and reversal | 0.30 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.47 |
| rank IC x 100 | 0.41 | 1.04 |
| IC t-stat | 2.29 | 3.82 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.69 |
| Sharpe, gross, best-net half-life | 0.32 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.30** | 0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.18 | 0.17 | -0.01 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | 0.09 | -0.08 | 0.07 | 0.02 | 0.01 | 0.01 | -0.03 | -0.06 | 0.02 | -0.06 | -0.05 | -0.10 | 0.03 | 0.03 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.18 | 0.03% | 0.72% | 5.7% |
| 2 | 0.02 | 0.17 | 0.10% | 0.56% | 4.5% |
| 5 | -0.00 | 0.14 | -0.02% | 0.51% | 4.0% |
| 10 | -0.01 | 0.13 | -0.05% | 0.47% | 3.8% |
| 20 | 0.06 | 0.19 | 0.29% | 0.44% | 3.5% |
| 40 | 0.11 | 0.25 | 0.55% | 0.41% | 3.2% |
| 60 | 0.18 | 0.32 | 0.89% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.40 | 0.36 | 0.36 | 0.36 | 0.33 | 0.37 | 0.35 | 0.35 | 0.32 | 0.29 | 0.25 | 0.22 | 0.22 | 0.21 | 0.21 | 0.21 | 0.23 | 0.28 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 0.15 | 0.03 | 0.62 | 0.45 | 0.15 | 0.03 |
| 2013 | 0.47 | 0.37 | 0.22 | 0.32 | 0.13 | 0.37 | 0.22 |
| 2014 | 0.83 | 0.07 | -0.04 | 0.92 | 0.74 | 0.07 | -0.04 |
| 2015 | -0.36 | 0.35 | 0.20 | -1.09 | -1.29 | 0.35 | 0.20 |
| 2016 | 0.17 | 0.51 | 0.37 | 0.27 | 0.08 | 0.51 | 0.37 |
| 2017 | 0.44 | 1.02 | 0.88 | 0.64 | 0.46 | 1.02 | 0.88 |
| 2018 | 1.10 | -0.05 | -0.18 | -0.14 | -0.35 | -0.05 | -0.18 |
| 2019 | 0.56 | 0.93 | 0.79 | 0.14 | -0.03 | 0.93 | 0.79 |
| 2020 | -0.35 | 0.71 | 0.58 | 0.17 | 0.01 | 0.71 | 0.58 |
| 2021 | 0.61 | -0.66 | -0.77 | -0.15 | -0.30 | -0.66 | -0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: 175% of the gross P&L (14% of the absolute contributions); top 10 names: 81%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 2.31% against 1.53%).
- Against the market: long side 2.07% a year (Sharpe 0.24), short side -0.55% (Sharpe -0.07; positive = its names lagged the market); long share 136%. Raw: long 9.94%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 1.49% | 0.50 | 0.24 |
| mid | -41% | -0.63% | -0.19 | 0.29 |
| high | 44% | 0.67% | 0.24 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ISIS@2004-01-02 | IONS | 0.353% | 23.0% | 2517 |
| GILD@2004-01-02 | GILD | 0.323% | 21.1% | 2517 |
| LLY@2004-01-02 | LLY | 0.312% | 20.4% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.304% | 19.8% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.301% | -19.7% | 1951 |
| KPTI@2013-11-06 | KPTI | -0.285% | -18.6% | 1699 |
| BTAI@2018-03-08 | BTAI | 0.276% | 18.0% | 442 |
| NVAX@2004-01-02 | NVAX | 0.263% | 17.1% | 985 |
| MRNA@2018-12-07 | MRNA | 0.257% | 16.7% | 525 |
| ACRS@2015-10-07 | ACRS | -0.252% | -16.4% | 503 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01162 | 295.4% | -3.4318% | -22.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00909 | 281.1% | -2.5541% | -16.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01490 | 130.4% | 1.9429% | 12.7% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.02348 | 66.3% | 1.5577% | 10.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.01333 | 101.1% | 1.3479% | 8.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01309 | 97.6% | -1.2776% | -8.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00578 | 199.7% | -1.1544% | -7.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00946 | 120.1% | 1.1363% | 7.4% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.01830 | 61.9% | 1.1330% | 7.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.01277 | 88.3% | 1.1277% | 7.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: 323% of the gross P&L (16% of the absolute contributions); top 10 names: 150%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.72% against 1.00%).
- Against the market: long side 1.89% a year (Sharpe 0.20), short side -0.89% (Sharpe -0.11; positive = its names lagged the market); long share 189%. Raw: long 9.75%, short -8.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 191% | 1.92% | 0.54 | 0.23 |
| mid | -186% | -1.87% | -0.50 | 0.30 |
| high | 95% | 0.95% | 0.32 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.445% | 44.3% | 985 |
| TKMR@2010-11-15 | ABUS | 0.395% | 39.4% | 443 |
| ISIS@2004-01-02 | IONS | 0.393% | 39.2% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.351% | 34.9% | 1762 |
| PBYI@2012-10-19 | PBYI | -0.347% | -34.5% | 1951 |
| CLVS@2011-11-16 | CLVS | -0.324% | -32.2% | 1913 |
| CARA@2014-01-31 | CARA | 0.314% | 31.3% | 1382 |
| BCRX@2004-01-02 | BCRX | 0.299% | 29.8% | 987 |
| ARWR@2004-09-03 | ARWR | -0.276% | -27.5% | 1429 |
| MGNX@2013-10-10 | MGNX | 0.259% | 25.8% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01010 | 295.4% | -2.9848% | -29.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.02167 | 119.6% | 2.5921% | 25.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01914 | 130.4% | 2.4960% | 24.9% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.03441 | -64.0% | -2.2024% | -22.0% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.02702 | 69.6% | 1.8815% | 18.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.01824 | 101.1% | 1.8445% | 18.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00626 | 281.1% | -1.7583% | -17.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02306 | 74.1% | 1.7095% | 17.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.01812 | -89.9% | -1.6288% | -16.3% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00764 | 199.7% | -1.5255% | -15.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 0.43 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **34,078**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
