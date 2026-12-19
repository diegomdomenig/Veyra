# r2_fc82_early_reporter_nowcast

N = mean clipped (+-3) revenue_sue of the firm's 15 KNN peers (D10) whose latest released quarter ends within 45 days of its expected period end (at least 3), each dated at the peer's own release; while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names (FC82 a).

Family FU-C, catalogue idea FC82; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.41 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.66 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 20% / -17% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.16 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 1.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 67% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.33 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.33 |
| residual Sharpe after momentum and reversal | 0.41 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.44 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 2.16 | 2.19 |
| P&L t-stat, gross, unsmoothed | 1.47 | 1.15 |
| Sharpe, gross, best-net half-life | 0.56 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.08 |
| best-net half-life | 40 | 60 |
| style R² | 0.36 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.56 | **0.41** | 0.22 | 0.02 | 0.17 |
| unsmoothed (h0) | 0.43 | 0.42 | 0.15 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | 0.22 | 0.08 | -0.10 | 0.15 | 0.35 | -0.05 | 0.38 | -0.00 | -0.34 | -0.32 | -0.28 | -0.28 | 0.38 | 0.36 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.43 | -1.60% | 4.32% | 34.3% |
| 2 | -0.25 | 0.24 | -1.45% | 2.63% | 20.9% |
| 5 | -0.32 | 0.20 | -1.31% | 1.91% | 15.2% |
| 10 | -0.20 | 0.33 | -0.63% | 1.41% | 11.2% |
| 20 | 0.21 | 0.55 | 0.54% | 0.60% | 4.7% |
| 40 | 0.28 | 0.56 | 0.67% | 0.44% | 3.5% |
| 60 | 0.26 | 0.53 | 0.64% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.09 | 0.09 | 0.10 | 0.14 | 0.16 | 0.16 | 0.14 | 0.12 | 0.13 | 0.12 | 0.13 | 0.11 | 0.05 | 0.01 | 0.10 | 0.06 | 0.10 | 0.08 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.70 | 0.32 | 0.67 | -0.19 | 0.70 | 0.32 |
| 2013 | 0.31 | -0.04 | -0.45 | 0.56 | -0.38 | -0.04 | -0.45 |
| 2014 | 0.18 | 1.36 | 0.98 | 1.11 | 0.42 | 1.36 | 0.98 |
| 2015 | 0.09 | 0.24 | -0.01 | 0.37 | -0.40 | 0.24 | -0.01 |
| 2016 | 0.02 | -1.68 | -1.95 | 0.36 | -0.28 | -1.68 | -1.95 |
| 2017 | 0.25 | 2.07 | 1.75 | 0.83 | 0.05 | 2.07 | 1.75 |
| 2018 | 0.41 | 1.86 | 1.51 | 0.92 | 0.17 | 1.86 | 1.51 |
| 2019 | 0.13 | 1.13 | 0.83 | -0.04 | -0.62 | 1.13 | 0.83 |
| 2020 | 0.12 | 1.09 | 0.87 | -0.62 | -1.05 | 1.09 | 0.87 |
| 2021 | -0.17 | -0.30 | -0.53 | 1.27 | 0.50 | -0.30 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.56

- Top 1% of name-days: -5% of the gross P&L (20% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.56% against 1.37%).
- Against the market: long side 1.18% a year (Sharpe 0.59), short side 0.20% (Sharpe 0.12; positive = its names lagged the market); long share 86%. Raw: long 9.05%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.31% | 0.22 | 0.31 |
| mid | 38% | 0.52% | 0.39 | 0.34 |
| high | 40% | 0.54% | 0.41 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 |  | -0.150% | -11.0% | 607 |
| GME@2004-01-02 | GME | -0.128% | -9.4% | 2285 |
| KMRT@2004-01-02 | SHLD | 0.109% | 8.0% | 1490 |
| CONN@2004-01-02 | CONN | 0.104% | 7.6% | 1928 |
| KFY@2004-01-02 | KFY | -0.097% | -7.1% | 2517 |
| PANW@2012-07-20 | PANW | 0.092% | 6.7% | 1874 |
| PSTG@2015-10-07 | PSTG | 0.089% | 6.6% | 1118 |
| SAI@2006-10-13 | LDOS | -0.086% | -6.3% | 2517 |
| ANF@2004-01-02 | ANF | -0.085% | -6.3% | 2517 |
| RH@2012-11-02 | RH | -0.079% | -5.8% | 1874 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00424 | 134.8% | -0.5724% | -4.2% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.00941 | -57.2% | -0.5381% | -3.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00434 | 92.7% | -0.4026% | -3.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00339 | 114.4% | 0.3882% | 2.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00480 | 76.3% | -0.3668% | -2.7% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.00778 | 46.3% | 0.3598% | 2.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00206 | 168.1% | -0.3462% | -2.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00342 | 95.9% | -0.3280% | -2.4% |  |
| 2019-06-05 | GME@2004-01-02 | GME | -0.00903 | -35.5% | 0.3209% | 2.4% |  |
| 2019-06-06 | CIEN@2004-01-02 | CIEN | 0.01198 | 26.8% | 0.3207% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: 74% of the gross P&L (28% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 3.44% against 2.89%).
- Against the market: long side 1.65% a year (Sharpe 0.29), short side 1.24% (Sharpe 0.21; positive = its names lagged the market); long share 57%. Raw: long 5.37%, short -2.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.74% | 0.15 | 0.20 |
| mid | -2% | -0.06% | -0.01 | 0.21 |
| high | 76% | 2.21% | 0.61 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 | HOME | -0.810% | -28.0% | 217 |
| SIG@2004-11-16 | SIG | 0.676% | 23.4% | 917 |
| GME@2004-01-02 | GME | 0.650% | 22.5% | 866 |
| RH@2012-11-02 | RH | 0.625% | 21.6% | 718 |
| DSW@2005-06-29 | DBI | -0.470% | -16.3% | 31 |
| SHLM@2004-01-02 | SHLM | 0.464% | 16.0% | 25 |
| MFRM@2011-11-18 | MFRM | -0.444% | -15.4% | 402 |
| CIEN@2004-01-02 | CIEN | 0.423% | 14.6% | 1099 |
| ANF@2004-01-02 | ANF | -0.407% | -14.1% | 308 |
| BBBY@2004-01-02 | BBBY | 0.389% | 13.5% | 596 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.06794 | 124.5% | -8.4577% | -29.3% |  |
| 2016-01-11 | SHLM@2004-01-02 | SHLM | -0.20725 | -24.9% | 5.1576% | 17.9% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | 0.09991 | 37.8% | 3.7803% | 13.1% |  |
| 2020-03-18 | HOME@2016-08-04 | HOME | 0.10799 | -34.8% | -3.7583% | -13.0% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.06094 | -57.2% | -3.4839% | -12.1% |  |
| 2021-06-10 | GME@2004-01-02 | GME | -0.10077 | -27.2% | 2.7368% | 9.5% |  |
| 2020-03-16 | RH@2012-11-02 | RH | -0.11158 | -23.7% | 2.6391% | 9.1% |  |
| 2020-03-13 | CTRN@2005-05-18 | CTRN | 0.08346 | 29.3% | 2.4471% | 8.5% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.06332 | -38.1% | 2.4108% | 8.3% |  |
| 2016-06-10 | MFRM@2011-11-18 | MFRM | 0.18379 | -12.4% | -2.2878% | -7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.08 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **89,637**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
