# r2_nw78_same_article_laggard__wide_h5

As __wide, decayed over rows k+1 .. k+5.

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.40 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.43 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 128% / 40% / 28% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.72 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.13 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.21 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.22 | 0.07 |
| residual Sharpe after momentum and reversal | 0.40 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.24 |
| rank IC x 100 | 0.12 | 0.18 |
| IC t-stat | 0.72 | 1.17 |
| P&L t-stat, gross, unsmoothed | 0.67 | 0.21 |
| Sharpe, gross, best-net half-life | 0.38 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.39 | **0.40** | -0.03 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.22 | 0.19 | -0.06 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | 0.01 | -0.08 | 0.14 | 0.01 | -0.07 | 0.07 | 0.00 | -0.08 | 0.02 | 0.07 | -0.02 | -0.00 | -0.02 | 0.04 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.83 | 0.22 | -6.36% | 6.87% | 54.5% |
| 2 | -1.13 | 0.39 | -3.25% | 4.13% | 32.8% |
| 5 | -0.83 | 0.38 | -1.97% | 2.63% | 20.9% |
| 10 | -0.58 | 0.37 | -1.21% | 1.74% | 13.8% |
| 20 | -0.38 | 0.35 | -0.72% | 1.13% | 9.0% |
| 40 | -0.21 | 0.36 | -0.38% | 0.77% | 6.1% |
| 60 | -0.12 | 0.38 | -0.21% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.08 | 0.17 | -0.01 | -0.38 | -0.21 | -0.17 | -0.16 | -0.19 | -0.13 | -0.17 | -0.20 | -0.18 | -0.09 | 0.00 | 0.12 | 0.27 | 0.30 | 0.41 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.46 | 0.22 | -1.64 | -0.09 | -2.55 | 1.46 | 0.79 |
| 2013 | -0.59 | -0.53 | -2.74 | -0.82 | -3.81 | 1.22 | 0.54 |
| 2014 | 0.03 | 1.70 | -1.10 | 0.69 | -2.78 | 0.79 | -0.09 |
| 2015 | 0.11 | 1.56 | -0.39 | 1.05 | -1.38 | 1.24 | 0.68 |
| 2016 | -0.16 | 0.37 | -1.36 | 0.06 | -2.12 | -0.73 | -1.25 |
| 2017 | 0.44 | -0.09 | -1.77 | -1.00 | -3.48 | 0.53 | -0.02 |
| 2018 | 0.80 | 0.29 | -1.14 | 0.42 | -1.53 | 0.37 | -0.14 |
| 2019 | 0.24 | 0.34 | -0.86 | 0.28 | -1.37 | -0.22 | -0.71 |
| 2020 | 1.11 | -0.22 | -1.32 | 0.54 | -0.91 | 0.13 | -0.23 |
| 2021 | -0.31 | 0.94 | -0.22 | 0.57 | -1.01 | 0.30 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.39

- Top 1% of name-days: 128% of the gross P&L (40% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.16% against 1.13%).
- Against the market: long side 0.71% a year (Sharpe 0.27), short side 0.48% (Sharpe 0.19; positive = its names lagged the market); long share 60%. Raw: long 8.52%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.45% | 0.34 | 0.18 |
| mid | 4% | 0.04% | 0.03 | 0.22 |
| high | 56% | 0.64% | 0.25 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BA@2004-01-02 | BA | -0.250% | -22.1% | 2517 |
| GEB@2004-01-02 | INO | -0.208% | -18.4% | 1305 |
| GME@2004-01-02 | GME | 0.156% | 13.8% | 2285 |
| NVDA@2004-01-02 | NVDA | 0.154% | 13.6% | 2517 |
| FD@2004-01-02 | M | -0.139% | -12.3% | 2496 |
| VIA.B@2004-01-02 | VIAC | 0.128% | 11.3% | 2517 |
| AMC@2013-12-18 | AMC | 0.124% | 11.0% | 1491 |
| NFLX@2004-01-02 | NFLX | 0.121% | 10.7% | 2517 |
| MGG@2004-01-02 | MGM | 0.117% | 10.4% | 2517 |
| KMRT@2004-01-02 | SHLD | 0.117% | 10.3% | 1490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.02295 | 74.6% | -1.7119% | -15.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00894 | 134.8% | 1.2055% | 10.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.01297 | 92.6% | -1.2010% | -10.6% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.02850 | 41.0% | -1.1679% | -10.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.01257 | 68.6% | 0.8626% | 7.6% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.02032 | 39.4% | 0.8007% | 7.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00537 | 103.9% | -0.5585% | -4.9% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.01162 | -47.8% | 0.5549% | 4.9% |  |
| 2020-06-25 | GEB@2004-01-02 | INO | -0.01728 | 30.9% | -0.5342% | -4.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00756 | 67.9% | 0.5130% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: 77% of the gross P&L (46% of the absolute contributions); top 10 names: -92%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.64% against 0.76%).
- Against the market: long side 0.36% a year (Sharpe 0.12), short side 0.40% (Sharpe 0.14; positive = its names lagged the market); long share 47%. Raw: long 8.22%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.21% | 0.14 | 0.18 |
| mid | 42% | 0.32% | 0.19 | 0.22 |
| high | 30% | 0.23% | 0.07 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.450% | 59.6% | 2285 |
| TSLA@2010-06-29 | TSLA | -0.214% | -28.3% | 2517 |
| BA@2004-01-02 | BA | -0.207% | -27.4% | 2517 |
| GEB@2004-01-02 | INO | -0.174% | -23.1% | 1305 |
| RENT@2004-01-02 |  | -0.153% | -20.2% | 332 |
| KSS@2004-01-02 | KSS | 0.141% | 18.7% | 2517 |
| AKS@2004-01-02 | AKS | -0.135% | -17.9% | 881 |
| MU@2004-01-02 | MU | -0.135% | -17.9% | 2517 |
| FD@2004-01-02 | M | -0.135% | -17.9% | 2496 |
| AAPL@2004-01-02 | AAPL | -0.134% | -17.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.02654 | 74.6% | -1.9796% | -26.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01453 | 134.8% | 1.9593% | 26.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.01635 | 92.7% | 1.5153% | 20.1% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.03686 | 41.0% | -1.5106% | -20.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.01499 | 92.6% | -1.3878% | -18.4% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.03400 | 39.4% | 1.3402% | 17.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.01655 | 68.6% | 1.1356% | 15.0% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | -0.02231 | 37.3% | -0.8329% | -11.0% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.01564 | -47.8% | 0.7471% | 9.9% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.02388 | -27.9% | 0.6669% | 8.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.24 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **86,781**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
