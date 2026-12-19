# r2_fc82_early_reporter_nowcast__z

N = mean clipped (+-3) revenue_sue of the firm's 15 KNN peers (D10) whose latest released quarter ends within 45 days of its expected period end (at least 3), each dated at the peer's own release; while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names; z transform (the size of N sizes the bet).

Family FU-C, catalogue idea FC82; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.70 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 21% / -14% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.14 |
| IC t-stat (Newey-West, 10 lags) | 2.82 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 2.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 67% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.38 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.38 |
| residual Sharpe after momentum and reversal | 0.46 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.51 |
| rank IC x 100 | 0.19 | 0.17 |
| IC t-stat | 2.82 | 2.42 |
| P&L t-stat, gross, unsmoothed | 1.44 | 1.25 |
| Sharpe, gross, best-net half-life | 0.61 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.18 |
| best-net half-life | 40 | 40 |
| style R² | 0.39 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.61 | **0.46** | 0.26 | 0.02 | 0.20 |
| unsmoothed (h0) | 0.44 | 0.46 | 0.18 | -0.12 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.08 | 0.24 | 0.08 | -0.11 | 0.14 | 0.39 | -0.06 | 0.40 | 0.01 | -0.35 | -0.33 | -0.28 | -0.29 | 0.38 | 0.39 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.44 | -1.35% | 4.27% | 33.9% |
| 2 | -0.19 | 0.29 | -1.12% | 2.63% | 20.9% |
| 5 | -0.21 | 0.29 | -0.89% | 1.92% | 15.2% |
| 10 | -0.11 | 0.39 | -0.36% | 1.42% | 11.2% |
| 20 | 0.29 | 0.60 | 0.78% | 0.59% | 4.7% |
| 40 | 0.35 | 0.61 | 0.91% | 0.44% | 3.5% |
| 60 | 0.33 | 0.57 | 0.87% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.08 | 0.10 | 0.10 | 0.15 | 0.12 | 0.14 | 0.14 | 0.13 | 0.15 | 0.12 | 0.13 | 0.09 | 0.08 | 0.07 | 0.08 | 0.11 | 0.13 | 0.07 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.69 | 0.30 | 0.58 | -0.28 | 0.69 | 0.30 |
| 2013 | 0.26 | -0.09 | -0.49 | 0.93 | -0.02 | -0.09 | -0.49 |
| 2014 | 0.15 | 1.35 | 0.99 | 1.17 | 0.51 | 1.35 | 0.99 |
| 2015 | 0.24 | 0.16 | -0.08 | 0.73 | -0.01 | 0.16 | -0.08 |
| 2016 | 0.04 | -1.51 | -1.77 | 0.29 | -0.34 | -1.51 | -1.77 |
| 2017 | 0.42 | 2.24 | 1.94 | 1.14 | 0.37 | 2.24 | 1.94 |
| 2018 | 0.39 | 2.16 | 1.83 | 0.62 | -0.06 | 2.16 | 1.83 |
| 2019 | 0.14 | 0.76 | 0.48 | -0.30 | -0.81 | 0.76 | 0.48 |
| 2020 | 0.22 | 1.36 | 1.17 | -0.15 | -0.59 | 1.36 | 1.17 |
| 2021 | -0.09 | -0.26 | -0.47 | 0.39 | -0.29 | -0.26 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.61

- Top 1% of name-days: 10% of the gross P&L (21% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.81% against 1.60%).
- Against the market: long side 1.34% a year (Sharpe 0.59), short side 0.28% (Sharpe 0.17; positive = its names lagged the market); long share 83%. Raw: long 9.20%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.45% | 0.32 | 0.30 |
| mid | 30% | 0.48% | 0.36 | 0.34 |
| high | 42% | 0.67% | 0.45 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 |  | -0.150% | -9.4% | 607 |
| GME@2004-01-02 | GME | -0.123% | -7.7% | 2285 |
| KMRT@2004-01-02 | SHLD | 0.121% | 7.6% | 1490 |
| KFY@2004-01-02 | KFY | -0.114% | -7.1% | 2517 |
| CONN@2004-01-02 | CONN | 0.114% | 7.1% | 1928 |
| MDB@2017-10-19 | MDB | 0.104% | 6.5% | 610 |
| COUP@2016-10-06 | COUP | 0.087% | 5.5% | 861 |
| ABM@2004-01-02 | ABM | -0.086% | -5.4% | 2517 |
| SAI@2006-10-13 | LDOS | -0.086% | -5.4% | 2517 |
| ANF@2004-01-02 | ANF | -0.085% | -5.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.01079 | -57.2% | -0.6171% | -3.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00382 | 134.8% | -0.5154% | -3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00245 | 168.1% | -0.4117% | -2.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00391 | 92.7% | -0.3621% | -2.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00304 | 114.4% | 0.3478% | 2.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00359 | 95.9% | -0.3440% | -2.2% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.00660 | -50.7% | -0.3349% | -2.1% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.00703 | 46.3% | 0.3252% | 2.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00400 | 76.3% | -0.3054% | -1.9% |  |
| 2017-09-08 | SAIC@2013-09-30 | SAIC | -0.01650 | -18.2% | 0.3005% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 49% of the gross P&L (28% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 3.71% against 3.08%).
- Against the market: long side 1.65% a year (Sharpe 0.28), short side 1.44% (Sharpe 0.23; positive = its names lagged the market); long share 53%. Raw: long 5.36%, short -2.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.09% | 0.22 | 0.19 |
| mid | 0% | 0.01% | 0.00 | 0.21 |
| high | 64% | 1.98% | 0.53 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 | HOME | -0.704% | -22.8% | 217 |
| SIG@2004-11-16 | SIG | 0.605% | 19.6% | 917 |
| GES@2004-01-02 | GES | -0.520% | -16.8% | 990 |
| SHLM@2004-01-02 | SHLM | 0.485% | 15.7% | 25 |
| MFRM@2011-11-18 | MFRM | -0.484% | -15.7% | 402 |
| GME@2004-01-02 | GME | 0.450% | 14.6% | 866 |
| CIEN@2004-01-02 | CIEN | 0.425% | 13.8% | 1099 |
| BBBY@2004-01-02 | BBBY | 0.407% | 13.2% | 596 |
| ANF@2004-01-02 | ANF | -0.396% | -12.8% | 308 |
| RH@2012-11-02 | RH | 0.373% | 12.1% | 718 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.07989 | 124.5% | -9.9457% | -32.3% |  |
| 2016-01-11 | SHLM@2004-01-02 | SHLM | -0.22258 | -24.9% | 5.5392% | 18.0% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.07575 | -57.2% | -4.3304% | -14.1% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | 0.08927 | 37.8% | 3.3778% | 11.0% |  |
| 2021-06-10 | GME@2004-01-02 | GME | -0.11954 | -27.2% | 3.2464% | 10.5% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.04056 | 69.1% | 2.8033% | 9.1% |  |
| 2020-03-18 | HOME@2016-08-04 | HOME | 0.07858 | -34.8% | -2.7348% | -8.9% |  |
| 2016-06-10 | MFRM@2011-11-18 | MFRM | 0.20177 | -12.4% | -2.5116% | -8.2% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.06551 | -38.1% | 2.4940% | 8.1% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.03747 | 62.1% | 2.3272% | 7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.07 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **89,875**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
