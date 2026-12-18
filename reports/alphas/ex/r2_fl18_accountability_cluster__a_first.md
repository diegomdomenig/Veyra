# r2_fl18_accountability_cluster__a_first

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only pairs where the warning came on or before the 5.02 (formed on the 5.02 day: the accountability order); half-life 63 sessions, cut at 252.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.13 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.08 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -955% / 28% / -12% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.99 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0103 / -3.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | 0.08 |
| residual Sharpe after momentum and reversal | 0.13 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.15 |
| rank IC x 100 | -0.38 | 0.09 |
| IC t-stat | -1.99 | 0.73 |
| P&L t-stat, gross, unsmoothed | 0.36 | 0.23 |
| Sharpe, gross, best-net half-life | 0.13 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.13 | **0.13** | 0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.12 | 0.07 | 0.03 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | -0.17 | 0.14 | -0.04 | -0.14 | -0.00 | 0.03 | 0.01 | 0.12 | -0.05 | 0.02 | 0.07 | 0.05 | -0.06 | 0.07 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.12 | -0.39% | 0.44% | 3.5% |
| 2 | -0.14 | 0.11 | -0.35% | 0.37% | 3.0% |
| 5 | -0.15 | 0.09 | -0.37% | 0.35% | 2.8% |
| 10 | -0.15 | 0.08 | -0.38% | 0.34% | 2.7% |
| 20 | -0.14 | 0.09 | -0.35% | 0.33% | 2.6% |
| 40 | -0.12 | 0.11 | -0.30% | 0.32% | 2.5% |
| 60 | -0.10 | 0.13 | -0.24% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.38 | -0.40 | -0.41 | -0.40 | -0.39 | -0.36 | -0.36 | -0.36 | -0.33 | -0.34 | -0.33 | -0.33 | -0.33 | -0.32 | -0.31 | -0.31 | -0.32 | -0.30 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.79 | -0.51 | -0.81 | -0.54 | -0.88 | -0.51 | -0.81 |
| 2013 | 0.22 | 0.14 | -0.20 | 0.88 | 0.50 | 0.14 | -0.20 |
| 2014 | -0.68 | 0.47 | 0.14 | 0.77 | 0.39 | 0.47 | 0.14 |
| 2015 | -0.46 | -0.52 | -0.78 | -0.85 | -1.16 | -0.52 | -0.78 |
| 2016 | -0.11 | 0.51 | 0.23 | 0.57 | 0.28 | 0.51 | 0.23 |
| 2017 | -0.19 | -0.23 | -0.49 | -0.68 | -0.97 | -0.23 | -0.49 |
| 2018 | 0.59 | 2.43 | 2.16 | 1.64 | 1.34 | 2.43 | 2.16 |
| 2019 | -0.11 | -1.23 | -1.47 | -1.25 | -1.54 | -1.23 | -1.47 |
| 2020 | -0.29 | -1.00 | -1.20 | -0.50 | -0.73 | -1.00 | -1.20 |
| 2021 | -1.95 | 1.17 | 1.02 | 1.02 | 0.83 | 1.17 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.13

- Top 1% of name-days: -955% of the gross P&L (28% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.18% against 0.33%).
- Against the market: long side 0.15% a year (Sharpe 0.09), short side 0.16% (Sharpe 0.05; positive = its names lagged the market); long share 49%. Raw: long 8.02%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -87% | -0.28% | -0.19 | 0.39 |
| mid | 37% | 0.12% | 0.08 | 0.34 |
| high | 150% | 0.49% | 0.37 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.161% | -49.0% | 251 |
| APPY@2007-08-28 | RIOT | 0.131% | 40.0% | 439 |
| CYRX@2015-07-24 | CYRX | -0.124% | -37.7% | 588 |
| TEN@2004-01-02 | TEN | 0.116% | 35.4% | 2181 |
| BE@2018-07-25 | BE | -0.108% | -32.9% | 547 |
| RCAP@2013-06-05 | RCAP | 0.102% | 31.2% | 252 |
| HTZ@2006-11-16 | HTZ | 0.097% | 29.5% | 2096 |
| FD@2004-01-02 | M | -0.094% | -28.5% | 2496 |
| TRNE@2019-05-03 | DM | 0.092% | 28.2% | 232 |
| CSC@2004-01-02 |  | -0.091% | -27.8% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00433 | 199.7% | -0.8644% | -26.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00637 | 106.0% | -0.6748% | -20.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00741 | 85.8% | -0.6363% | -19.4% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00894 | 59.9% | -0.5354% | -16.3% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00519 | -81.4% | 0.4227% | 12.9% | yes |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00550 | 74.6% | -0.4099% | -12.5% |  |
| 2020-03-30 | OMI@2004-01-02 | OMI | -0.00767 | 52.3% | -0.4011% | -12.2% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | -0.00761 | 46.2% | -0.3515% | -10.7% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00814 | 42.4% | -0.3451% | -10.5% |  |
| 2019-04-08 | NBEV@2017-02-14 | NBEV | -0.00866 | 38.6% | -0.3341% | -10.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -1260% of the gross P&L (32% of the absolute contributions); top 10 names: -197%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.11% against 0.30%).
- Against the market: long side 0.07% a year (Sharpe 0.04), short side 0.21% (Sharpe 0.07; positive = its names lagged the market); long share 25%. Raw: long 7.94%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.02% | -0.01 | 0.40 |
| mid | 34% | 0.10% | 0.06 | 0.33 |
| high | 72% | 0.22% | 0.15 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.193% | -64.0% | 547 |
| CWEI@2004-01-02 |  | -0.167% | -55.2% | 1340 |
| MARA@2014-07-28 | MARA | -0.154% | -51.0% | 251 |
| APPY@2007-08-28 | RIOT | 0.138% | 45.6% | 439 |
| TEN@2004-01-02 | TEN | 0.132% | 43.6% | 2181 |
| CAKE@2004-01-02 | CAKE | -0.129% | -42.6% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.122% | 40.2% | 442 |
| GPI@2004-01-02 | GPI | -0.119% | -39.4% | 2517 |
| FD@2004-01-02 | M | -0.116% | -38.5% | 2496 |
| CYRX@2015-07-24 | CYRX | -0.109% | -36.0% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00404 | 199.7% | -0.8070% | -26.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00707 | 85.8% | -0.6069% | -20.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00901 | 64.9% | -0.5845% | -19.4% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00901 | 59.9% | -0.5396% | -17.9% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00559 | 74.6% | -0.4167% | -13.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00479 | -85.4% | 0.4091% | 13.6% | yes |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | -0.00874 | 46.2% | -0.4033% | -13.4% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00577 | -68.0% | 0.3923% | 13.0% |  |
| 2020-03-30 | OMI@2004-01-02 | OMI | -0.00743 | 52.3% | -0.3882% | -12.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00469 | -81.4% | 0.3815% | 12.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.27 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **12,882**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
