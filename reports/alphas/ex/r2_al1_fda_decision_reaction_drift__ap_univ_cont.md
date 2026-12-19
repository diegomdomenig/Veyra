# r2_al1_fda_decision_reaction_drift__ap_univ_cont

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, the whole universe as the control group, x = clip(RZ, +-4) without threshold, decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.21** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.09 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.12 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 145% / 55% / 294% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0047 / -0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.43 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.17 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.13 | -0.02 |
| residual Sharpe after momentum and reversal | 0.09 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.06 |
| rank IC x 100 | -0.04 | -0.06 |
| IC t-stat | -0.15 | -0.31 |
| P&L t-stat, gross, unsmoothed | -0.43 | -0.08 |
| Sharpe, gross, best-net half-life | 0.21 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.06 |
| best-net half-life | 40 | 40 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.21 | **0.09** | 0.16 | 0.12 | 0.03 |
| unsmoothed (h0) | -0.13 | -0.19 | 0.07 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | 0.02 | 0.01 | -0.01 | 0.04 | 0.13 | -0.08 | 0.10 | -0.00 | -0.10 | -0.07 | -0.07 | -0.06 | 0.10 | 0.04 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | -0.13 | -3.38% | 2.42% | 19.2% |
| 2 | -0.51 | -0.17 | -2.87% | 1.65% | 13.1% |
| 5 | -0.57 | -0.29 | -3.13% | 1.29% | 10.2% |
| 10 | -0.45 | -0.21 | -2.39% | 1.03% | 8.2% |
| 20 | -0.08 | 0.13 | -0.40% | 0.79% | 6.3% |
| 40 | 0.03 | 0.21 | 0.14% | 0.62% | 5.0% |
| 60 | 0.01 | 0.18 | 0.04% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | 0.05 | -0.18 | -0.12 | 0.03 | -0.01 | -0.05 | 0.04 | 0.18 | 0.22 | 0.39 | 0.52 | 0.34 | 0.39 | 0.48 | 0.37 | 0.29 | 0.24 | 0.15 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.57 | 1.37 | 1.21 | -0.10 | -0.52 | 1.37 | 1.21 |
| 2013 | 0.30 | 1.38 | 1.15 | -0.52 | -1.10 | 1.38 | 1.15 |
| 2014 | 0.98 | 0.17 | -0.02 | -1.70 | -2.18 | 0.17 | -0.02 |
| 2015 | 0.65 | 0.11 | -0.10 | 0.64 | 0.06 | 0.11 | -0.10 |
| 2016 | 0.74 | 0.31 | 0.14 | 0.17 | -0.25 | 0.31 | 0.14 |
| 2017 | -0.40 | -0.40 | -0.65 | -0.07 | -0.59 | -0.40 | -0.65 |
| 2018 | -0.38 | -1.99 | -2.18 | -0.65 | -1.16 | -1.99 | -2.18 |
| 2019 | 0.58 | -0.28 | -0.48 | 1.99 | 1.52 | -0.28 | -0.48 |
| 2020 | -0.93 | 0.94 | 0.78 | -0.34 | -0.78 | 0.94 | 0.78 |
| 2021 | -1.51 | 0.05 | -0.10 | -1.14 | -1.62 | 0.05 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.21

- Top 1% of name-days: 145% of the gross P&L (55% of the absolute contributions); top 10 names: 294%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.56% against 1.02%).
- Against the market: long side 0.96% a year (Sharpe 0.17), short side 0.04% (Sharpe 0.01; positive = its names lagged the market); long share 96%. Raw: long 8.83%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -111% | -1.13% | -0.47 | 0.18 |
| mid | 52% | 0.53% | 0.20 | 0.21 |
| high | 159% | 1.62% | 0.43 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HZNP@2011-07-28 | HZNP | 0.986% | 97.0% | 2015 |
| INCY@2004-01-02 | INCY | 0.530% | 52.1% | 2517 |
| JNJ@2004-01-02 | JNJ | -0.501% | -49.3% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.472% | 46.5% | 2035 |
| EXEL@2004-01-02 | EXEL | 0.447% | 44.0% | 1648 |
| VRTX@2004-01-02 | VRTX | 0.396% | 39.0% | 2517 |
| HSP@2004-05-03 |  | -0.395% | -38.9% | 943 |
| LLY@2004-01-02 | LLY | 0.361% | 35.5% | 2517 |
| ARRY@2004-01-02 |  | 0.358% | 35.2% | 1015 |
| REGN@2004-01-02 | REGN | 0.329% | 32.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.04382 | 56.9% | 2.4954% | 24.6% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.04504 | 55.4% | 2.4932% | 24.6% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.06383 | -34.0% | 2.1690% | 21.4% |  |
| 2012-08-08 | HZNP@2011-07-28 | HZNP | -0.14097 | -11.0% | 1.5543% | 15.3% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.05444 | 25.4% | -1.3847% | -13.6% |  |
| 2012-08-14 | HZNP@2011-07-28 | HZNP | -0.15830 | -7.9% | 1.2573% | 12.4% |  |
| 2016-06-06 | EXEL@2004-01-02 | EXEL | 0.11041 | 11.2% | 1.2398% | 12.2% |  |
| 2012-08-20 | HZNP@2011-07-28 | HZNP | -0.16218 | -7.6% | 1.2308% | 12.1% |  |
| 2015-02-05 | HSP@2004-05-03 | HSP | -0.03352 | 35.2% | -1.1814% | -11.6% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | -0.10054 | -11.1% | 1.1199% | 11.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 36% of the gross P&L (51% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -1.01% against -0.72%).
- Against the market: long side -1.05% a year (Sharpe -0.19), short side 0.30% (Sharpe 0.06; positive = its names lagged the market); long share 141%. Raw: long 6.55%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | -0.12% | -0.04 | 0.18 |
| mid | 20% | -0.15% | -0.05 | 0.17 |
| high | 64% | -0.46% | -0.10 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -0.754% | 104.2% | 2347 |
| ARRY@2004-01-02 |  | 0.710% | -98.1% | 976 |
| AMGN@2004-01-02 | AMGN | -0.668% | 92.3% | 2347 |
| JNJ@2004-01-02 | JNJ | -0.620% | 85.7% | 2347 |
| MRK@2004-01-02 | MRK | 0.472% | -65.2% | 2347 |
| MYL@2004-01-02 |  | -0.392% | 54.2% | 2077 |
| PFE@2004-01-02 | PFE | 0.368% | -50.9% | 2347 |
| BIIB@2004-01-02 | BIIB | -0.346% | 47.7% | 2347 |
| ESPR@2013-06-26 | ESPR | 0.344% | -47.6% | 1724 |
| JAZZ@2007-06-01 | JAZZ | 0.335% | -46.3% | 2347 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.13701 | 25.4% | -3.4849% | 48.2% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.05896 | 56.9% | 3.3576% | -46.4% |  |
| 2020-10-15 | VRTX@2004-01-02 | VRTX | 0.08580 | -20.7% | -1.7756% | 24.6% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | -0.08100 | -20.3% | 1.6427% | -22.7% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.11352 | 14.3% | 1.6245% | -22.5% |  |
| 2017-05-08 | HZNP@2011-07-28 | HZNP | 0.04415 | -35.0% | -1.5471% | 21.4% |  |
| 2017-03-02 | PTCT@2013-06-20 | PTCT | -0.07711 | -19.7% | 1.5211% | -21.0% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.08163 | -18.5% | 1.5117% | -20.9% |  |
| 2016-08-05 | MRK@2004-01-02 | MRK | 0.13730 | 10.4% | 1.4290% | -19.8% |  |
| 2019-10-08 | PBYI@2012-10-19 | PBYI | -0.06167 | -21.9% | 1.3535% | -18.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.04 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **75,910**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
