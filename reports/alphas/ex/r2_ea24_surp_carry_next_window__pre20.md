# r2_ea24_surp_carry_next_window__pre20

EA24: the latest release's SZ (own scale) held from X - 20 to X - 2 only (X: the next fiscal quarter's release date a year earlier + 364 days), ended by any release; the run-up before the expected date; ranked.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.69 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -12% / 14% / 18% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.60 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.03 | 0.19 |
| residual Sharpe after momentum and reversal | 0.69 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.62 |
| rank IC x 100 | 0.13 | 0.21 |
| IC t-stat | 2.32 | 3.21 |
| P&L t-stat, gross, unsmoothed | 0.09 | 0.59 |
| Sharpe, gross, best-net half-life | 0.70 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.70 | **0.69** | 0.12 | -0.04 | 0.12 |
| unsmoothed (h0) | 0.03 | -0.04 | 0.05 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | -0.13 | 0.06 | -0.01 | -0.09 | 0.29 | 0.10 | 0.11 | 0.11 | -0.16 | -0.14 | 0.01 | -0.07 | 0.10 | 0.15 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | 0.03 | -3.30% | 3.18% | 25.3% |
| 2 | -0.56 | 0.11 | -1.77% | 1.92% | 15.2% |
| 5 | -0.27 | 0.34 | -0.61% | 1.16% | 9.2% |
| 10 | -0.05 | 0.51 | -0.09% | 0.73% | 5.8% |
| 20 | 0.15 | 0.62 | 0.24% | 0.51% | 4.1% |
| 40 | 0.29 | 0.68 | 0.45% | 0.41% | 3.2% |
| 60 | 0.34 | 0.70 | 0.55% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.11 | 0.13 | 0.12 | 0.09 | 0.12 | 0.08 | 0.08 | 0.13 | 0.11 | 0.13 | 0.14 | 0.18 | 0.17 | 0.14 | 0.15 | 0.16 | 0.17 | 0.16 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.05 | 0.59 | 0.41 | 0.13 | -0.75 | 0.59 | 0.41 |
| 2014 | 0.25 | 1.57 | 1.00 | 1.41 | -0.11 | 1.57 | 1.00 |
| 2015 | 0.20 | 1.57 | 1.13 | 0.28 | -1.01 | 1.57 | 1.13 |
| 2016 | 0.33 | -1.45 | -1.86 | 0.44 | -0.82 | -1.45 | -1.86 |
| 2017 | 0.20 | 0.94 | 0.49 | -0.65 | -1.94 | 0.94 | 0.49 |
| 2018 | -0.05 | 1.14 | 0.66 | 0.02 | -1.44 | 1.14 | 0.66 |
| 2019 | -0.42 | -1.03 | -1.54 | -2.04 | -3.20 | -1.03 | -1.54 |
| 2020 | 0.11 | 0.56 | 0.14 | -0.01 | -0.89 | 0.56 | 0.14 |
| 2021 | 0.41 | 2.85 | 2.51 | 0.81 | -0.06 | 2.85 | 2.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.70

- Top 1% of name-days: -12% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.07% against 1.13%).
- Against the market: long side 1.03% a year (Sharpe 0.98), short side 0.09% (Sharpe 0.08; positive = its names lagged the market); long share 92%. Raw: long 6.95%, short -5.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.57% | 0.63 | 0.27 |
| mid | 58% | 0.65% | 0.61 | 0.28 |
| high | -8% | -0.09% | -0.13 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BKS@2004-01-02 | BKS | 0.233% | 20.7% | 1132 |
| NAV@2004-01-02 |  | -0.090% | -8.0% | 2005 |
| ADBE@2004-01-02 | ADBE | 0.075% | 6.6% | 2107 |
| CPE@2004-01-02 | CPE | 0.069% | 6.2% | 1421 |
| AIR@2004-01-02 | AIR | 0.068% | 6.0% | 2107 |
| STMP@2004-01-02 |  | 0.058% | 5.2% | 2039 |
| MW@2004-01-02 | TLRD | -0.056% | -4.9% | 1538 |
| CONN@2004-01-02 | CONN | -0.056% | -4.9% | 1669 |
| GME@2004-01-02 | GME | -0.053% | -4.7% | 1829 |
| PKE@2004-01-02 | PKE | -0.049% | -4.4% | 27 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-08-20 | BKS@2004-01-02 | BKS | -0.10165 | -12.4% | 1.2561% | 11.2% |  |
| 2013-09-12 | MW@2004-01-02 | MW | 0.05762 | -12.1% | -0.6971% | -6.2% |  |
| 2013-08-15 | MOV@2004-01-02 | MOV | 0.14489 | -4.3% | -0.6253% | -5.6% |  |
| 2013-08-15 | CIEN@2004-01-02 | CIEN | -0.10130 | -5.7% | 0.5725% | 5.1% |  |
| 2013-08-19 | BKS@2004-01-02 | BKS | -0.10325 | -5.0% | 0.5121% | 4.6% |  |
| 2013-08-20 | MOV@2004-01-02 | MOV | 0.14188 | 3.4% | 0.4767% | 4.2% |  |
| 2013-08-15 | ESL@2004-01-02 | ESL | -0.17253 | -2.6% | 0.4544% | 4.0% |  |
| 2013-08-15 | FNSR@2004-01-02 | FNSR | 0.10130 | -4.1% | -0.4170% | -3.7% |  |
| 2013-08-27 | MOV@2004-01-02 | MOV | 0.03950 | 10.5% | 0.4147% | 3.7% |  |
| 2013-08-15 | ULTA@2007-10-25 | ULTA | 0.09654 | -4.1% | -0.4002% | -3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: -482% of the gross P&L (26% of the absolute contributions); top 10 names: 425%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.01% against 0.09%).
- Against the market: long side -0.14% a year (Sharpe -0.05), short side 0.25% (Sharpe 0.08; positive = its names lagged the market); long share -132%. Raw: long 5.77%, short -5.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -391% | -0.36% | -0.17 | 0.27 |
| mid | 662% | 0.61% | 0.29 | 0.27 |
| high | -171% | -0.16% | -0.08 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLAY@2014-10-10 | PLAY | 0.287% | 310.5% | 412 |
| GME@2004-01-02 | GME | -0.269% | -290.7% | 544 |
| SCS@2004-01-02 | SCS | -0.232% | -251.1% | 534 |
| OSTK@2004-01-02 | OSTK | 0.221% | 239.1% | 301 |
| GES@2004-01-02 | GES | 0.209% | 226.7% | 570 |
| CMTL@2004-01-02 | CMTL | 0.199% | 215.1% | 560 |
| RIMM@2004-01-02 | BB | -0.184% | -199.0% | 379 |
| CONN@2004-01-02 | CONN | -0.182% | -196.5% | 489 |
| MLHR@2004-01-02 | MLKN | 0.176% | 190.4% | 511 |
| GIII@2004-01-02 | GIII | 0.167% | 180.4% | 597 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | RIMM@2004-01-02 | BB | -0.03839 | 31.9% | -1.2254% | -132.8% |  |
| 2020-09-09 | MCFT@2015-07-17 | MCFT | -0.06031 | -19.3% | 1.1655% | 126.3% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | -0.02520 | -39.9% | 1.0056% | 109.0% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.02122 | -41.1% | 0.8722% | 94.5% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.01389 | 60.2% | -0.8363% | -90.6% |  |
| 2014-09-02 | CONN@2004-01-02 | CONN | 0.02449 | -30.8% | -0.7554% | -81.9% |  |
| 2021-03-04 | GPAC@2015-10-29 | PRPL | -0.02295 | -32.6% | 0.7479% | 81.1% |  |
| 2020-03-12 | SIG@2004-11-16 | SIG | 0.03403 | -21.8% | -0.7422% | -80.4% |  |
| 2020-03-12 | DALw@2007-04-26 | DAL | 0.03413 | -21.0% | -0.7166% | -77.7% |  |
| 2020-03-12 | OSTK@2004-01-02 | OSTK | -0.02816 | -24.9% | 0.7009% | 76.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.12 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **62,470**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
