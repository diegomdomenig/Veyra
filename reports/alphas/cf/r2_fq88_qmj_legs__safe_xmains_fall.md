# r2_fq88_qmj_legs__safe_xmains_fall

SAFE at equal FQ2 and FQ86 mains (rank residual), held only on sessions after a falling market (previous 63 sessions); no position otherwise.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.20** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.24 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.31 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -91% / 10% / 4% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.26 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.19% / 0.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.58.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.24 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.19 | -0.20 |
| residual Sharpe after momentum and reversal | 0.24 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.36 |
| rank IC x 100 | -0.03 | 0.24 |
| IC t-stat | -0.11 | 0.70 |
| P&L t-stat, gross, unsmoothed | -0.26 | -0.35 |
| Sharpe, gross, best-net half-life | 0.20 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.04 |
| best-net half-life | 40 | 40 |
| style R² | 0.61 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.20 | **0.24** | -0.03 | -0.05 | 0.02 |
| unsmoothed (h0) | -0.19 | -0.15 | -0.02 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.10 | 0.07 | 0.11 | 0.17 | -0.11 | -0.09 | 0.12 | 0.19 | -0.06 | -0.17 | -0.29 | -0.12 | -0.68 | 0.04 | 0.61 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | -0.19 | -1.50% | 1.11% | 8.8% |
| 2 | -0.89 | -0.38 | -1.26% | 0.57% | 4.5% |
| 5 | -0.51 | -0.05 | -0.77% | 0.51% | 4.0% |
| 10 | -0.75 | -0.39 | -1.19% | 0.36% | 2.8% |
| 20 | -0.43 | -0.07 | -0.71% | 0.37% | 2.9% |
| 40 | -0.12 | 0.20 | -0.20% | 0.30% | 2.3% |
| 60 | -0.12 | 0.19 | -0.21% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.08 | 0.14 | 0.03 | 0.01 | 0.02 | 0.02 | 0.13 | 0.12 | 0.21 | 0.18 | 0.29 | 0.18 | 0.18 | 0.04 | 0.04 | 0.04 | 0.01 | -0.12 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.22 | -1.04 | -1.37 | -0.90 | -1.92 | -1.04 | -1.37 |
| 2023 | 0.35 | 1.50 | 1.20 | 0.88 | 0.09 | 1.50 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.20

- Top 1% of name-days: -91% of the gross P&L (10% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.53% against 0.34%).
- Against the market: long side -0.19% a year (Sharpe -0.11), short side 0.45% (Sharpe 0.34; positive = its names lagged the market); long share -70%. Raw: long 0.73%, short -0.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 352% | 1.21% | 1.11 | 0.34 |
| mid | -173% | -0.59% | -0.57 | 0.32 |
| high | -79% | -0.27% | -0.32 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | 0.130% | 37.7% | 376 |
| EVA@2015-04-29 | EVA | 0.118% | 34.5% | 378 |
| DISH@2004-01-02 | DISH | -0.112% | -32.5% | 461 |
| HYFM@2020-12-10 | HYFM | -0.111% | -32.2% | 84 |
| TMDX@2019-05-02 | TMDX | -0.103% | -29.8% | 501 |
| ADPT@2019-06-27 | ADPT | -0.099% | -28.7% | 461 |
| NVAX@2004-01-02 | NVAX | 0.098% | 28.6% | 501 |
| FIC@2004-01-02 | FICO | -0.096% | -27.8% | 501 |
| ELF@2016-09-22 | ELF | 0.094% | 27.3% | 501 |
| LESL@2020-10-29 | LESL | 0.092% | 26.9% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00150 | 124.8% | -0.1872% | -27.4% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00129 | 93.9% | -0.1211% | -17.7% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | -0.00153 | 68.5% | -0.1045% | -15.3% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00109 | 87.8% | 0.0960% | 14.0% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00113 | 79.2% | -0.0891% | -13.0% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00124 | 69.3% | 0.0861% | 12.6% |  |
| 2022-11-08 | RCM@2017-03-15 | RCM | -0.00167 | -49.8% | 0.0832% | 12.2% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | -0.00120 | 67.7% | -0.0815% | -11.9% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00082 | 92.9% | 0.0759% | 11.1% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00111 | -67.2% | 0.0744% | 10.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: 225% of the gross P&L (10% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.20% against -0.25%).
- Against the market: long side -0.09% a year (Sharpe -0.07), short side -0.24% (Sharpe -0.24; positive = its names lagged the market); long share 27%. Raw: long 4.90%, short -5.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -359% | 0.89% | 0.98 | 0.19 |
| mid | 236% | -0.58% | -0.72 | 0.18 |
| high | 222% | -0.55% | -0.85 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | 0.109% | -44.2% | 167 |
| HYFM@2020-12-10 | HYFM | -0.105% | 42.5% | 80 |
| TMDX@2019-05-02 | TMDX | -0.097% | 39.1% | 279 |
| AI@2020-12-09 | AI | 0.078% | -31.5% | 245 |
| FIC@2004-01-02 | FICO | -0.077% | 31.2% | 279 |
| AVYA@2018-01-17 | AVYA | 0.076% | -30.6% | 92 |
| ENPH@2012-03-30 | ENPH | -0.074% | 29.8% | 279 |
| PI@2016-07-21 | PI | -0.073% | 29.6% | 279 |
| EGHT@2004-01-02 | EGHT | 0.070% | -28.4% | 131 |
| NFE@2019-01-31 | NFE | -0.069% | 28.1% | 279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00129 | 93.9% | -0.1206% | 24.6% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00115 | 79.2% | -0.0908% | 18.5% |  |
| 2022-11-08 | RCM@2017-03-15 | RCM | -0.00165 | -49.8% | 0.0820% | -16.7% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | -0.00114 | 67.7% | -0.0772% | 15.7% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00105 | -67.2% | 0.0703% | -14.3% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00118 | 57.7% | 0.0678% | -13.8% |  |
| 2023-10-13 | SGH@2017-05-24 | SGH | -0.00152 | -44.4% | 0.0676% | -13.8% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00077 | 87.5% | 0.0670% | -13.6% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00093 | 68.4% | -0.0637% | 13.0% |  |
| 2023-04-27 | PI@2016-07-21 | PI | -0.00158 | -39.1% | 0.0618% | -12.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | -0.36 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **6,756**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
