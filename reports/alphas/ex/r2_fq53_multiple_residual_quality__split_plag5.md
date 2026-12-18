# r2_fq53_multiple_residual_quality__split_plag5

Doubt test on __split, one week: separate size fits with the price input lagged 5 more sessions.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.11 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 12% / -97% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.35% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.17 |
| residual Sharpe after momentum and reversal | 0.56 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.12 |
| rank IC x 100 | -0.15 | -0.29 |
| IC t-stat | -1.11 | -1.88 |
| P&L t-stat, gross, unsmoothed | 0.39 | 0.50 |
| Sharpe, gross, best-net half-life | 0.08 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.08 |
| best-net half-life | 2 | 2 |
| style R² | 0.65 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **0.56** | -0.34 | -0.06 | 0.40 |
| unsmoothed (h0) | 0.13 | 0.56 | -0.34 | -0.06 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | -0.37 | 0.03 | -0.06 | -0.04 | -0.62 | 0.07 | -0.49 | 0.00 | 0.36 | 0.38 | 0.46 | 0.46 | -0.27 | 0.65 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.13 | -0.59% | 0.67% | 5.3% |
| 2 | -0.18 | 0.08 | -0.46% | 0.41% | 3.3% |
| 5 | -0.19 | 0.05 | -0.47% | 0.34% | 2.7% |
| 10 | -0.21 | 0.01 | -0.52% | 0.31% | 2.4% |
| 20 | -0.24 | -0.03 | -0.60% | 0.28% | 2.3% |
| 40 | -0.27 | -0.06 | -0.67% | 0.27% | 2.1% |
| 60 | -0.27 | -0.07 | -0.69% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.16 | -0.17 | -0.19 | -0.21 | -0.18 | -0.20 | -0.20 | -0.20 | -0.20 | -0.21 | -0.22 | -0.22 | -0.23 | -0.25 | -0.26 | -0.26 | -0.26 | -0.26 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 0.34 | -0.15 | 0.34 | -0.15 | 0.26 | -0.10 |
| 2013 | 0.45 | 1.02 | 0.46 | 1.02 | 0.46 | 0.96 | 0.56 |
| 2014 | 0.60 | 1.87 | 1.38 | 1.87 | 1.38 | 1.82 | 1.47 |
| 2015 | -0.32 | 0.20 | -0.23 | 0.20 | -0.23 | 0.22 | -0.08 |
| 2016 | 0.56 | 2.68 | 2.23 | 2.68 | 2.23 | 2.57 | 2.25 |
| 2017 | -0.36 | -0.78 | -1.25 | -0.78 | -1.25 | -0.96 | -1.29 |
| 2018 | -0.64 | -1.13 | -1.52 | -1.13 | -1.52 | -1.14 | -1.42 |
| 2019 | -0.60 | -0.27 | -0.60 | -0.27 | -0.60 | -0.41 | -0.64 |
| 2020 | -1.15 | -1.74 | -2.04 | -1.74 | -2.04 | -1.76 | -1.97 |
| 2021 | 0.19 | 0.94 | 0.67 | 0.94 | 0.67 | 0.93 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: 62% of the gross P&L (12% of the absolute contributions); top 10 names: -97%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.26% against 0.33%).
- Against the market: long side 0.61% a year (Sharpe 0.48), short side -0.29% (Sharpe -0.15; positive = its names lagged the market); long share 191%. Raw: long 8.49%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -70% | -0.23% | -0.24 | 0.32 |
| mid | 52% | 0.17% | 0.12 | 0.34 |
| high | 119% | 0.39% | 0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.069% | -20.9% | 565 |
| TSLA@2010-06-29 | TSLA | -0.055% | -16.7% | 2478 |
| ISIS@2004-01-02 | IONS | -0.054% | -16.3% | 2515 |
| IMMU@2004-01-02 |  | -0.051% | -15.4% | 786 |
| MPWR@2004-11-19 | MPWR | -0.049% | -14.6% | 2468 |
| RGEN@2004-01-02 | RGEN | -0.045% | -13.6% | 1911 |
| RH@2012-11-02 | RH | -0.045% | -13.6% | 2055 |
| KPTI@2013-11-06 | KPTI | 0.044% | 13.3% | 1688 |
| LYV@2005-12-22 | LYV | 0.043% | 13.0% | 2479 |
| BOOT@2014-10-30 | BOOT | -0.042% | -12.6% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00181 | 168.1% | -0.3040% | -9.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00169 | 151.2% | -0.2549% | -7.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 230.9% | 0.2405% | 7.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00133 | 170.8% | 0.2276% | 6.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00137 | 134.8% | 0.1847% | 5.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00142 | 112.2% | -0.1587% | -4.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 130.4% | 0.1569% | 4.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00197 | 76.3% | -0.1507% | -4.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00151 | 99.8% | -0.1505% | -4.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00115 | 130.0% | 0.1499% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | 0.02 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **68,966**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
