# r2_xs18_ea_drift_news_silence__rev_small

revenue_sue only, catalogue multiplier, small half only (catalogue (c) on the component that drifts there).

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.31 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.64 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -33% / 18% / -7% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.67 |
| IC t-stat (Newey-West, 10 lags) | 4.86 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0051 / 3.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 1.26% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.02% / -0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.48 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.20 | 0.32 |
| residual Sharpe after momentum and reversal | 0.31 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.55 |
| rank IC x 100 | 0.31 | 0.40 |
| IC t-stat | 4.86 | 5.64 |
| P&L t-stat, gross, unsmoothed | 0.60 | 1.00 |
| Sharpe, gross, best-net half-life | 0.51 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.53 | **0.31** | 0.53 | 0.07 | 0.43 |
| unsmoothed (h0) | 0.20 | -0.09 | 0.49 | 0.12 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | 0.20 | 0.03 | -0.03 | 0.12 | 0.58 | -0.09 | 0.44 | 0.08 | -0.39 | -0.36 | -0.25 | -0.27 | 0.56 | 0.61 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.20 | -1.77% | 2.40% | 19.1% |
| 2 | -0.18 | 0.24 | -0.77% | 1.51% | 12.0% |
| 5 | 0.10 | 0.43 | 0.37% | 1.03% | 8.2% |
| 10 | 0.27 | 0.53 | 1.01% | 0.70% | 5.6% |
| 20 | 0.32 | 0.52 | 1.16% | 0.51% | 4.0% |
| 40 | 0.32 | 0.50 | 1.20% | 0.41% | 3.2% |
| 60 | 0.34 | 0.51 | 1.26% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.34 | 0.32 | 0.35 | 0.34 | 0.32 | 0.32 | 0.32 | 0.32 | 0.34 | 0.35 | 0.35 | 0.35 | 0.33 | 0.32 | 0.29 | 0.30 | 0.29 | 0.32 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -0.67 | -1.08 | -0.91 | -1.93 | -0.92 | -1.20 |
| 2013 | 0.09 | -0.69 | -1.21 | -1.28 | -2.36 | 0.04 | -0.30 |
| 2014 | 0.24 | 1.12 | 0.70 | 1.35 | 0.27 | 1.75 | 1.47 |
| 2015 | 0.40 | 1.55 | 1.26 | 0.65 | -0.10 | 1.17 | 0.98 |
| 2016 | 0.05 | -1.29 | -1.55 | -1.36 | -1.97 | -1.46 | -1.63 |
| 2017 | 0.55 | 2.19 | 1.86 | 2.42 | 1.60 | 2.29 | 2.09 |
| 2018 | 0.62 | 2.11 | 1.72 | 1.37 | 0.44 | 1.55 | 1.33 |
| 2019 | 0.30 | -0.05 | -0.37 | -0.06 | -0.80 | -0.02 | -0.24 |
| 2020 | 0.40 | 1.13 | 0.99 | 0.90 | 0.54 | 1.15 | 1.04 |
| 2021 | 0.43 | -0.08 | -0.29 | -0.57 | -0.96 | -0.14 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.53

- Top 1% of name-days: -33% of the gross P&L (18% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 2.29% against 1.96%).
- Against the market: long side 2.13% a year (Sharpe 0.74), short side -0.19% (Sharpe -0.06; positive = its names lagged the market); long share 110%. Raw: long 9.99%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.35% | 0.68 | 0.58 |
| mid | 54% | 1.05% | 0.50 | 0.38 |
| high | -23% | -0.44% | -0.41 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.177% | -9.0% | 970 |
| SGMS@2004-01-02 | SGMS | -0.123% | -6.3% | 2517 |
| QLYS@2012-09-28 | QLYS | 0.086% | 4.4% | 1734 |
| EDIT@2016-02-03 | EDIT | 0.085% | 4.3% | 667 |
| URBN@2004-01-02 | URBN | -0.083% | -4.2% | 1539 |
| APPY@2007-08-28 | RIOT | -0.082% | -4.2% | 226 |
| SPSC@2010-04-22 | SPSC | 0.079% | 4.0% | 1486 |
| BOOT@2014-10-30 | BOOT | 0.076% | 3.8% | 1413 |
| EXPI@2018-05-21 | EXPI | 0.075% | 3.8% | 286 |
| ITMN@2004-01-02 |  | -0.075% | -3.8% | 608 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00781 | 134.8% | -1.0537% | -5.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00537 | 170.8% | -0.9164% | -4.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00756 | 92.7% | -0.7007% | -3.6% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.01125 | 52.1% | -0.5865% | -3.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00820 | 67.9% | -0.5564% | -2.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00328 | 168.1% | -0.5507% | -2.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00875 | -60.0% | 0.5253% | 2.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00542 | 85.3% | 0.4624% | 2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00366 | 103.9% | -0.3805% | -1.9% |  |
| 2021-02-04 | GME@2004-01-02 | GME | -0.00865 | -42.1% | 0.3642% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: -188% of the gross P&L (19% of the absolute contributions); top 10 names: -140%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.36% against 0.88%).
- Against the market: long side 1.79% a year (Sharpe 0.55), short side -0.94% (Sharpe -0.25; positive = its names lagged the market); long share 211%. Raw: long 9.66%, short -8.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 143% | 1.26% | 0.53 | 0.59 |
| mid | 56% | 0.50% | 0.20 | 0.37 |
| high | -99% | -0.87% | -0.50 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.544% | -61.8% | 511 |
| PRGS@2004-01-02 | PRGS | -0.235% | -26.7% | 1600 |
| DOMO@2018-06-29 | DOMO | 0.161% | 18.2% | 377 |
| APOL@2004-01-02 |  | -0.130% | -14.8% | 472 |
| STRP@2013-08-01 | STRP | -0.129% | -14.6% | 318 |
| BBBY@2004-01-02 | BBBY | -0.124% | -14.1% | 387 |
| KFY@2004-01-02 | KFY | -0.114% | -13.0% | 1601 |
| URBN@2004-01-02 | URBN | -0.110% | -12.5% | 568 |
| APPY@2007-08-28 | RIOT | -0.105% | -11.9% | 154 |
| FTK@2005-07-27 | FTK | 0.103% | 11.7% | 839 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01839 | 134.8% | -2.4802% | -28.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01951 | 92.7% | -1.8085% | -20.6% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.02190 | 51.1% | -1.1187% | -12.7% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.02095 | -44.3% | 0.9280% | 10.6% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.01777 | 52.1% | -0.9264% | -10.5% |  |
| 2019-01-16 | UNFI@2004-01-02 | UNFI | 0.02961 | 28.3% | 0.8375% | 9.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.01388 | -60.0% | 0.8326% | 9.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01224 | 67.9% | -0.8310% | -9.4% |  |
| 2012-01-24 | PRGS@2004-01-02 | PRGS | -0.13989 | 5.2% | -0.7327% | -8.3% |  |
| 2012-01-19 | PRGS@2004-01-02 | PRGS | -0.15683 | 4.5% | -0.7014% | -8.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.29 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **28,422**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
