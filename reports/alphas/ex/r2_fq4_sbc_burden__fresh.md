# r2_fq4_sbc_burden__fresh

The main score only in the 30 sessions after the filing that revealed it (names outside at 0).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.22** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.07 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.28 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -120% / 19% / -62% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.17 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 6% |
| event IC (scored names only), mean / t-stat | -0.0021 / -1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.68 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.94 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -2.30% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.40% / -1.23% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.22 | -0.27 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | -0.22 | -0.32 |
| residual Sharpe after momentum and reversal | -0.07 | -0.14 |
| Sharpe, gross, returns clipped at ±30% | -0.28 | -0.28 |
| rank IC x 100 | -0.24 | -0.15 |
| IC t-stat | -2.17 | -1.17 |
| P&L t-stat, gross, unsmoothed | -0.68 | -1.02 |
| Sharpe, gross, best-net half-life | -0.45 | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.42 |
| best-net half-life | 20 | 40 |
| style R² | 0.72 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.22 | **-0.07** | -0.39 | 0.01 | 0.19 |
| unsmoothed (h0) | -0.22 | -0.07 | -0.39 | 0.01 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.07 | -0.41 | -0.03 | 0.03 | -0.18 | -0.48 | 0.01 | -0.46 | 0.08 | 0.47 | 0.45 | 0.56 | 0.52 | -0.42 | 0.72 | -1.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | -0.22 | -3.78% | 2.63% | 20.8% |
| 2 | -0.71 | -0.25 | -2.87% | 1.62% | 12.8% |
| 5 | -0.67 | -0.33 | -2.53% | 1.06% | 8.4% |
| 10 | -0.66 | -0.41 | -2.37% | 0.65% | 5.2% |
| 20 | -0.64 | -0.45 | -2.30% | 0.43% | 3.4% |
| 40 | -0.66 | -0.50 | -2.34% | 0.34% | 2.7% |
| 60 | -0.68 | -0.52 | -2.40% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.23 | -0.22 | -0.22 | -0.19 | -0.19 | -0.19 | -0.21 | -0.23 | -0.21 | -0.20 | -0.19 | -0.20 | -0.17 | -0.17 | -0.16 | -0.16 | -0.17 | -0.17 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -1.04 | -2.19 | -1.04 | -2.19 | 0.24 | -0.13 |
| 2013 | 0.11 | 0.98 | -0.38 | 0.98 | -0.38 | 0.16 | -0.23 |
| 2014 | -0.06 | -0.74 | -1.78 | -0.74 | -1.78 | -1.44 | -1.74 |
| 2015 | -0.45 | -0.94 | -1.85 | -0.94 | -1.85 | -1.66 | -1.88 |
| 2016 | 0.05 | 1.61 | 0.76 | 1.61 | 0.76 | 1.54 | 1.34 |
| 2017 | -0.42 | -1.37 | -2.26 | -1.37 | -2.26 | -1.03 | -1.26 |
| 2018 | -0.68 | -1.72 | -2.65 | -1.72 | -2.65 | -1.93 | -2.15 |
| 2019 | -0.12 | 0.09 | -0.76 | 0.09 | -0.76 | -0.51 | -0.72 |
| 2020 | -0.93 | -1.44 | -1.89 | -1.44 | -1.89 | -1.56 | -1.67 |
| 2021 | 0.23 | 1.52 | 1.07 | 1.52 | 1.07 | 1.48 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.22

- Top 1% of name-days: -120% of the gross P&L (19% of the absolute contributions); top 10 names: -62%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -1.09% against -0.91%).
- Against the market: long side 0.24% a year (Sharpe 0.08), short side -1.17% (Sharpe -0.42; positive = its names lagged the market); long share -25%. Raw: long 8.12%, short -9.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -63% | 0.57% | 0.31 | 0.32 |
| mid | 77% | -0.69% | -0.38 | 0.32 |
| high | 87% | -0.78% | -0.37 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.430% | -47.5% | 1041 |
| SFIX@2017-11-17 | SFIX | -0.160% | 17.7% | 398 |
| FIZ@2004-01-02 | FIZZ | 0.160% | -17.6% | 696 |
| CWEI@2004-01-02 | CWEI | 0.134% | -14.8% | 649 |
| COST@2004-01-02 | COST | -0.132% | 14.5% | 1144 |
| URI@2004-01-02 | URI | 0.119% | -13.1% | 1240 |
| BE@2018-07-25 | BE | 0.115% | -12.7% | 278 |
| BLNK@2018-02-14 | BLNK | 0.114% | -12.5% | 173 |
| KMX@2004-01-02 | KMX | -0.110% | 12.1% | 1186 |
| DBRN@2004-01-02 | ASNA | -0.105% | 11.6% | 512 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | GME@2004-01-02 | GME | 0.02252 | 92.7% | 2.0877% | -23.1% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.02634 | 43.4% | 1.1444% | -12.7% |  |
| 2021-01-22 | GME@2004-01-02 | GME | 0.02093 | 51.1% | 1.0689% | -11.8% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | 0.02374 | 40.2% | 0.9536% | -10.5% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.02580 | -36.4% | -0.9392% | 10.4% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.01439 | 57.4% | 0.8258% | -9.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00483 | 168.1% | -0.8126% | 9.0% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.01493 | 52.1% | 0.7787% | -8.6% |  |
| 2021-01-28 | PETS@2004-01-23 | PETS | -0.02621 | -26.4% | 0.6913% | -7.6% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.01614 | 42.6% | 0.6877% | -7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.25 | -0.44 |

## Trials

Trials in this window, every evaluation counted: **19,518**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
