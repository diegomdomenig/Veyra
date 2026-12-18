# r2_fq4_sbc_burden__ewin_style

__style only 50-70 sessions after the last earnings release (names outside at 0).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.75 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.62 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 30% / 28% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 0.75 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 12.8% |
| cost-model cost a year | 4.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.04% / 0.44% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 1.21 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.40 | 1.09 |
| residual Sharpe after momentum and reversal | 0.75 | 1.33 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 1.17 |
| rank IC x 100 | 0.09 | 0.23 |
| IC t-stat | 0.75 | 1.80 |
| P&L t-stat, gross, unsmoothed | 0.55 | 1.60 |
| Sharpe, gross, best-net half-life | 0.67 | 1.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.77 |
| best-net half-life | 5 | 5 |
| style R² | 0.10 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.67 | **0.75** | -0.17 | -0.02 | 0.06 |
| unsmoothed (h0) | 0.40 | 0.45 | -0.15 | -0.23 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.08 | -0.02 | -0.00 | -0.08 | 0.08 | -0.25 | -0.03 | 0.01 | -0.07 | 0.10 | 0.02 | -0.11 | -0.01 | 0.02 | 0.10 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.40 | -2.66% | 5.48% | 43.5% |
| 2 | -0.34 | 0.18 | -2.05% | 2.90% | 23.1% |
| 5 | 0.15 | 0.67 | 0.55% | 1.61% | 12.8% |
| 10 | 0.11 | 0.62 | 0.26% | 0.96% | 7.6% |
| 20 | -0.16 | 0.26 | -0.33% | 0.61% | 4.9% |
| 40 | -0.21 | 0.14 | -0.41% | 0.44% | 3.5% |
| 60 | -0.23 | 0.11 | -0.42% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.14 | 0.13 | 0.10 | 0.21 | 0.15 | 0.25 | 0.18 | 0.24 | 0.22 | 0.21 | 0.18 | 0.15 | 0.23 | 0.11 | 0.09 | 0.04 | 0.10 | 0.06 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.07 | 1.02 | 0.55 | 0.89 | 0.22 | 1.02 | 0.55 |
| 2023 | 0.10 | 0.26 | -0.31 | -0.21 | -1.07 | 0.26 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.67

- Top 1% of name-days: 61% of the gross P&L (30% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.16% against 2.42%).
- Against the market: long side 2.04% a year (Sharpe 0.63), short side 0.44% (Sharpe 0.14; positive = its names lagged the market); long share 82%. Raw: long 2.87%, short -0.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.90% | 0.35 | 0.30 |
| mid | 44% | 1.06% | 0.54 | 0.32 |
| high | 19% | 0.46% | 0.22 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RAD@2004-01-02 | RAD | -1.181% | -48.9% | 189 |
| SFIX@2017-11-17 | SFIX | 0.817% | 33.8% | 153 |
| GIII@2004-01-02 | GIII | 0.642% | 26.6% | 501 |
| SGH@2017-05-24 | SGH | 0.602% | 24.9% | 501 |
| JBL@2004-01-02 | JBL | -0.480% | -19.9% | 501 |
| DCT@2020-08-14 |  | -0.449% | -18.6% | 313 |
| CBRL@2004-01-02 | CBRL | -0.421% | -17.4% | 501 |
| LULU@2007-07-30 | LULU | 0.413% | 17.1% | 501 |
| SCHN@2004-01-02 | RDUS | 0.389% | 16.1% | 501 |
| APPY@2007-08-28 | RIOT | 0.336% | 13.9% | 149 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-09-29 | RAD@2004-01-02 | RAD | 0.04675 | -28.0% | -1.3099% | -27.3% |  |
| 2022-06-30 | DCT@2020-08-14 | DCT | 0.05870 | -19.3% | -1.1351% | -23.6% |  |
| 2023-09-28 | JBL@2004-01-02 | JBL | -0.04545 | 18.8% | -0.8543% | -17.8% |  |
| 2022-12-01 | GIII@2004-01-02 | GIII | -0.01451 | -44.7% | 0.6479% | 13.5% |  |
| 2022-06-30 | SGH@2017-05-24 | SGH | -0.03308 | -19.3% | 0.6377% | 13.3% |  |
| 2022-07-05 | DCT@2020-08-14 | DCT | 0.04798 | 12.8% | 0.6148% | 12.8% |  |
| 2022-09-22 | SFIX@2017-11-17 | SFIX | -0.04262 | -13.9% | 0.5932% | 12.3% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | 0.01133 | 46.5% | 0.5270% | 11.0% |  |
| 2022-10-03 | SCHN@2004-01-02 | SCHN | -0.05270 | 9.5% | -0.4999% | -10.4% |  |
| 2023-01-06 | AEHR@2004-01-02 | AEHR | -0.01513 | 32.1% | -0.4853% | -10.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -9% of the gross P&L (31% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 2.17% against 3.07%).
- Against the market: long side 0.19% a year (Sharpe 0.03), short side 2.99% (Sharpe 0.45; positive = its names lagged the market); long share 6%. Raw: long 1.00%, short 2.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.67% | 0.30 | 0.29 |
| mid | -31% | -0.95% | -0.21 | 0.31 |
| high | 77% | 2.35% | 0.53 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 2.066% | 67.3% | 88 |
| DCT@2020-08-14 |  | -1.301% | -42.4% | 60 |
| ABM@2004-01-02 | ABM | -1.153% | -37.6% | 101 |
| APPY@2007-08-28 | RIOT | 1.025% | 33.4% | 63 |
| ACN@2004-01-02 | ACN | 0.896% | 29.2% | 104 |
| RIMM@2004-01-02 | BB | 0.874% | 28.5% | 53 |
| SGH@2017-05-24 | SGH | 0.867% | 28.2% | 98 |
| AYI@2004-01-02 | AYI | -0.839% | -27.3% | 101 |
| ESTC@2018-10-05 | ESTC | 0.835% | 27.2% | 102 |
| DELL@2018-12-28 | DELL | -0.824% | -26.8% | 106 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-12-13 | ABM@2004-01-02 | ABM | -0.17134 | 17.9% | -3.0668% | -50.2% |  |
| 2022-12-01 | GIII@2004-01-02 | GIII | -0.05014 | -44.7% | 2.2391% | 36.7% |  |
| 2023-12-07 | CXM@2021-06-23 | CXM | 0.06613 | -33.5% | -2.2134% | -36.3% |  |
| 2022-09-29 | RAD@2004-01-02 | RAD | 0.07166 | -28.0% | -2.0080% | -32.9% |  |
| 2022-06-30 | DCT@2020-08-14 | DCT | 0.10348 | -19.3% | -2.0011% | -32.8% |  |
| 2023-09-01 | DELL@2018-12-28 | DELL | -0.07372 | 21.2% | -1.5664% | -25.7% |  |
| 2023-09-07 | DSW@2005-06-29 | DBI | -0.07067 | 22.0% | -1.5523% | -25.4% |  |
| 2023-12-20 | SCS@2004-01-02 | SCS | -0.13243 | 10.9% | -1.4494% | -23.7% |  |
| 2022-04-01 | DCT@2020-08-14 | DCT | 0.09841 | -13.9% | -1.3703% | -22.4% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.02289 | 57.7% | 1.3201% | 21.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.06 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **1,366**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
