# r2_fq29_cash_backing_3y__prof

The main score among firms with positive 12-quarter net income only.

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.57 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.61 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -70% / 10% / 18% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.44 |
| IC t-stat (Newey-West, 10 lags) | 2.03 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.52 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.52 | 0.43 |
| residual Sharpe after momentum and reversal | 0.57 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.53 |
| rank IC x 100 | 0.35 | 0.41 |
| IC t-stat | 2.03 | 2.12 |
| P&L t-stat, gross, unsmoothed | 0.82 | 0.67 |
| Sharpe, gross, best-net half-life | 0.61 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.27 |
| best-net half-life | 40 | 40 |
| style R² | 0.28 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.61 | **0.57** | 0.10 | -0.01 | 0.10 |
| unsmoothed (h0) | 0.52 | 0.48 | 0.11 | -0.02 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.27 | -0.24 | -0.05 | -0.08 | -0.17 | 0.27 | 0.03 | -0.18 | 0.27 | 0.13 | 0.12 | 0.33 | 0.30 | -0.03 | 0.28 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.52 | 0.27% | 0.33% | 2.6% |
| 2 | 0.20 | 0.53 | 0.33% | 0.30% | 2.4% |
| 5 | 0.21 | 0.53 | 0.34% | 0.29% | 2.3% |
| 10 | 0.16 | 0.48 | 0.26% | 0.28% | 2.2% |
| 20 | 0.13 | 0.45 | 0.22% | 0.28% | 2.2% |
| 40 | 0.29 | 0.61 | 0.48% | 0.27% | 2.2% |
| 60 | 0.25 | 0.57 | 0.41% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.31 | 0.32 | 0.33 | 0.33 | 0.32 | 0.33 | 0.33 | 0.31 | 0.30 | 0.29 | 0.28 | 0.27 | 0.24 | 0.24 | 0.22 | 0.19 | 0.19 | 0.20 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.45 | 1.06 | 0.77 | 1.04 | 0.72 | 1.06 | 0.77 |
| 2023 | 0.24 | 0.00 | -0.37 | -0.22 | -0.64 | 0.00 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.61

- Top 1% of name-days: -70% of the gross P&L (10% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 0.99% against 1.00%).
- Against the market: long side 0.58% a year (Sharpe 0.25), short side 0.46% (Sharpe 0.24; positive = its names lagged the market); long share 56%. Raw: long 1.47%, short -0.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.57% | 0.65 | 0.31 |
| mid | 20% | 0.20% | 0.23 | 0.31 |
| high | 23% | 0.23% | 0.27 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | -0.208% | -20.8% | 376 |
| UIS@2004-01-02 | UIS | 0.175% | 17.4% | 231 |
| HYFM@2020-12-10 | HYFM | 0.153% | 15.3% | 125 |
| MRVI@2020-11-20 | MRVI | -0.146% | -14.6% | 501 |
| EGRX@2014-02-12 | EGRX | -0.132% | -13.2% | 501 |
| BRBR@2019-10-17 | BRBR | 0.130% | 13.0% | 418 |
| TDSC@2004-01-02 | DDD | 0.109% | 10.9% | 458 |
| OMCL@2004-01-02 | OMCL | -0.109% | -10.9% | 501 |
| WOW@2017-05-25 | WOW | 0.104% | 10.4% | 357 |
| BLI@2004-01-02 | BIG | 0.102% | 10.2% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-08 | UIS@2004-01-02 | UIS | -0.00270 | -48.3% | 0.1303% | 6.6% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00188 | -56.9% | 0.1072% | 5.4% |  |
| 2023-04-12 | TRTN@2016-07-13 | TRTN | -0.00291 | 32.3% | -0.0939% | -4.7% |  |
| 2023-07-20 | VIR@2019-10-11 | VIR | 0.00191 | -44.9% | -0.0858% | -4.3% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00163 | 49.9% | 0.0814% | 4.1% |  |
| 2023-07-26 | VICR@2004-01-02 | VICR | -0.00139 | 57.7% | -0.0803% | -4.0% |  |
| 2022-11-02 | TUP@2004-01-02 | TUP | 0.00185 | -41.7% | -0.0771% | -3.9% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00087 | 87.8% | -0.0765% | -3.8% |  |
| 2022-08-05 | PGNY@2019-10-25 | PGNY | -0.00193 | 38.2% | -0.0738% | -3.7% |  |
| 2023-10-13 | SGH@2017-05-24 | SGH | 0.00164 | -44.4% | -0.0727% | -3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: -100% of the gross P&L (10% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.83% against 0.85%).
- Against the market: long side 0.56% a year (Sharpe 0.24), short side 0.33% (Sharpe 0.17; positive = its names lagged the market); long share 62%. Raw: long 1.45%, short -0.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.31% | 0.35 | 0.31 |
| mid | 22% | 0.19% | 0.21 | 0.31 |
| high | 42% | 0.36% | 0.43 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | -0.199% | -23.4% | 376 |
| UIS@2004-01-02 | UIS | 0.174% | 20.5% | 231 |
| MRVI@2020-11-20 | MRVI | -0.145% | -17.1% | 501 |
| BRBR@2019-10-17 | BRBR | 0.128% | 15.0% | 418 |
| SCSS@2004-01-02 | SNBR | -0.117% | -13.8% | 501 |
| HYFM@2020-12-10 | HYFM | 0.113% | 13.2% | 90 |
| TDSC@2004-01-02 | DDD | 0.108% | 12.7% | 458 |
| VIR@2019-10-11 | VIR | -0.107% | -12.6% | 461 |
| EGRX@2014-02-12 | EGRX | -0.107% | -12.6% | 501 |
| OMCL@2004-01-02 | OMCL | -0.106% | -12.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-08 | UIS@2004-01-02 | UIS | -0.00273 | -48.3% | 0.1321% | 7.8% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00183 | -56.9% | 0.1039% | 6.1% |  |
| 2023-04-12 | TRTN@2016-07-13 | TRTN | -0.00286 | 32.3% | -0.0923% | -5.5% |  |
| 2022-11-02 | TUP@2004-01-02 | TUP | 0.00208 | -41.7% | -0.0864% | -5.1% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00173 | 49.9% | 0.0861% | 5.1% |  |
| 2023-07-20 | VIR@2019-10-11 | VIR | 0.00183 | -44.9% | -0.0823% | -4.9% |  |
| 2023-07-26 | VICR@2004-01-02 | VICR | -0.00141 | 57.7% | -0.0811% | -4.8% |  |
| 2023-10-13 | SGH@2017-05-24 | SGH | 0.00181 | -44.4% | -0.0806% | -4.8% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00087 | 87.8% | -0.0763% | -4.5% |  |
| 2022-05-24 | CRMT@2004-01-02 | CRMT | -0.00238 | 30.8% | -0.0732% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.41 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **2,752**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
