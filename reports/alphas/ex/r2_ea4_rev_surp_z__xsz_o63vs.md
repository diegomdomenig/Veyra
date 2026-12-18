# r2_ea4_rev_surp_z__xsz_o63vs

EA4 variant (c) in the best form: the own-scale revenue score (held 63, vol sizing) less its cross-sectional fit on EA1's scaled EPS surprise (held 63).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 2.07 |
| IC t-stat (Newey-West, 10 lags) | 5.72 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 5.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / -0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.66 |
| residual Sharpe after momentum and reversal | 0.85 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.71 |
| rank IC x 100 | 0.51 | 0.53 |
| IC t-stat | 5.72 | 5.67 |
| P&L t-stat, gross, unsmoothed | 2.74 | 2.15 |
| Sharpe, gross, best-net half-life | 0.65 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.85** | 0.21 | 0.00 | 0.47 |
| unsmoothed (h0) | 0.89 | 0.85 | 0.21 | 0.00 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.23 | 0.06 | -0.07 | 0.10 | 0.66 | -0.06 | 0.44 | 0.08 | -0.38 | -0.33 | -0.31 | -0.26 | 0.43 | 0.59 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.89 | 0.30% | 0.73% | 5.8% |
| 2 | 0.24 | 0.76 | 0.35% | 0.52% | 4.1% |
| 5 | 0.23 | 0.68 | 0.34% | 0.46% | 3.6% |
| 10 | 0.22 | 0.63 | 0.34% | 0.42% | 3.3% |
| 20 | 0.23 | 0.60 | 0.37% | 0.38% | 3.0% |
| 40 | 0.30 | 0.63 | 0.51% | 0.34% | 2.7% |
| 60 | 0.34 | 0.65 | 0.59% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.51 | 0.49 | 0.48 | 0.48 | 0.47 | 0.47 | 0.46 | 0.45 | 0.45 | 0.44 | 0.44 | 0.43 | 0.43 | 0.42 | 0.42 | 0.42 | 0.42 | 0.41 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.41 | 0.83 | 0.14 | 0.83 | 0.14 | 0.67 | 0.32 |
| 2014 | 0.27 | 1.17 | -0.15 | 1.17 | -0.15 | 2.06 | 1.43 |
| 2015 | 0.70 | 1.35 | 0.54 | 1.35 | 0.54 | 1.36 | 0.98 |
| 2016 | -0.01 | -1.89 | -2.75 | -1.89 | -2.75 | -2.06 | -2.43 |
| 2017 | 0.67 | 2.16 | 1.17 | 2.16 | 1.17 | 2.54 | 2.09 |
| 2018 | 0.61 | 1.98 | 1.10 | 1.98 | 1.10 | 1.61 | 1.20 |
| 2019 | 0.39 | 0.22 | -0.47 | 0.22 | -0.47 | -0.76 | -1.11 |
| 2020 | 0.85 | 1.44 | 0.98 | 1.44 | 0.98 | 0.89 | 0.68 |
| 2021 | 0.68 | 1.37 | 0.72 | 1.37 | 0.72 | 1.09 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: -29% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.31% against 1.24%).
- Against the market: long side 1.34% a year (Sharpe 0.93), short side -0.11% (Sharpe -0.07; positive = its names lagged the market); long share 109%. Raw: long 7.57%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.24% | 0.43 | 0.25 |
| mid | 41% | 0.50% | 0.75 | 0.27 |
| high | 40% | 0.50% | 0.66 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.072% | 5.8% | 1085 |
| SONC@2004-01-02 |  | -0.062% | -5.0% | 1215 |
| ADSK@2004-01-02 | ADSK | 0.053% | 4.3% | 2102 |
| SNX@2004-01-02 | SNX | 0.050% | 4.0% | 1989 |
| IHS@2005-11-11 | INFO | -0.049% | -3.9% | 1960 |
| FO@2004-01-02 |  | -0.043% | -3.5% | 219 |
| GIS@2004-01-02 | GIS | 0.035% | 2.8% | 2085 |
| WAG@2004-01-02 | WBA | -0.032% | -2.6% | 2020 |
| RHAT@2004-01-02 |  | 0.031% | 2.5% | 1392 |
| SCS@2004-01-02 | SCS | -0.031% | -2.5% | 2043 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.07246 | 5.7% | 0.4126% | 3.3% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.16664 | -2.2% | 0.3669% | 3.0% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.11258 | -3.2% | -0.3553% | -2.9% |  |
| 2013-06-25 | ZQK@2004-01-02 | ZQK | -0.06066 | 5.7% | -0.3457% | -2.8% |  |
| 2013-06-20 | ZQK@2004-01-02 | ZQK | -0.07394 | -4.6% | 0.3418% | 2.8% |  |
| 2013-06-20 | ADSK@2004-01-02 | ADSK | -0.11881 | -2.7% | 0.3162% | 2.6% |  |
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.10561 | 2.5% | -0.2657% | -2.1% |  |
| 2013-06-20 | FO@2004-01-02 | BEAM | 0.07843 | -3.3% | -0.2592% | -2.1% |  |
| 2013-06-24 | TIBX@2004-01-02 | TIBX | -0.06914 | -3.7% | 0.2565% | 2.1% |  |
| 2013-06-14 | VRNT@2004-01-02 | VRNT | 0.16664 | -1.5% | -0.2558% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.54 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **31,264**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
