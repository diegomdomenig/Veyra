# r2_ea4_rev_surp_z__own63_vs

EA4 on releases with their own scale (at least 4 previous revenue surprises), held 63 sessions, inverse-volatility sizing (EA1's three levers).

Family EA, catalogue idea EA4; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.40 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.24 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 181% / 8% / 11% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 1.47 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.94 |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -1.27% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -1.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.21 | -0.22 |
| residual Sharpe after momentum and reversal | -0.40 | -0.52 |
| Sharpe, gross, returns clipped at ±30% | -0.24 | -0.23 |
| rank IC x 100 | 0.28 | 0.37 |
| IC t-stat | 1.47 | 1.73 |
| P&L t-stat, gross, unsmoothed | -0.27 | -0.29 |
| Sharpe, gross, best-net half-life | -0.41 | -0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 | -0.66 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.21 | **-0.40** | 0.15 | 0.02 | 0.28 |
| unsmoothed (h0) | -0.21 | -0.40 | 0.15 | 0.02 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.02 | 0.04 | 0.23 | -0.10 | -0.17 | 0.43 | -0.09 | 0.21 | 0.11 | -0.22 | -0.28 | 0.07 | -0.13 | 0.32 | 0.45 | -1.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | -0.21 | -1.33% | 0.78% | 6.2% |
| 2 | -0.91 | -0.33 | -1.29% | 0.57% | 4.5% |
| 5 | -0.88 | -0.35 | -1.25% | 0.50% | 4.0% |
| 10 | -0.86 | -0.38 | -1.25% | 0.45% | 3.6% |
| 20 | -0.86 | -0.41 | -1.28% | 0.41% | 3.3% |
| 40 | -0.80 | -0.39 | -1.24% | 0.38% | 3.0% |
| 60 | -0.79 | -0.41 | -1.27% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.27 | 0.23 | 0.26 | 0.30 | 0.31 | 0.29 | 0.29 | 0.31 | 0.33 | 0.32 | 0.32 | 0.32 | 0.31 | 0.30 | 0.32 | 0.33 | 0.29 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.53 | 0.20 | -0.48 | 0.20 | -0.48 | -0.37 | -0.72 |
| 2023 | 0.03 | -0.69 | -1.48 | -0.69 | -1.48 | -0.47 | -0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.21

- Top 1% of name-days: 181% of the gross P&L (8% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.33% against -0.29%).
- Against the market: long side 0.30% a year (Sharpe 0.12), short side -0.63% (Sharpe -0.29; positive = its names lagged the market); long share -88%. Raw: long 1.23%, short -1.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -351% | 1.02% | 1.45 | 0.31 |
| mid | 98% | -0.29% | -0.41 | 0.31 |
| high | 352% | -1.03% | -1.31 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.118% | -40.4% | 148 |
| ELF@2016-09-22 | ELF | 0.067% | -22.8% | 468 |
| JDSU@2004-01-02 | VIAV | -0.065% | 22.4% | 489 |
| TNK@2007-12-13 | TNK | 0.058% | -20.0% | 474 |
| CWK@2018-08-02 | CWK | -0.055% | 18.9% | 474 |
| SATS@2008-01-02 | SATS | -0.055% | 18.9% | 478 |
| RMBS@2004-01-02 | RMBS | -0.055% | 18.7% | 492 |
| EVA@2015-04-29 | EVA | 0.052% | -17.8% | 361 |
| EL@2004-01-02 | EL | -0.049% | 16.8% | 478 |
| XOM@2004-01-02 | XOM | -0.049% | 16.7% | 498 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00103 | 165.7% | 0.1714% | -29.5% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00104 | 69.7% | 0.0726% | -12.5% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00071 | 87.5% | -0.0625% | 10.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00044 | 135.8% | 0.0597% | -10.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00044 | 124.8% | -0.0549% | 9.5% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00045 | 109.2% | -0.0496% | 8.5% |  |
| 2023-04-12 | TRTN@2016-07-13 | TRTN | -0.00151 | 32.3% | -0.0488% | 8.4% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00059 | 81.8% | 0.0480% | -8.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00024 | 198.9% | -0.0478% | 8.2% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00085 | 53.7% | -0.0459% | 7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | 0.09 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **2,192**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
