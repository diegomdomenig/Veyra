# r2_fc82_early_reporter_nowcast__pre2

N = mean clipped (+-3) revenue_sue of the firm's 15 KNN peers (D10) whose latest released quarter ends within 45 days of its expected period end (at least 3), each dated at the peer's own release; held only until the close two sessions before the expected release date E_R (the drift before the release; FC82 e).

Family FU-C, catalogue idea FC82; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.28 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.55 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 22% / -6% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.74 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 0.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.27 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.01 | 0.00 |
| residual Sharpe after momentum and reversal | 0.28 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.35 |
| rank IC x 100 | 0.05 | 0.09 |
| IC t-stat | 0.74 | 1.31 |
| P&L t-stat, gross, unsmoothed | 0.02 | 0.01 |
| Sharpe, gross, best-net half-life | 0.44 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.44 | **0.28** | 0.22 | 0.03 | 0.15 |
| unsmoothed (h0) | 0.01 | -0.06 | 0.13 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | 0.21 | 0.09 | -0.11 | 0.14 | 0.32 | -0.06 | 0.35 | -0.01 | -0.33 | -0.29 | -0.26 | -0.26 | 0.34 | 0.31 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | 0.01 | -4.36% | 4.24% | 33.7% |
| 2 | -0.31 | 0.23 | -1.51% | 2.49% | 19.7% |
| 5 | -0.53 | 0.00 | -2.08% | 1.90% | 15.1% |
| 10 | -0.47 | 0.06 | -1.63% | 1.60% | 12.7% |
| 20 | 0.12 | 0.43 | 0.33% | 0.59% | 4.6% |
| 40 | 0.18 | 0.44 | 0.47% | 0.44% | 3.5% |
| 60 | 0.19 | 0.44 | 0.50% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.08 | 0.14 | 0.14 | 0.14 | 0.18 | 0.16 | 0.16 | 0.17 | 0.15 | 0.09 | 0.09 | 0.04 | 0.08 | 0.07 | 0.10 | 0.12 | 0.08 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.50 | 0.16 | -0.53 | -1.64 | 0.54 | 0.21 |
| 2013 | 0.08 | -0.24 | -0.58 | 0.95 | -0.16 | -0.38 | -0.69 |
| 2014 | 0.02 | 1.23 | 0.88 | -0.75 | -2.09 | 1.08 | 0.75 |
| 2015 | -0.24 | -0.02 | -0.25 | -1.35 | -2.42 | -0.03 | -0.26 |
| 2016 | 0.02 | -1.70 | -1.96 | -0.02 | -1.25 | -1.64 | -1.88 |
| 2017 | 0.09 | 1.91 | 1.63 | -0.67 | -1.86 | 2.06 | 1.80 |
| 2018 | 0.49 | 1.81 | 1.48 | 1.30 | 0.26 | 2.00 | 1.70 |
| 2019 | 0.14 | 1.05 | 0.76 | 0.82 | -0.36 | 0.81 | 0.53 |
| 2020 | 0.10 | 0.83 | 0.62 | -0.34 | -0.97 | 0.94 | 0.74 |
| 2021 | -0.16 | -0.21 | -0.43 | 0.63 | -0.20 | -0.25 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.44

- Top 1% of name-days: -10% of the gross P&L (22% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.38% against 1.15%).
- Against the market: long side 1.25% a year (Sharpe 0.55), short side -0.09% (Sharpe -0.04; positive = its names lagged the market); long share 107%. Raw: long 9.12%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.29% | 0.19 | 0.31 |
| mid | 27% | 0.31% | 0.21 | 0.34 |
| high | 48% | 0.55% | 0.38 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 |  | -0.196% | -17.0% | 607 |
| KFY@2004-01-02 | KFY | -0.141% | -12.2% | 2517 |
| GME@2004-01-02 | GME | -0.137% | -11.9% | 2285 |
| CONN@2004-01-02 | CONN | 0.136% | 11.8% | 1928 |
| PANW@2012-07-20 | PANW | 0.135% | 11.7% | 1874 |
| KMRT@2004-01-02 | SHLD | 0.130% | 11.3% | 1490 |
| ANF@2004-01-02 | ANF | -0.130% | -11.3% | 2517 |
| PSTG@2015-10-07 | PSTG | 0.122% | 10.5% | 1118 |
| BBBY@2004-01-02 | BBBY | 0.116% | 10.0% | 2496 |
| SAI@2006-10-13 | LDOS | -0.106% | -9.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00941 | 76.3% | -0.7183% | -6.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00494 | 134.8% | -0.6655% | -5.8% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.01078 | -57.2% | -0.6165% | -5.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00446 | 114.4% | 0.5104% | 4.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00507 | 92.7% | -0.4701% | -4.1% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.00963 | 46.3% | 0.4458% | 3.9% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.00854 | -50.7% | -0.4330% | -3.8% |  |
| 2019-06-05 | GME@2004-01-02 | GME | -0.01081 | -35.5% | 0.3844% | 3.3% |  |
| 2019-06-06 | CIEN@2004-01-02 | CIEN | 0.01374 | 26.8% | 0.3681% | 3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00216 | 168.1% | -0.3636% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: 440% of the gross P&L (23% of the absolute contributions); top 10 names: 1780%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.07% against 0.03%).
- Against the market: long side 1.09% a year (Sharpe 0.25), short side -1.05% (Sharpe -0.30; positive = its names lagged the market); long share 2935%. Raw: long 5.48%, short -5.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2587% | -0.76% | -0.23 | 0.18 |
| mid | 361% | 0.11% | 0.04 | 0.19 |
| high | 2326% | 0.69% | 0.28 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RH@2012-11-02 | RH | 0.673% | 2278.4% | 617 |
| ANF@2004-01-02 | ANF | -0.601% | -2035.9% | 199 |
| RAD@2004-01-02 | RAD | 0.466% | 1577.6% | 133 |
| HOME@2016-08-04 | HOME | -0.456% | -1543.4% | 189 |
| GIII@2004-01-02 | GIII | -0.436% | -1475.5% | 934 |
| CONN@2004-01-02 | CONN | -0.360% | -1220.1% | 684 |
| GES@2004-01-02 | GES | 0.359% | 1214.7% | 856 |
| SIG@2004-11-16 | SIG | 0.301% | 1018.4% | 769 |
| BBBY@2004-01-02 | BBBY | 0.297% | 1005.1% | 441 |
| GME@2004-01-02 | GME | 0.284% | 961.0% | 710 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.05653 | 62.1% | 3.5106% | 1190.2% |  |
| 2020-03-16 | RH@2012-11-02 | RH | -0.11579 | -23.7% | 2.7387% | 928.5% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.03526 | 60.2% | -2.1233% | -719.9% |  |
| 2013-07-18 | SVU@2004-01-02 | SVU | -0.11601 | 16.8% | -1.9536% | -662.3% |  |
| 2021-03-08 | GME@2004-01-02 | GME | 0.04523 | 41.2% | 1.8639% | 631.9% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.06145 | -27.8% | -1.7090% | -579.4% |  |
| 2020-03-12 | CONN@2004-01-02 | CONN | 0.08010 | -21.1% | -1.6937% | -574.2% |  |
| 2016-12-06 | FRAN@2011-07-22 | FRAN | 0.05873 | 28.8% | 1.6894% | 572.8% |  |
| 2020-03-17 | HOME@2016-08-04 | HOME | 0.08754 | -18.9% | -1.6571% | -561.8% |  |
| 2020-03-13 | RH@2012-11-02 | RH | -0.11034 | 14.3% | -1.5728% | -533.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.03 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **89,763**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
