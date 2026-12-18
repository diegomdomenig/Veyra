# r2_ea4_rev_surp_z__xsz_o84vs

EA4 __xsz_o63vs held 84 sessions (plateau): the own-scale revenue score less its cross-sectional fit on EA1's scaled EPS surprise, both held 84.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 2.09 |
| IC t-stat (Newey-West, 10 lags) | 5.75 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 5.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.82 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / -0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.68 |
| residual Sharpe after momentum and reversal | 0.90 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.73 |
| rank IC x 100 | 0.52 | 0.54 |
| IC t-stat | 5.75 | 5.62 |
| P&L t-stat, gross, unsmoothed | 2.82 | 2.19 |
| Sharpe, gross, best-net half-life | 0.92 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.27 |
| best-net half-life | 0 | 60 |
| style R² | 0.51 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.90** | 0.21 | 0.00 | 0.46 |
| unsmoothed (h0) | 0.92 | 0.90 | 0.21 | 0.00 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.23 | 0.05 | -0.06 | 0.08 | 0.63 | -0.01 | 0.36 | 0.11 | -0.35 | -0.30 | -0.30 | -0.25 | 0.36 | 0.51 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.92 | 0.50% | 0.58% | 4.6% |
| 2 | 0.30 | 0.77 | 0.43% | 0.46% | 3.7% |
| 5 | 0.24 | 0.68 | 0.36% | 0.43% | 3.4% |
| 10 | 0.22 | 0.62 | 0.34% | 0.40% | 3.2% |
| 20 | 0.23 | 0.60 | 0.38% | 0.37% | 3.0% |
| 40 | 0.30 | 0.62 | 0.50% | 0.34% | 2.7% |
| 60 | 0.33 | 0.64 | 0.58% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.51 | 0.49 | 0.48 | 0.47 | 0.46 | 0.46 | 0.46 | 0.45 | 0.44 | 0.43 | 0.43 | 0.43 | 0.43 | 0.43 | 0.42 | 0.42 | 0.42 | 0.42 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.41 | 0.89 | 0.25 | 0.89 | 0.25 | 0.89 | 0.25 |
| 2014 | 0.33 | 1.65 | 0.55 | 1.65 | 0.55 | 1.65 | 0.55 |
| 2015 | 0.72 | 1.29 | 0.64 | 1.29 | 0.64 | 1.29 | 0.64 |
| 2016 | -0.02 | -1.75 | -2.43 | -1.75 | -2.43 | -1.75 | -2.43 |
| 2017 | 0.69 | 2.41 | 1.62 | 2.41 | 1.62 | 2.41 | 1.62 |
| 2018 | 0.63 | 1.87 | 1.16 | 1.87 | 1.16 | 1.87 | 1.16 |
| 2019 | 0.31 | -0.27 | -0.82 | -0.27 | -0.82 | -0.27 | -0.82 |
| 2020 | 0.88 | 1.53 | 1.14 | 1.53 | 1.14 | 1.53 | 1.14 |
| 2021 | 0.70 | 1.63 | 1.06 | 1.63 | 1.06 | 1.63 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: -21% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.35% against 1.29%).
- Against the market: long side 1.33% a year (Sharpe 0.94), short side -0.05% (Sharpe -0.04; positive = its names lagged the market); long share 104%. Raw: long 7.56%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.25% | 0.42 | 0.25 |
| mid | 39% | 0.51% | 0.75 | 0.28 |
| high | 42% | 0.54% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.071% | 5.5% | 1157 |
| SONC@2004-01-02 |  | -0.060% | -4.6% | 1329 |
| SNX@2004-01-02 | SNX | 0.052% | 4.1% | 2083 |
| ADSK@2004-01-02 | ADSK | 0.051% | 3.9% | 2154 |
| IHS@2005-11-11 | INFO | -0.050% | -3.9% | 2073 |
| FO@2004-01-02 |  | -0.043% | -3.3% | 243 |
| GIS@2004-01-02 | GIS | 0.037% | 2.9% | 2145 |
| AYI@2004-01-02 | AYI | 0.036% | 2.8% | 2141 |
| SCS@2004-01-02 | SCS | -0.032% | -2.5% | 2066 |
| WAG@2004-01-02 | WBA | -0.032% | -2.5% | 2145 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.07246 | 5.7% | 0.4126% | 3.2% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.16664 | -2.2% | 0.3669% | 2.8% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.11258 | -3.2% | -0.3553% | -2.8% |  |
| 2013-06-25 | ZQK@2004-01-02 | ZQK | -0.06066 | 5.7% | -0.3457% | -2.7% |  |
| 2013-06-20 | ZQK@2004-01-02 | ZQK | -0.07394 | -4.6% | 0.3418% | 2.6% |  |
| 2013-06-20 | ADSK@2004-01-02 | ADSK | -0.11881 | -2.7% | 0.3162% | 2.5% |  |
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.10561 | 2.5% | -0.2657% | -2.1% |  |
| 2013-06-20 | FO@2004-01-02 | BEAM | 0.07843 | -3.3% | -0.2592% | -2.0% |  |
| 2013-06-24 | TIBX@2004-01-02 | TIBX | -0.06914 | -3.7% | 0.2565% | 2.0% |  |
| 2013-06-14 | VRNT@2004-01-02 | VRNT | 0.16664 | -1.5% | -0.2558% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.53 | 0.77 |

## Trials

Trials in this window, every evaluation counted: **32,076**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
