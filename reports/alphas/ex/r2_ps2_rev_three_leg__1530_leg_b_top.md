# r2_ps2_rev_three_leg__1530_leg_b_top

Minus the open -> VWAP leg (3 days, d = t to 15:30) within the more liquid half.

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.27 / -0.47 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.80 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 15% / -3% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.43 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.26 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 16.1% |
| cost-model cost a year | 2.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.98% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.38 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.08 | -0.24 |
| residual Sharpe after momentum and reversal | 0.27 | -0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.39 |
| rank IC x 100 | 0.14 | 0.11 |
| IC t-stat | 1.43 | 0.84 |
| P&L t-stat, gross, unsmoothed | 0.26 | -0.81 |
| Sharpe, gross, best-net half-life | 0.57 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.14 |
| best-net half-life | 20 | 20 |
| style R² | 0.53 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.78 | **0.27** | -0.02 | 0.79 | 0.65 |
| unsmoothed (h0) | 0.08 | -0.47 | 0.05 | 0.53 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.36 | 0.00 | -0.08 | 0.09 | 0.20 | -0.28 | -0.59 | -0.06 | -0.26 | 0.15 | 0.25 | 0.19 | 0.17 | -0.05 | 0.53 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.90 | 0.08 | -10.00% | 10.04% | 79.7% |
| 2 | -0.98 | 0.65 | -3.56% | 5.67% | 45.0% |
| 5 | -0.35 | 0.78 | -1.29% | 3.90% | 31.0% |
| 10 | -0.10 | 0.75 | -0.35% | 2.84% | 22.5% |
| 20 | -0.07 | 0.57 | -0.24% | 2.03% | 16.1% |
| 40 | -0.16 | 0.31 | -0.59% | 1.45% | 11.5% |
| 60 | -0.25 | 0.15 | -0.91% | 1.20% | 9.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.05 | 0.08 | 0.14 | 0.09 | 0.15 | 0.14 | 0.04 | -0.02 | -0.02 | 0.04 | 0.08 | -0.03 | -0.08 | -0.01 | 0.04 | 0.10 | 0.01 | -0.02 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 1.95 | -0.10 | 1.65 | -4.64 | 1.99 | 1.12 |
| 2013 | 0.01 | 2.03 | -0.28 | -0.75 | -7.31 | 1.17 | 0.02 |
| 2014 | 0.00 | -0.35 | -1.88 | -1.12 | -5.47 | -0.88 | -1.64 |
| 2015 | 0.30 | 0.33 | -1.21 | 0.48 | -3.55 | -0.59 | -1.36 |
| 2016 | -0.06 | 0.60 | -0.92 | 0.29 | -3.41 | 1.04 | 0.15 |
| 2017 | 0.34 | 2.49 | 0.17 | 1.06 | -4.34 | 1.55 | 0.30 |
| 2018 | 0.20 | 0.69 | -1.10 | 1.10 | -3.69 | -0.25 | -1.20 |
| 2019 | 0.06 | 0.63 | -0.94 | -0.54 | -4.71 | 1.33 | 0.44 |
| 2020 | -0.04 | 0.98 | 0.44 | 0.25 | -1.18 | 0.59 | 0.28 |
| 2021 | 0.11 | 0.77 | -0.00 | -0.55 | -2.60 | 0.97 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.78

- Top 1% of name-days: 48% of the gross P&L (15% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.87% against 2.86%).
- Against the market: long side 1.47% a year (Sharpe 0.57), short side 1.40% (Sharpe 0.57; positive = its names lagged the market); long share 51%. Raw: long 9.34%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.01% | -0.10 | 0.00 |
| mid | 49% | 1.41% | 0.99 | 0.34 |
| high | 51% | 1.47% | 0.55 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.060% | -2.1% | 2283 |
| PCG@2004-01-02 | PCG | 0.051% | 1.8% | 2517 |
| MVIS@2004-01-02 | MVIS | -0.044% | -1.5% | 231 |
| INHX@2004-06-04 |  | 0.044% | 1.5% | 39 |
| X@2004-01-02 | X | -0.044% | -1.5% | 2517 |
| AKS@2004-01-02 | AKS | -0.044% | -1.5% | 875 |
| PENN@2004-01-02 | PENN | -0.044% | -1.5% | 2455 |
| SCTY@2012-12-13 |  | -0.044% | -1.5% | 755 |
| SIG@2004-11-16 | SIG | 0.043% | 1.5% | 2517 |
| AVII@2004-01-02 | SRPT | 0.042% | 1.5% | 2327 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00150 | 295.4% | 0.4444% | 1.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00298 | 140.1% | 0.4176% | 1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00240 | 134.8% | -0.3238% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00274 | 95.2% | -0.2612% | -0.9% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00290 | 77.5% | 0.2246% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00096 | 199.7% | 0.1921% | 0.7% |  |
| 2015-12-01 | TERP@2014-07-18 | TERP | 0.00588 | 32.6% | 0.1917% | 0.7% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00261 | 73.1% | 0.1905% | 0.7% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00285 | -64.1% | -0.1827% | -0.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00193 | 92.7% | -0.1792% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: -7% of the gross P&L (12% of the absolute contributions); top 10 names: -72%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.37% against 0.29%).
- Against the market: long side -0.26% a year (Sharpe -0.11), short side 0.55% (Sharpe 0.23; positive = its names lagged the market); long share -90%. Raw: long 7.62%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 216% | 0.63% | 0.43 | 0.34 |
| high | -116% | -0.34% | -0.14 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.155% | -53.0% | 2249 |
| NVAX@2004-01-02 | NVAX | -0.071% | -24.5% | 906 |
| TLRY@2018-07-19 | TLRY | 0.063% | 21.6% | 586 |
| AVII@2004-01-02 | SRPT | 0.055% | 18.9% | 2224 |
| Z@2011-07-20 | Z | -0.055% | -18.8% | 2390 |
| W@2014-10-02 | W | -0.054% | -18.4% | 1573 |
| SIG@2004-11-16 | SIG | 0.049% | 16.9% | 2376 |
| PBCT@2007-05-14 | PBCT | 0.045% | 15.4% | 2517 |
| RDFN@2017-07-28 | RDFN | -0.045% | -15.4% | 497 |
| ERI@2014-09-22 | CZR | -0.043% | -14.9% | 877 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00148 | 295.4% | 0.4381% | 15.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00246 | 134.8% | -0.3322% | -11.4% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00363 | -57.8% | 0.2097% | 7.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00216 | 87.0% | -0.1880% | -6.5% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00243 | 72.9% | -0.1773% | -6.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00188 | 92.7% | -0.1743% | -6.0% |  |
| 2021-02-02 | NABI@2004-01-02 | VXRT | -0.00333 | 49.8% | -0.1662% | -5.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00078 | 199.7% | 0.1553% | 5.3% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00256 | -60.0% | -0.1538% | -5.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00194 | 74.6% | -0.1449% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.10 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **77,058**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
