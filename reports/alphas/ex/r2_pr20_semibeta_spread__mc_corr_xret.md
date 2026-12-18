# r2_pr20_semibeta_spread__mc_corr_xret

As __mc_corr, ⟂ [ρ, 252- and 21-session returns] (cross-sectional).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.19 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.28 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.44 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 0.47% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.32 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.07 | 0.10 |
| residual Sharpe after momentum and reversal | 0.19 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.31 |
| rank IC x 100 | 0.14 | 0.21 |
| IC t-stat | 1.44 | 1.84 |
| P&L t-stat, gross, unsmoothed | 0.19 | 0.29 |
| Sharpe, gross, best-net half-life | 0.34 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.04 |
| best-net half-life | 40 | 20 |
| style R² | 0.25 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.34 | **0.19** | 0.06 | 0.06 | 0.04 |
| unsmoothed (h0) | 0.07 | -0.14 | 0.07 | 0.08 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.07 | 0.15 | 0.17 | -0.13 | 0.17 | 0.16 | -0.15 | 0.37 | -0.06 | -0.18 | -0.13 | -0.19 | -0.10 | 0.30 | 0.25 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.07 | -0.87% | 0.74% | 5.9% |
| 2 | -0.27 | 0.15 | -0.47% | 0.48% | 3.8% |
| 5 | -0.14 | 0.23 | -0.24% | 0.40% | 3.2% |
| 10 | -0.06 | 0.29 | -0.10% | 0.35% | 2.8% |
| 20 | -0.01 | 0.32 | -0.01% | 0.32% | 2.5% |
| 40 | 0.02 | 0.34 | 0.03% | 0.29% | 2.3% |
| 60 | -0.01 | 0.31 | -0.01% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.14 | 0.14 | 0.14 | 0.15 | 0.14 | 0.14 | 0.15 | 0.14 | 0.14 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 | 0.14 | 0.14 | 0.15 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.23 | -0.14 | 0.71 | 0.08 | 0.23 | -0.14 |
| 2013 | 0.40 | 1.08 | 0.65 | 0.82 | 0.05 | 1.08 | 0.65 |
| 2014 | -0.26 | -0.04 | -0.43 | -0.48 | -1.16 | -0.04 | -0.43 |
| 2015 | -0.23 | -0.15 | -0.56 | -0.15 | -0.86 | -0.15 | -0.56 |
| 2016 | -0.05 | -1.31 | -1.57 | -1.02 | -1.52 | -1.31 | -1.57 |
| 2017 | 0.85 | 1.77 | 1.45 | 1.62 | 0.89 | 1.77 | 1.45 |
| 2018 | -0.45 | -1.04 | -1.48 | -1.72 | -2.48 | -1.04 | -1.48 |
| 2019 | 0.05 | 0.68 | 0.26 | 0.75 | 0.02 | 0.68 | 0.26 |
| 2020 | 0.39 | 1.46 | 1.15 | 0.63 | 0.20 | 1.46 | 1.15 |
| 2021 | 0.52 | 0.53 | 0.32 | -0.09 | -0.53 | 0.53 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.34

- Top 1% of name-days: 19% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.47% against 0.57%).
- Against the market: long side 0.10% a year (Sharpe 0.11), short side 0.47% (Sharpe 0.52; positive = its names lagged the market); long share 18%. Raw: long 7.97%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -71% | -0.41% | -0.41 | 0.35 |
| mid | 77% | 0.44% | 0.46 | 0.33 |
| high | 94% | 0.54% | 0.68 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.034% | 5.9% | 1951 |
| SSYS@2004-01-02 | SSYS | -0.032% | -5.5% | 2517 |
| PI@2016-07-21 | PI | 0.032% | 5.5% | 1113 |
| BOOT@2014-10-30 | BOOT | 0.031% | 5.4% | 1471 |
| FIZ@2004-01-02 | FIZZ | -0.031% | -5.4% | 1471 |
| AMD@2004-01-02 | AMD | 0.031% | 5.4% | 1532 |
| CGNX@2004-01-02 | CGNX | -0.030% | -5.2% | 2517 |
| REGN@2004-01-02 | REGN | -0.029% | -5.1% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.029% | 5.1% | 1742 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 5.0% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00098 | 295.4% | 0.2894% | 5.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00118 | 230.9% | 0.2736% | 4.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00140 | 98.0% | -0.1374% | -2.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00096 | 121.7% | 0.1170% | 2.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00107 | 109.7% | -0.1169% | -2.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00169 | 68.6% | -0.1160% | -2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00067 | 171.6% | 0.1155% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00067 | 168.1% | -0.1133% | -2.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00105 | 106.0% | 0.1117% | 2.0% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00128 | 84.4% | 0.1081% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -196% of the gross P&L (12% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.06% against 0.12%).
- Against the market: long side -0.08% a year (Sharpe -0.08), short side 0.20% (Sharpe 0.22; positive = its names lagged the market); long share -59%. Raw: long 7.79%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -378% | -0.44% | -0.46 | 0.34 |
| mid | 160% | 0.19% | 0.20 | 0.33 |
| high | 318% | 0.37% | 0.42 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | -0.037% | -31.4% | 2517 |
| RRGB@2004-01-02 | RRGB | 0.034% | 28.9% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 27.5% | 2331 |
| TDSC@2004-01-02 | DDD | -0.032% | -27.1% | 2434 |
| SSYS@2004-01-02 | SSYS | -0.031% | -26.3% | 2517 |
| FIZ@2004-01-02 | FIZZ | -0.031% | -26.1% | 1471 |
| NFLX@2004-01-02 | NFLX | 0.029% | 24.5% | 2517 |
| SIG@2004-11-16 | SIG | 0.028% | 23.7% | 2517 |
| PI@2016-07-21 | PI | 0.027% | 23.3% | 1113 |
| BOOT@2014-10-30 | BOOT | 0.027% | 23.1% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1727% | 14.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1485% | 12.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00146 | 98.0% | -0.1429% | -12.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00091 | 108.0% | 0.0981% | 8.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00088 | 110.5% | 0.0974% | 8.3% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00132 | 71.6% | 0.0942% | 8.0% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00131 | 70.5% | 0.0924% | 7.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00091 | 101.1% | 0.0918% | 7.8% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00098 | -91.8% | 0.0899% | 7.7% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00063 | 134.8% | -0.0846% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.16 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **11,426**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
