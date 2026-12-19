# r2_an57_bk_skill_rc__ls

Long-short in skill: x = a * (2p - 1), following the top half and fading the bottom half.

Family AN, catalogue idea AN57; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.32** |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.36 / -0.48 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.08 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 118% / 23% / -61% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.64 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.96 |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -1.75 |
| annual return, net of 5 bps | -2.19% |
| daily turnover | 9.7% |
| cost-model cost a year | 3.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / -1.46% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.32 | -0.19 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.44 | -0.22 |
| residual Sharpe after momentum and reversal | -0.36 | -0.36 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | 0.04 |
| rank IC x 100 | 0.06 | 0.13 |
| IC t-stat | 0.54 | 1.14 |
| P&L t-stat, gross, unsmoothed | -0.64 | -0.33 |
| Sharpe, gross, best-net half-life | -0.32 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 | -0.76 |
| best-net half-life | 2 | 2 |
| style R² | 0.07 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.32 | **-0.36** | 0.04 | 0.06 | 0.02 |
| unsmoothed (h0) | -0.44 | -0.48 | 0.04 | 0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.12 | 0.13 | 0.02 | 0.02 | -0.06 | 0.08 | -0.09 | 0.08 | -0.08 | 0.02 | 0.02 | -0.05 | 0.01 | 0.11 | 0.07 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | -0.44 | -3.00% | 1.70% | 13.5% |
| 2 | -0.96 | -0.32 | -2.19% | 1.22% | 9.7% |
| 5 | -1.23 | -0.67 | -2.69% | 0.99% | 7.8% |
| 10 | -1.65 | -1.13 | -3.35% | 0.80% | 6.4% |
| 20 | -1.94 | -1.44 | -3.47% | 0.63% | 5.0% |
| 40 | -1.86 | -1.39 | -2.98% | 0.51% | 4.0% |
| 60 | -1.64 | -1.18 | -2.56% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.10 | 0.15 | 0.13 | 0.08 | 0.10 | 0.13 | 0.08 | 0.08 | 0.06 | 0.01 | 0.00 | -0.02 | -0.07 | -0.09 | -0.10 | -0.14 | -0.13 | -0.09 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.13 | 0.09 | -0.52 | -0.31 | -1.09 | 0.09 | -0.52 |
| 2023 | -0.02 | -0.79 | -1.47 | -0.59 | -1.47 | -0.79 | -1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.32

- Top 1% of name-days: 118% of the gross P&L (23% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.17% against -0.72%).
- Against the market: long side 0.74% a year (Sharpe 0.38), short side -1.46% (Sharpe -0.65; positive = its names lagged the market); long share -103%. Raw: long 1.65%, short -2.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | -0.13% | -0.11 | 0.17 |
| mid | 155% | -1.12% | -0.80 | 0.30 |
| high | -73% | 0.53% | 0.33 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.376% | -52.3% | 481 |
| MARA@2014-07-28 | MARA | 0.366% | -50.9% | 362 |
| W@2014-10-02 | W | 0.299% | -41.5% | 501 |
| SI@2019-11-07 | SI | 0.242% | -33.7% | 314 |
| HCAT@2019-07-25 | HCAT | -0.236% | 32.7% | 449 |
| NOVA@2019-07-25 | NOVA | 0.235% | -32.7% | 501 |
| ZION@2004-01-02 | ZION | -0.234% | 32.6% | 501 |
| TSLA@2010-06-29 | TSLA | -0.224% | 31.1% | 501 |
| FRC@2010-12-09 |  | -0.222% | 30.8% | 333 |
| COIN@2021-04-14 | COIN | -0.168% | 23.3% | 411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-16 | LPSN@2004-01-02 | LPSN | 0.00528 | -57.7% | -0.3047% | 21.3% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.00481 | 58.8% | -0.2831% | 19.8% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00410 | -56.7% | -0.2324% | 16.2% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00253 | 87.8% | -0.2222% | 15.5% |  |
| 2022-02-10 | TWOU@2014-03-28 | TWOU | 0.00447 | -47.9% | -0.2138% | 14.9% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00382 | 52.2% | -0.1995% | 13.9% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00284 | 69.4% | -0.1971% | 13.8% |  |
| 2023-10-19 | SMTC@2004-01-02 | SMTC | 0.00938 | -19.8% | -0.1856% | 13.0% |  |
| 2022-11-07 | ACMR@2017-11-03 | ACMR | -0.00663 | 27.7% | -0.1834% | 12.8% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00219 | -83.1% | -0.1821% | 12.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.44

- Top 1% of name-days: 176% of the gross P&L (13% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.51% against -1.05%).
- Against the market: long side 0.86% a year (Sharpe 0.42), short side -1.90% (Sharpe -0.81; positive = its names lagged the market); long share -82%. Raw: long 1.77%, short -2.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | -0.02% | -0.01 | 0.17 |
| mid | 138% | -1.45% | -0.96 | 0.30 |
| high | -40% | 0.42% | 0.26 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.424% | -40.4% | 364 |
| FRC@2010-12-09 |  | -0.343% | 32.8% | 260 |
| MARA@2014-07-28 | MARA | 0.339% | -32.4% | 152 |
| TSLA@2010-06-29 | TSLA | -0.318% | 30.4% | 409 |
| W@2014-10-02 | W | 0.290% | -27.7% | 346 |
| SI@2019-11-07 | SI | 0.256% | -24.4% | 164 |
| HCAT@2019-07-25 | HCAT | -0.210% | 20.0% | 281 |
| NOVA@2019-07-25 | NOVA | 0.204% | -19.5% | 230 |
| MGNX@2013-10-10 | MGNX | 0.201% | -19.2% | 61 |
| ZION@2004-01-02 | ZION | -0.199% | 19.0% | 399 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-20 | FRC@2010-12-09 | FRC | 0.00721 | -47.1% | -0.3396% | 16.3% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | 0.00551 | -57.7% | -0.3182% | 15.3% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.00469 | 58.8% | -0.2760% | 13.2% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00386 | -60.9% | 0.2351% | -11.3% |  |
| 2022-02-10 | TWOU@2014-03-28 | TWOU | 0.00448 | -47.9% | -0.2145% | 10.3% |  |
| 2023-03-21 | FRC@2010-12-09 | FRC | 0.00727 | 29.5% | 0.2143% | -10.3% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00381 | 52.2% | -0.1988% | 9.5% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00229 | -83.1% | -0.1900% | 9.1% | yes |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00334 | -56.7% | -0.1895% | 9.1% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00268 | 69.4% | -0.1862% | 8.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.01 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **7,358**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
