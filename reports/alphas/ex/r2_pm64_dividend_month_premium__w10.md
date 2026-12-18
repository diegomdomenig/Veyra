# r2_pm64_dividend_month_premium__w10

Main on a 10-session window: predicted ex-date 1-10 sessions ahead.

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.13 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.07 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 255% / 15% / -242% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.54 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.79 |
| Sharpe, net, traded one session later | -0.93 |
| Sharpe, net of the cost model ($100M) | -1.74 |
| annual return, net of 5 bps | -1.28% |
| daily turnover | 8.3% |
| cost-model cost a year | 2.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / -0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.11 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.01 | -0.15 |
| residual Sharpe after momentum and reversal | -0.13 | -0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | -0.15 |
| rank IC x 100 | -0.22 | -0.30 |
| IC t-stat | -1.54 | -2.10 |
| P&L t-stat, gross, unsmoothed | -0.05 | -0.51 |
| Sharpe, gross, best-net half-life | 0.01 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 | -0.90 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.07 | **-0.13** | 0.06 | 0.03 | 0.10 |
| unsmoothed (h0) | -0.01 | -0.14 | 0.03 | 0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.24 | -0.03 | 0.01 | 0.21 | 0.43 | -0.13 | 0.33 | -0.01 | -0.42 | -0.30 | -0.28 | -0.25 | 0.37 | 0.41 | -1.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.70 | -0.01 | -3.10% | 2.83% | 22.5% |
| 2 | -2.31 | -0.08 | -2.45% | 2.11% | 16.8% |
| 5 | -2.08 | 0.00 | -2.03% | 1.79% | 14.2% |
| 10 | -1.79 | 0.07 | -1.74% | 1.56% | 12.3% |
| 20 | -1.47 | 0.05 | -1.56% | 1.37% | 10.9% |
| 40 | -1.07 | 0.06 | -1.35% | 1.17% | 9.3% |
| 60 | -0.91 | 0.01 | -1.28% | 1.04% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.24 | -0.26 | -0.27 | -0.24 | -0.17 | -0.17 | -0.15 | -0.15 | -0.12 | -0.14 | -0.12 | -0.14 | -0.15 | -0.19 | -0.24 | -0.25 | -0.31 | -0.35 | -0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.79 | -1.32 | 2.44 | -0.72 | 0.20 | -0.86 |
| 2013 | -0.09 | 0.02 | -2.19 | 0.54 | -2.52 | 0.26 | -0.97 |
| 2014 | -0.65 | -1.40 | -3.88 | -0.30 | -3.71 | -1.29 | -2.67 |
| 2015 | -0.71 | 0.63 | -1.41 | 0.17 | -2.66 | 0.02 | -1.18 |
| 2016 | -0.96 | -1.46 | -3.34 | -2.03 | -4.80 | -1.41 | -2.39 |
| 2017 | -0.10 | 0.44 | -1.84 | -1.00 | -3.85 | 0.53 | -0.80 |
| 2018 | 0.41 | 1.42 | -0.59 | -0.73 | -3.45 | 2.16 | 0.99 |
| 2019 | -0.07 | 0.78 | -1.17 | -0.61 | -3.37 | -0.09 | -1.17 |
| 2020 | 1.00 | 0.26 | -0.94 | 0.99 | -0.83 | 0.65 | 0.11 |
| 2021 | -0.92 | -0.82 | -2.48 | 0.18 | -2.51 | -0.92 | -1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.07

- Top 1% of name-days: 255% of the gross P&L (15% of the absolute contributions); top 10 names: -242%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.07% against 0.07%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side 0.08% (Sharpe 0.04; positive = its names lagged the market); long share -6%. Raw: long 7.85%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -379% | -0.26% | -0.43 | 0.30 |
| mid | 238% | 0.16% | 0.26 | 0.31 |
| high | 241% | 0.17% | 0.28 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LNC@2004-01-02 | LNC | 0.038% | 55.9% | 2517 |
| CY@2004-01-02 |  | -0.034% | -49.7% | 2096 |
| KSS@2004-01-02 | KSS | -0.030% | -44.0% | 2517 |
| TUP@2004-01-02 | TUP | 0.030% | 43.7% | 2368 |
| TK@2004-01-02 | TK | -0.029% | -42.8% | 1742 |
| EBIX@2004-01-02 | EBIX | -0.029% | -42.2% | 2517 |
| MW@2004-01-02 | TLRD | -0.028% | -41.3% | 1948 |
| SPR@2006-11-21 | SPR | -0.028% | -41.2% | 2517 |
| SIX@2010-06-21 | SIX | -0.028% | -40.6% | 2517 |
| ORA@2004-11-11 | ORA | -0.027% | -39.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00164 | 124.5% | 0.2042% | 29.8% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00284 | 71.5% | 0.2029% | 29.6% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00228 | 85.2% | 0.1941% | 28.3% |  |
| 2019-09-12 | MW@2004-01-02 | TLRD | 0.00544 | -29.8% | -0.1623% | -23.7% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00207 | 65.8% | 0.1365% | 19.9% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | 0.00369 | 35.6% | 0.1316% | 19.2% |  |
| 2013-05-06 | ABFS@2004-01-02 | ABFS | 0.00294 | 39.6% | 0.1165% | 17.0% |  |
| 2020-03-24 | DSW@2005-06-29 | DBI | 0.00332 | 33.5% | 0.1113% | 16.2% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00219 | -50.5% | -0.1104% | -16.1% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00138 | 76.6% | -0.1058% | -15.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: -12859% of the gross P&L (20% of the absolute contributions); top 10 names: 696%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against -0.02%).
- Against the market: long side -0.24% a year (Sharpe -0.12), short side 0.24% (Sharpe 0.13; positive = its names lagged the market); long share -15437%. Raw: long 7.61%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | -0.02% | -0.02 | 0.30 |
| mid | 1789% | -0.27% | -0.35 | 0.31 |
| high | -1792% | 0.27% | 0.36 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IHP@2004-01-02 | DIN | -0.073% | 477.5% | 2517 |
| CODI@2006-05-11 | CODI | 0.067% | -438.3% | 2411 |
| BWS@2004-01-02 | CAL | -0.058% | 376.2% | 2517 |
| SSW@2005-08-09 | ATCO | 0.057% | -374.1% | 2517 |
| BKE@2004-01-02 | BKE | -0.048% | 312.9% | 2517 |
| AL@2011-04-19 | AL | -0.045% | 292.6% | 2454 |
| MW@2004-01-02 | TLRD | -0.044% | 288.6% | 1948 |
| SPR@2006-11-21 | SPR | -0.042% | 275.1% | 2517 |
| MWD@2004-01-02 | MS | 0.040% | -259.2% | 2517 |
| EWBC@2004-01-02 | EWBC | 0.039% | -255.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00457 | 71.5% | 0.3268% | -213.6% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00346 | 85.2% | 0.2947% | -192.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00373 | 62.9% | 0.2351% | -153.6% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00471 | -44.2% | -0.2082% | 136.0% |  |
| 2020-03-18 | SKYW@2004-01-02 | SKYW | 0.00441 | -44.8% | -0.1978% | 129.3% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.00492 | -39.9% | -0.1962% | 128.3% |  |
| 2020-03-17 | DSW@2005-06-29 | DBI | 0.00597 | -31.4% | -0.1876% | 122.6% |  |
| 2020-03-17 | BWS@2004-01-02 | CAL | 0.00545 | -32.5% | -0.1769% | 115.6% |  |
| 2020-03-17 | PLCE@2004-01-02 | PLCE | 0.00594 | -29.1% | -0.1731% | 113.1% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | 0.00444 | -38.6% | -0.1715% | 112.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.17 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **57,332**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
