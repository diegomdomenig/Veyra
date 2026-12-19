# r2_fc82_early_reporter_nowcast__ctrl_own_mkt

__ctrl_own (the firm's own last revenue_sue on the main's book); neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.23 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.55 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -18% / 23% / -26% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.69 |
| IC t-stat (Newey-West, 10 lags) | 4.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0161 / 5.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.99% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.57% / 0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 66% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.92.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.26 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.13 | 0.14 |
| residual Sharpe after momentum and reversal | 0.23 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.29 |
| rank IC x 100 | 0.37 | 0.36 |
| IC t-stat | 4.31 | 3.68 |
| P&L t-stat, gross, unsmoothed | 0.43 | 0.47 |
| Sharpe, gross, best-net half-life | 0.43 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.50 | **0.23** | 0.42 | 0.05 | 0.36 |
| unsmoothed (h0) | 0.13 | -0.14 | 0.41 | 0.23 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.16 | 0.04 | -0.04 | 0.11 | 0.56 | -0.08 | 0.56 | 0.05 | -0.45 | -0.40 | -0.24 | -0.31 | 0.51 | 0.65 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.13 | -2.40% | 3.14% | 24.9% |
| 2 | -0.21 | 0.19 | -1.25% | 2.18% | 17.3% |
| 5 | -0.08 | 0.33 | -0.35% | 1.64% | 13.0% |
| 10 | 0.14 | 0.50 | 0.58% | 1.21% | 9.6% |
| 20 | 0.22 | 0.43 | 0.84% | 0.52% | 4.1% |
| 40 | 0.26 | 0.44 | 0.96% | 0.39% | 3.1% |
| 60 | 0.27 | 0.43 | 0.99% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.32 | 0.28 | 0.24 | 0.20 | 0.19 | 0.19 | 0.19 | 0.21 | 0.23 | 0.25 | 0.27 | 0.27 | 0.27 | 0.28 | 0.26 | 0.27 | 0.25 | 0.24 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.94 | 0.46 | 0.51 | -0.07 | 1.68 | 1.43 |
| 2013 | 0.13 | 0.61 | 0.05 | 0.37 | -0.37 | 0.12 | -0.19 |
| 2014 | 0.58 | 2.57 | 2.01 | 1.40 | 0.68 | 1.50 | 1.23 |
| 2015 | 0.60 | 1.81 | 1.48 | 1.06 | 0.46 | 2.24 | 2.04 |
| 2016 | -0.17 | -1.81 | -2.14 | -1.37 | -1.91 | -1.86 | -2.02 |
| 2017 | 1.06 | 2.04 | 1.61 | 2.69 | 1.98 | 1.87 | 1.69 |
| 2018 | 0.63 | 0.82 | 0.33 | 1.75 | 1.04 | 1.44 | 1.25 |
| 2019 | 0.40 | -0.51 | -0.96 | -1.12 | -1.76 | 0.24 | 0.05 |
| 2020 | 0.62 | 0.83 | 0.60 | -0.03 | -0.28 | 0.72 | 0.61 |
| 2021 | -0.36 | -0.59 | -0.88 | -1.56 | -1.94 | -1.29 | -1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.50

- Top 1% of name-days: -18% of the gross P&L (23% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 2.17% against 2.03%).
- Against the market: long side 1.71% a year (Sharpe 0.62), short side 0.30% (Sharpe 0.12; positive = its names lagged the market); long share 85%. Raw: long 8.53%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.03% | -0.02 | 0.29 |
| mid | 54% | 1.10% | 0.60 | 0.31 |
| high | 47% | 0.96% | 0.46 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | -0.168% | -8.3% | 1582 |
| KMRT@2004-01-02 | SHLD | 0.156% | 7.7% | 1304 |
| GME@2004-01-02 | GME | -0.145% | -7.2% | 1970 |
| HRB@2004-01-02 | HRB | -0.135% | -6.6% | 2185 |
| STRP@2013-08-01 |  | -0.113% | -5.6% | 328 |
| UNFI@2004-01-02 | UNFI | -0.109% | -5.4% | 2075 |
| VRA@2010-10-21 | VRA | -0.105% | -5.2% | 1692 |
| AMC@2013-12-18 | AMC | -0.103% | -5.1% | 1217 |
| ULTA@2007-10-25 | ULTA | 0.101% | 5.0% | 2050 |
| FIVE@2012-07-19 | FIVE | 0.096% | 4.7% | 1585 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-03-25 | GME@2004-01-02 | GME | -0.01314 | 52.7% | -0.6924% | -3.4% |  |
| 2021-01-26 | OSTK@2004-01-02 | OSTK | 0.01732 | 28.2% | 0.4892% | 2.4% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00623 | 76.6% | 0.4771% | 2.4% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.00826 | -57.2% | -0.4721% | -2.3% |  |
| 2021-06-10 | GME@2004-01-02 | GME | -0.01661 | -27.2% | 0.4511% | 2.2% |  |
| 2016-07-19 | HAYN@2007-03-20 | HAYN | -0.06119 | -7.4% | 0.4509% | 2.2% |  |
| 2021-03-24 | GME@2004-01-02 | GME | -0.01317 | -33.8% | 0.4450% | 2.2% |  |
| 2015-07-15 | X@2004-01-02 | X | -0.06323 | -7.0% | 0.4444% | 2.2% |  |
| 2016-07-15 | HAYN@2007-03-20 | HAYN | -0.07928 | 5.6% | -0.4435% | -2.2% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00535 | 81.1% | 0.4334% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -297% of the gross P&L (24% of the absolute contributions); top 10 names: -82%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 1.24% against 0.91%).
- Against the market: long side 1.09% a year (Sharpe 0.21), short side -0.23% (Sharpe -0.05; positive = its names lagged the market); long share 127%. Raw: long 4.92%, short -4.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -184% | -1.67% | -0.45 | 0.20 |
| mid | 106% | 0.96% | 0.28 | 0.21 |
| high | 178% | 1.61% | 0.45 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.547% | 60.4% | 915 |
| UNFI@2004-01-02 | UNFI | -0.478% | -52.8% | 1020 |
| VRA@2010-10-21 | VRA | -0.452% | -49.9% | 845 |
| GME@2004-01-02 | GME | -0.347% | -38.3% | 879 |
| HOME@2016-08-04 | HOME | -0.326% | -36.0% | 217 |
| CMN@2004-01-02 | CMD | 0.294% | 32.4% | 901 |
| MIK@2014-06-27 | MIK | 0.282% | 31.1% | 375 |
| CMTL@2004-01-02 | CMTL | 0.278% | 30.7% | 1088 |
| NAV@2004-01-02 |  | -0.272% | -30.0% | 1081 |
| MOV@2004-01-02 | MOV | -0.265% | -29.3% | 906 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.03859 | 76.6% | 2.9555% | 32.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.01571 | 124.5% | -1.9560% | -21.6% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.03147 | 62.1% | -1.9545% | -21.6% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | 0.04471 | 37.8% | 1.6919% | 18.7% |  |
| 2020-03-16 | PLAY@2014-10-10 | PLAY | 0.03659 | -45.7% | -1.6735% | -18.5% |  |
| 2020-03-18 | SIG@2004-11-16 | SIG | -0.05015 | -33.0% | 1.6564% | 18.3% |  |
| 2020-03-18 | HOME@2016-08-04 | HOME | 0.04732 | -34.8% | -1.6467% | -18.2% |  |
| 2020-03-23 | SIG@2004-11-16 | SIG | -0.06696 | -24.5% | 1.6436% | 18.2% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.04442 | -34.4% | 1.5259% | 16.9% |  |
| 2020-06-10 | LAKE@2004-01-02 | LAKE | 0.07434 | 20.4% | 1.5174% | 16.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.36 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **90,491**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
