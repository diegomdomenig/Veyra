# r2_ea1_surp_firmz__xear

EA1 main score less its cross-sectional fit on the 15:30 announcement reaction (both decayed over 42 sessions): the part of the surprise the first reaction did not price.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.41 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -140% / 14% / -45% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.44 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 3.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | 0.01 |
| residual Sharpe after momentum and reversal | 0.41 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.41 |
| rank IC x 100 | 0.18 | 0.24 |
| IC t-stat | 3.44 | 3.81 |
| P&L t-stat, gross, unsmoothed | -0.07 | 0.03 |
| Sharpe, gross, best-net half-life | 0.39 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.41** | 0.04 | -0.03 | 0.03 |
| unsmoothed (h0) | -0.03 | -0.08 | 0.04 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.14 | -0.20 | 0.04 | 0.02 | -0.04 | 0.08 | 0.10 | 0.03 | 0.09 | -0.09 | -0.08 | 0.08 | -0.01 | 0.04 | 0.09 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.39 | -0.03 | -2.20% | 1.92% | 15.3% |
| 2 | -1.18 | -0.16 | -1.71% | 1.24% | 9.9% |
| 5 | -0.91 | -0.11 | -1.23% | 0.85% | 6.7% |
| 10 | -0.64 | -0.01 | -0.86% | 0.60% | 4.8% |
| 20 | -0.38 | 0.12 | -0.53% | 0.46% | 3.7% |
| 40 | -0.14 | 0.29 | -0.20% | 0.38% | 3.0% |
| 60 | -0.01 | 0.39 | -0.01% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.16 | 0.16 | 0.16 | 0.18 | 0.18 | 0.17 | 0.16 | 0.18 | 0.19 | 0.18 | 0.17 | 0.16 | 0.17 | 0.19 | 0.17 | 0.17 | 0.18 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.92 | -1.13 | -1.55 | -2.07 | -0.92 | -1.13 |
| 2013 | 0.25 | 0.62 | 0.01 | 2.45 | 0.55 | 0.62 | 0.01 |
| 2014 | 0.02 | 0.51 | -0.05 | -0.43 | -2.30 | 0.51 | -0.05 |
| 2015 | 0.51 | 2.17 | 1.69 | 2.26 | 0.78 | 2.17 | 1.69 |
| 2016 | 0.04 | -1.56 | -1.98 | -1.30 | -2.86 | -1.56 | -1.98 |
| 2017 | 0.29 | 0.87 | 0.35 | 0.65 | -1.17 | 0.87 | 0.35 |
| 2018 | 0.27 | 0.61 | 0.11 | 0.28 | -1.59 | 0.61 | 0.11 |
| 2019 | -0.23 | -0.96 | -1.40 | -2.02 | -3.67 | -0.96 | -1.40 |
| 2020 | 0.10 | 0.58 | 0.18 | -1.06 | -2.20 | 0.58 | 0.18 |
| 2021 | 0.62 | 2.85 | 2.51 | 2.20 | 0.70 | 2.85 | 2.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: -140% of the gross P&L (14% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.59% against 0.58%).
- Against the market: long side 0.47% a year (Sharpe 0.51), short side 0.09% (Sharpe 0.08; positive = its names lagged the market); long share 84%. Raw: long 8.16%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.33% | 0.38 | 0.31 |
| mid | 43% | 0.25% | 0.24 | 0.33 |
| high | -1% | -0.00% | -0.00 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TITN@2007-12-06 | TITN | 0.064% | 11.0% | 1043 |
| STMP@2004-01-02 |  | 0.058% | 10.0% | 2332 |
| NAV@2004-01-02 |  | -0.057% | -9.8% | 2302 |
| APOL@2004-01-02 |  | -0.054% | -9.3% | 1176 |
| ADM@2004-01-02 | ADM | -0.051% | -8.8% | 2408 |
| SGMS@2004-01-02 | SGMS | -0.046% | -8.0% | 2366 |
| MIND@2004-01-02 | MIND | -0.044% | -7.7% | 353 |
| TSLA@2010-06-29 | TSLA | -0.044% | -7.7% | 2374 |
| NVAX@2004-01-02 | NVAX | -0.044% | -7.6% | 928 |
| BF.B@2004-01-02 | BF.B | -0.041% | -7.0% | 2408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.05060 | 17.6% | -0.8919% | -15.5% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04558 | -15.2% | 0.6919% | 12.0% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.05123 | 11.0% | -0.5632% | -9.8% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05975 | 7.3% | 0.4369% | 7.6% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05711 | 7.6% | -0.4351% | -7.6% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05761 | 7.3% | -0.4221% | -7.3% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.06402 | -6.4% | -0.4088% | -7.1% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08067 | -5.0% | 0.4067% | 7.1% |  |
| 2012-06-12 | DBRN@2004-01-02 | ASNA | -0.06098 | 6.6% | -0.4041% | -7.0% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.08788 | 4.6% | -0.4021% | -7.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 1937% of the gross P&L (15% of the absolute contributions); top 10 names: -109%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.06% against -0.04%).
- Against the market: long side 0.78% a year (Sharpe 0.54), short side -0.84% (Sharpe -0.54; positive = its names lagged the market); long share -1448%. Raw: long 8.48%, short -8.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 300% | -0.12% | -0.13 | 0.30 |
| mid | 319% | -0.13% | -0.12 | 0.32 |
| high | -519% | 0.21% | 0.21 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.111% | 272.4% | 1550 |
| MW@2004-01-02 | TLRD | -0.070% | 171.6% | 1194 |
| SIG@2004-11-16 | SIG | 0.060% | -146.3% | 1526 |
| APOL@2004-01-02 |  | -0.060% | 146.1% | 748 |
| LE@2014-04-07 | LE | 0.058% | -142.4% | 1106 |
| CASY@2004-01-02 | CASY | 0.057% | -140.6% | 1528 |
| RAD@2004-01-02 | RAD | 0.056% | -137.4% | 908 |
| SCHN@2004-01-02 | SCHN | 0.054% | -132.1% | 1596 |
| ZUMZ@2005-05-06 | ZUMZ | 0.049% | -119.4% | 1489 |
| TSRO@2012-06-28 | TSRO | -0.049% | 119.1% | 924 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.07000 | 17.6% | -1.2340% | 302.9% |  |
| 2012-06-12 | DBRN@2004-01-02 | ASNA | -0.08303 | 6.6% | -0.5502% | 135.1% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03017 | -15.2% | 0.4579% | -112.4% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03731 | 11.0% | -0.4102% | 100.7% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05435 | 7.3% | -0.3983% | 97.7% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05210 | 7.6% | -0.3968% | 97.4% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.05787 | -6.4% | -0.3695% | 90.7% |  |
| 2012-06-19 | TITN@2007-12-06 | TITN | 0.07068 | 4.8% | 0.3426% | -84.1% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.04673 | 7.3% | 0.3417% | -83.9% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.04912 | -6.8% | 0.3340% | -82.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.15 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **13,694**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
