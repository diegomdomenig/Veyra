# r2_fc12_expected_sue_next__lags

The lag terms only, 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3], on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 15. The part of F the latest surprise does not carry.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.83 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.92 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 39% / 26% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 3.08 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.38 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -1.31 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 19.0% |
| cost-model cost a year | 8.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.13% / 1.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.67 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.49 | 0.29 |
| residual Sharpe after momentum and reversal | 0.83 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.72 |
| rank IC x 100 | 0.14 | 0.14 |
| IC t-stat | 3.08 | 2.92 |
| P&L t-stat, gross, unsmoothed | 1.38 | 0.82 |
| Sharpe, gross, best-net half-life | 0.85 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.07 |
| best-net half-life | 2 | 2 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.85 | **0.83** | 0.12 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.49 | 0.53 | 0.10 | -0.13 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | -0.06 | 0.04 | -0.04 | 0.00 | 0.11 | 0.04 | -0.02 | 0.08 | -0.03 | -0.04 | 0.01 | 0.03 | 0.06 | 0.03 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.49 | -1.63% | 3.99% | 31.7% |
| 2 | 0.22 | 0.85 | 0.93% | 2.40% | 19.0% |
| 5 | 0.10 | 0.80 | 0.23% | 1.46% | 11.6% |
| 10 | -0.10 | 0.61 | -0.16% | 0.88% | 7.0% |
| 20 | -0.21 | 0.39 | -0.30% | 0.60% | 4.8% |
| 40 | -0.43 | 0.11 | -0.59% | 0.49% | 3.9% |
| 60 | -0.47 | 0.03 | -0.67% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.14 | 0.17 | 0.17 | 0.17 | 0.14 | 0.12 | 0.11 | 0.12 | 0.08 | 0.11 | 0.09 | 0.07 | 0.10 | 0.05 | 0.05 | 0.08 | 0.09 | 0.08 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.92 | 0.19 | 0.68 | -0.19 | 0.92 | 0.19 |
| 2013 | 0.13 | -0.38 | -1.16 | -1.43 | -2.60 | -0.38 | -1.16 |
| 2014 | 0.07 | -0.05 | -0.73 | -0.38 | -1.28 | -0.05 | -0.73 |
| 2015 | 0.00 | 1.12 | 0.51 | 0.06 | -0.71 | 1.12 | 0.51 |
| 2016 | 0.22 | 1.98 | 1.36 | 1.96 | 1.11 | 1.98 | 1.36 |
| 2017 | 0.36 | 1.55 | 0.83 | 1.43 | 0.57 | 1.55 | 0.83 |
| 2018 | 0.05 | 2.11 | 1.49 | 0.84 | -0.01 | 2.11 | 1.49 |
| 2019 | 0.07 | 1.86 | 1.24 | 1.17 | 0.36 | 1.86 | 1.24 |
| 2020 | 0.29 | -1.33 | -1.81 | -0.76 | -1.29 | -1.33 | -1.81 |
| 2021 | 0.14 | 1.32 | 0.68 | 1.79 | 0.93 | 1.32 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.85

- Top 1% of name-days: 78% of the gross P&L (39% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.75% against 3.57%).
- Against the market: long side 2.13% a year (Sharpe 0.57), short side 1.42% (Sharpe 0.36; positive = its names lagged the market); long share 60%. Raw: long 10.18%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 2.97% | 1.09 | 0.28 |
| mid | 27% | 0.98% | 0.38 | 0.29 |
| high | -11% | -0.38% | -0.16 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZUMZ@2005-05-06 | ZUMZ | 0.401% | 11.2% | 1589 |
| AEOS@2004-01-02 | AEO | -0.305% | -8.6% | 1746 |
| FNSR@2004-01-02 | FNSR | 0.221% | 6.2% | 1319 |
| ABM@2004-01-02 | ABM | 0.209% | 5.9% | 1704 |
| CONN@2004-01-02 | CONN | 0.201% | 5.7% | 1292 |
| RH@2012-11-02 | RH | -0.195% | -5.5% | 1353 |
| SPLK@2012-04-19 | SPLK | 0.192% | 5.4% | 1497 |
| THO@2004-01-02 | THO | 0.189% | 5.3% | 1857 |
| CAG@2004-01-02 | CAG | 0.188% | 5.3% | 2024 |
| ANF@2004-01-02 | ANF | -0.187% | -5.2% | 1806 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.02241 | 124.5% | -2.7892% | -7.8% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.02229 | 85.2% | 1.8986% | 5.3% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.05242 | -29.9% | -1.5689% | -4.4% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.04174 | -34.4% | 1.4337% | 4.0% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.02683 | 52.7% | -1.4137% | -4.0% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.03154 | -41.1% | 1.2964% | 3.6% |  |
| 2021-03-24 | GME@2004-01-02 | GME | -0.03800 | -33.8% | 1.2840% | 3.6% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.03178 | -39.9% | -1.2678% | -3.6% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | -0.02848 | -40.8% | 1.1618% | 3.3% |  |
| 2017-09-08 | ZUMZ@2005-05-06 | ZUMZ | 0.04904 | 23.5% | 1.1517% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 50% of the gross P&L (29% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 3.01% against 2.59%).
- Against the market: long side 0.65% a year (Sharpe 0.15), short side 1.91% (Sharpe 0.40; positive = its names lagged the market); long share 25%. Raw: long 8.64%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 2.30% | 0.67 | 0.26 |
| mid | 9% | 0.23% | 0.07 | 0.28 |
| high | 2% | 0.06% | 0.02 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DSW@2005-06-29 | DBI | -0.513% | -19.9% | 402 |
| CIEN@2004-01-02 | CIEN | -0.355% | -13.7% | 582 |
| ANF@2004-01-02 | ANF | -0.276% | -10.7% | 623 |
| ZUMZ@2005-05-06 | ZUMZ | 0.254% | 9.8% | 544 |
| KFY@2004-01-02 | KFY | 0.253% | 9.8% | 542 |
| FL@2004-01-02 | FL | -0.252% | -9.7% | 590 |
| OXM@2004-01-02 | OXM | -0.251% | -9.7% | 513 |
| FNSR@2004-01-02 | FNSR | 0.249% | 9.6% | 370 |
| CONN@2004-01-02 | CONN | 0.239% | 9.2% | 426 |
| SPLK@2012-04-19 | SPLK | 0.223% | 8.6% | 499 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.02748 | 124.5% | -3.4213% | -13.2% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.06247 | -34.4% | 2.1457% | 8.3% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.05092 | -39.9% | -2.0315% | -7.9% |  |
| 2020-03-17 | DSW@2005-06-29 | DBI | 0.05613 | -31.4% | -1.7642% | -6.8% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.05795 | -29.9% | -1.7343% | -6.7% |  |
| 2020-03-18 | SIG@2004-11-16 | SIG | 0.05167 | -33.0% | -1.7066% | -6.6% |  |
| 2012-11-27 | RAH@2004-01-02 | RAH | 0.06198 | 26.4% | 1.6390% | 6.3% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.03953 | -41.1% | 1.6250% | 6.3% |  |
| 2021-03-24 | GME@2004-01-02 | GME | -0.04279 | -33.8% | 1.4456% | 5.6% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.02013 | 69.1% | -1.3910% | -5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.07 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **61,462**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
