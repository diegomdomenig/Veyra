# r2_fc82_early_reporter_nowcast__small_mkt

__small (smaller half by market cap); neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.10 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.43 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 20% / -10% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0090 / 2.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / -0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 53% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.93.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.15 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.15 |
| residual Sharpe after momentum and reversal | 0.10 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.17 |
| rank IC x 100 | 0.11 | 0.17 |
| IC t-stat | 1.46 | 2.13 |
| P&L t-stat, gross, unsmoothed | 0.74 | 0.48 |
| Sharpe, gross, best-net half-life | 0.31 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.32 | **0.10** | 0.28 | 0.03 | 0.18 |
| unsmoothed (h0) | 0.22 | 0.12 | 0.24 | -0.00 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.10 | 0.13 | 0.02 | -0.01 | 0.09 | 0.34 | -0.04 | 0.38 | -0.00 | -0.32 | -0.32 | -0.24 | -0.23 | 0.35 | 0.31 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.22 | -1.78% | 3.01% | 23.9% |
| 2 | -0.47 | -0.12 | -2.79% | 1.96% | 15.6% |
| 5 | -0.28 | 0.09 | -1.32% | 1.56% | 12.4% |
| 10 | -0.23 | 0.15 | -1.00% | 1.42% | 11.3% |
| 20 | 0.09 | 0.30 | 0.33% | 0.58% | 4.6% |
| 40 | 0.14 | 0.32 | 0.51% | 0.44% | 3.5% |
| 60 | 0.14 | 0.31 | 0.52% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.07 | 0.04 | -0.02 | 0.01 | 0.09 | 0.10 | 0.10 | 0.07 | 0.09 | 0.07 | 0.07 | 0.13 | 0.17 | 0.19 | 0.24 | 0.16 | 0.17 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.49 | 1.27 | 1.32 | 0.76 | 1.47 | 1.25 |
| 2013 | 0.04 | 0.09 | -0.17 | -0.34 | -0.92 | 0.23 | -0.02 |
| 2014 | -0.01 | -0.35 | -0.63 | -0.13 | -0.83 | -0.46 | -0.72 |
| 2015 | 0.06 | -0.01 | -0.16 | -0.49 | -0.95 | -0.12 | -0.27 |
| 2016 | -0.28 | -1.37 | -1.52 | 0.10 | -0.40 | -1.31 | -1.45 |
| 2017 | 0.39 | 2.15 | 1.97 | 1.08 | 0.59 | 2.15 | 1.98 |
| 2018 | 0.47 | 1.84 | 1.62 | 1.39 | 0.72 | 1.99 | 1.78 |
| 2019 | 0.16 | -0.57 | -0.78 | 0.04 | -0.39 | -0.72 | -0.91 |
| 2020 | 0.48 | 0.94 | 0.78 | -0.45 | -0.82 | 0.90 | 0.74 |
| 2021 | -0.32 | -0.36 | -0.53 | 0.42 | -0.10 | -0.37 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.32

- Top 1% of name-days: -66% of the gross P&L (20% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.57% against 1.20%).
- Against the market: long side 1.43% a year (Sharpe 0.48), short side -0.22% (Sharpe -0.06; positive = its names lagged the market); long share 118%. Raw: long 9.28%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.81% | 0.35 | 0.58 |
| mid | 87% | 1.04% | 0.47 | 0.38 |
| high | -55% | -0.66% | -0.53 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.415% | -34.7% | 2284 |
| HOME@2016-08-04 |  | -0.230% | -19.3% | 607 |
| VRNT@2004-01-02 | VRNT | 0.158% | 13.2% | 2374 |
| SIG@2004-11-16 | SIG | 0.156% | 13.0% | 981 |
| ZONA@2004-01-02 | RPRX | -0.135% | -11.3% | 673 |
| BWS@2004-01-02 | CAL | 0.126% | 10.5% | 2374 |
| SGMS@2004-01-02 | SGMS | 0.124% | 10.3% | 2517 |
| RAVN@2004-01-02 |  | -0.120% | -10.0% | 2353 |
| CMTL@2004-01-02 | CMTL | 0.113% | 9.4% | 2374 |
| CRVL@2004-01-02 | CRVL | 0.108% | 9.1% | 2376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01071 | 134.8% | -1.4441% | -12.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01101 | 92.7% | -1.0211% | -8.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00758 | 124.5% | -0.9441% | -7.9% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.01167 | 76.3% | -0.8908% | -7.5% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.01263 | -57.2% | -0.7220% | -6.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00619 | 114.4% | 0.7073% | 5.9% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01219 | 57.4% | -0.6998% | -5.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00999 | 67.9% | -0.6783% | -5.7% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01177 | 51.1% | -0.6015% | -5.0% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00925 | -60.0% | 0.5547% | 4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: -47% of the gross P&L (20% of the absolute contributions); top 10 names: -48%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 1.54% against 1.36%).
- Against the market: long side 0.70% a year (Sharpe 0.13), short side 0.66% (Sharpe 0.13; positive = its names lagged the market); long share 51%. Raw: long 5.61%, short -4.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.52% | 0.12 | 0.31 |
| mid | 38% | 0.52% | 0.13 | 0.19 |
| high | 24% | 0.33% | 0.17 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 | HOME | -0.648% | -47.6% | 203 |
| BWS@2004-01-02 | CAL | 0.432% | 31.7% | 886 |
| MIK@2014-06-27 | MIK | 0.349% | 25.7% | 196 |
| CONN@2004-01-02 | CONN | -0.349% | -25.6% | 719 |
| VRNT@2004-01-02 | VRNT | 0.329% | 24.2% | 797 |
| LE@2014-04-07 | LE | 0.321% | 23.6% | 324 |
| SWB@2004-01-02 |  | -0.286% | -21.0% | 842 |
| ANF@2004-01-02 | ANF | -0.274% | -20.2% | 264 |
| ZUO@2018-04-12 | ZUO | -0.267% | -19.6% | 209 |
| METH@2004-01-09 | MEI | -0.257% | -18.9% | 854 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.04536 | -57.2% | -2.5932% | -19.1% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.03679 | 62.1% | 2.2849% | 16.8% |  |
| 2019-12-05 | HOME@2016-08-04 | HOME | 0.04815 | -35.9% | -1.7289% | -12.7% |  |
| 2021-12-03 | DOMO@2018-06-29 | DOMO | 0.06600 | -25.9% | -1.7110% | -12.6% |  |
| 2019-12-06 | BLI@2004-01-02 | BIG | 0.05236 | 31.6% | 1.6532% | 12.2% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.04041 | -40.8% | -1.6485% | -12.1% |  |
| 2020-03-13 | CTRN@2005-05-18 | CTRN | 0.05336 | 29.3% | 1.5646% | 11.5% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.02143 | 68.7% | 1.4718% | 10.8% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | 0.02533 | -54.4% | -1.3779% | -10.1% |  |
| 2017-06-02 | RH@2012-11-02 | RH | -0.05233 | -25.7% | 1.3447% | 9.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.17 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **90,435**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
