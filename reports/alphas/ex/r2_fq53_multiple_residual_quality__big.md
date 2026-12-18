# r2_fq53_multiple_residual_quality__big

The main score in the 1,000 largest names by previous-close market cap only.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.26** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.08 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.25 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 11% / 58% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.87 |
| IC t-stat (Newey-West, 10 lags) | -2.51 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0048 / -2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.78 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -1.60% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.26% / -0.72% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.26 | -0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.26 | -0.18 |
| residual Sharpe after momentum and reversal | -0.08 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | -0.25 | -0.17 |
| rank IC x 100 | -0.27 | -0.28 |
| IC t-stat | -2.51 | -2.32 |
| P&L t-stat, gross, unsmoothed | -0.78 | -0.56 |
| Sharpe, gross, best-net half-life | -0.30 | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.37 |
| best-net half-life | 2 | 2 |
| style R² | 0.69 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.26 | **-0.08** | -0.49 | 0.05 | 0.47 |
| unsmoothed (h0) | -0.26 | -0.08 | -0.49 | 0.05 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.09 | -0.32 | -0.05 | 0.06 | -0.02 | -0.66 | -0.02 | -0.51 | -0.04 | 0.42 | 0.41 | 0.47 | 0.41 | -0.33 | 0.69 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.26 | -1.74% | 0.63% | 5.0% |
| 2 | -0.49 | -0.30 | -1.60% | 0.37% | 3.0% |
| 5 | -0.52 | -0.34 | -1.67% | 0.31% | 2.4% |
| 10 | -0.55 | -0.38 | -1.77% | 0.27% | 2.2% |
| 20 | -0.58 | -0.42 | -1.85% | 0.25% | 2.0% |
| 40 | -0.59 | -0.43 | -1.85% | 0.24% | 1.9% |
| 60 | -0.58 | -0.42 | -1.79% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.28 | -0.29 | -0.30 | -0.30 | -0.29 | -0.30 | -0.30 | -0.30 | -0.30 | -0.30 | -0.31 | -0.33 | -0.33 | -0.33 | -0.32 | -0.32 | -0.32 | -0.32 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | -0.62 | -1.00 | -0.62 | -1.00 | -0.56 | -0.83 |
| 2013 | 0.33 | 1.87 | 1.40 | 1.87 | 1.40 | 1.75 | 1.42 |
| 2014 | 0.22 | 0.59 | 0.17 | 0.59 | 0.17 | 0.60 | 0.30 |
| 2015 | -0.46 | -0.72 | -1.07 | -0.72 | -1.07 | -0.72 | -0.97 |
| 2016 | 0.37 | 2.05 | 1.68 | 2.05 | 1.68 | 1.99 | 1.73 |
| 2017 | -0.42 | -1.15 | -1.56 | -1.15 | -1.56 | -1.31 | -1.58 |
| 2018 | -0.81 | -1.96 | -2.27 | -1.96 | -2.27 | -1.99 | -2.21 |
| 2019 | -0.50 | -0.42 | -0.68 | -0.42 | -0.68 | -0.32 | -0.50 |
| 2020 | -1.06 | -1.69 | -1.88 | -1.69 | -1.88 | -1.87 | -2.00 |
| 2021 | -0.01 | 0.91 | 0.72 | 0.91 | 0.72 | 0.91 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.26

- Top 1% of name-days: -28% of the gross P&L (11% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.82% against -0.86%).
- Against the market: long side -0.24% a year (Sharpe -0.12), short side -0.61% (Sharpe -0.19; positive = its names lagged the market); long share 29%. Raw: long 7.64%, short -8.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | -0.10% | -0.35 | 0.03 |
| mid | 34% | -0.29% | -0.23 | 0.34 |
| high | 54% | -0.46% | -0.20 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.130% | 15.2% | 2478 |
| DPZ@2004-07-13 | DPZ | -0.086% | 10.1% | 2475 |
| NFLX@2004-01-02 | NFLX | -0.082% | 9.6% | 2507 |
| MELI@2007-08-10 | MELI | -0.068% | 8.0% | 2517 |
| WST@2004-01-02 | WST | -0.066% | 7.7% | 2349 |
| LULU@2007-07-30 | LULU | -0.063% | 7.3% | 2517 |
| CREE@2004-01-02 | WOLF | -0.061% | 7.1% | 2277 |
| NOC@2004-01-02 | NOC | 0.060% | -7.0% | 2517 |
| Z@2011-07-20 | Z | 0.060% | -7.0% | 2127 |
| MPWR@2004-11-19 | MPWR | -0.059% | 6.9% | 1543 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00275 | 99.8% | -0.2740% | 3.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00298 | 74.3% | 0.2217% | -2.6% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00313 | -66.0% | 0.2069% | -2.4% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00294 | 69.2% | -0.2030% | 2.4% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | -0.00292 | 63.2% | -0.1847% | 2.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00186 | 98.0% | 0.1824% | -2.1% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00259 | 66.3% | -0.1717% | 2.0% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00306 | 54.5% | -0.1669% | 2.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00283 | 57.0% | -0.1612% | 1.9% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.00267 | -59.7% | 0.1591% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.25 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **67,363**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
