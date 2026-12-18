# r2_xs21_ea_insider_contra_response__out_ctr

Control: as __out with IN1's signed size, x = ln((1 + bps) / 2) (1 + |Z| / 3), DEC(x, 40).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.34 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.26 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -93% / 50% / 59% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 1.85 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0120 / -1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.18% / 0.84% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.14 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.13 | 0.11 |
| residual Sharpe after momentum and reversal | 0.34 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.16 |
| rank IC x 100 | 0.53 | 0.04 |
| IC t-stat | 1.85 | 0.13 |
| P&L t-stat, gross, unsmoothed | 0.35 | 0.31 |
| Sharpe, gross, best-net half-life | 0.23 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | -0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.06 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.23 | **0.34** | 0.06 | -0.14 | 0.04 |
| unsmoothed (h0) | 0.13 | 0.27 | 0.02 | -0.13 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.12 | 0.04 | 0.04 | -0.06 | -0.03 | 0.07 | 0.18 | 0.05 | 0.02 | -0.04 | -0.09 | -0.11 | -0.09 | 0.07 | 0.06 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.13 | -0.55% | 0.78% | 6.2% |
| 2 | -0.14 | 0.12 | -0.37% | 0.59% | 4.7% |
| 5 | -0.02 | 0.22 | -0.06% | 0.55% | 4.4% |
| 10 | 0.00 | 0.23 | 0.00% | 0.52% | 4.1% |
| 20 | -0.08 | 0.12 | -0.25% | 0.42% | 3.4% |
| 40 | -0.23 | -0.03 | -0.70% | 0.41% | 3.2% |
| 60 | -0.24 | -0.02 | -0.67% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.71 | 0.62 | 0.56 | 0.63 | 0.54 | 0.51 | 0.53 | 0.57 | 0.55 | 0.50 | 0.61 | 0.65 | 0.80 | 0.82 | 0.76 | 0.87 | 0.77 | 0.72 | 0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.34 | 0.05 | -1.18 | -1.65 | 0.34 | 0.05 |
| 2013 | 1.47 | 0.09 | -0.16 | -0.13 | -0.45 | 0.09 | -0.16 |
| 2014 | 0.74 | -0.66 | -0.87 | -0.72 | -1.08 | -0.66 | -0.87 |
| 2015 | 1.45 | 1.35 | 1.09 | 0.29 | -0.09 | 1.35 | 1.09 |
| 2016 | 1.73 | 0.20 | -0.03 | -0.21 | -0.57 | 0.20 | -0.03 |
| 2017 | 0.11 | 1.38 | 1.13 | 1.31 | 1.01 | 1.38 | 1.13 |
| 2018 | 0.23 | 0.69 | 0.48 | 0.99 | 0.66 | 0.69 | 0.48 |
| 2019 | -0.11 | 0.15 | -0.11 | 0.28 | -0.16 | 0.15 | -0.11 |
| 2020 | 0.47 | -0.64 | -0.84 | 0.98 | 0.67 | -0.64 | -0.84 |
| 2021 | -1.30 | -1.04 | -1.21 | -1.68 | -1.96 | -1.04 | -1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.23

- Top 1% of name-days: -93% of the gross P&L (50% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.75% against 0.67%).
- Against the market: long side -0.18% a year (Sharpe -0.06), short side 0.84% (Sharpe 0.25; positive = its names lagged the market); long share -28%. Raw: long 4.58%, short -3.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.21% | 0.10 | 0.19 |
| mid | 114% | 0.76% | 0.36 | 0.19 |
| high | -45% | -0.30% | -0.17 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.328% | 49.0% | 1167 |
| IPOA@2017-09-29 | SPCE | -0.319% | -47.6% | 241 |
| MNK@2013-07-01 | MNK | 0.224% | 33.4% | 798 |
| NNBR@2004-02-06 | NNBR | 0.199% | 29.7% | 724 |
| TROX@2012-06-18 | TROX | 0.195% | 29.1% | 996 |
| VOG@2011-03-01 | EOX | -0.192% | -28.7% | 52 |
| ZONA@2004-01-02 | RPRX | -0.189% | -28.2% | 415 |
| FCX@2004-01-02 | FCX | 0.152% | 22.7% | 1451 |
| CLR@2007-05-15 | CLR | -0.143% | -21.4% | 1471 |
| PTLA@2013-05-22 | PTLA | 0.143% | 21.3% | 934 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.02561 | 76.3% | -1.9550% | -29.2% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.02326 | 46.6% | 1.0832% | 16.2% |  |
| 2018-11-08 | NNBR@2004-02-06 | NNBR | -0.02621 | -34.4% | 0.9014% | 13.5% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.01105 | 75.0% | 0.8284% | 12.4% |  |
| 2014-11-07 | KMRT@2004-01-02 | SHLD | -0.02407 | 31.0% | -0.7472% | -11.2% |  |
| 2018-10-05 | CUTR@2004-03-31 | CUTR | -0.02752 | -26.1% | 0.7171% | 10.7% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | -0.01966 | 35.7% | -0.7010% | -10.5% |  |
| 2020-11-09 | QDEL@2004-01-02 | QDEL | 0.02443 | -28.1% | -0.6877% | -10.3% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | -0.01407 | -48.6% | 0.6836% | 10.2% |  |
| 2018-11-08 | SGMS@2004-01-02 | SGMS | -0.02608 | 25.4% | -0.6629% | -9.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -174% of the gross P&L (52% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.36% against 0.32%).
- Against the market: long side 0.04% a year (Sharpe 0.01), short side 0.28% (Sharpe 0.09; positive = its names lagged the market); long share 11%. Raw: long 3.32%, short -2.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -89% | -0.29% | -0.16 | 0.12 |
| mid | 135% | 0.43% | 0.24 | 0.12 |
| high | 54% | 0.17% | 0.12 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VOG@2011-03-01 | EOX | -0.189% | -58.6% | 32 |
| ZONA@2004-01-02 | RPRX | -0.177% | -54.8% | 248 |
| PTLA@2013-05-22 | PTLA | 0.128% | 39.8% | 596 |
| ATRA@2014-10-16 | ATRA | 0.120% | 37.1% | 577 |
| PAH@2014-01-23 | ESI | -0.117% | -36.4% | 628 |
| CRZO@2004-01-02 |  | 0.117% | 36.3% | 791 |
| MNK@2013-07-01 | MNK | 0.111% | 34.3% | 501 |
| MINI@2004-01-02 | MINI | -0.110% | -34.2% | 861 |
| PLSE@2016-05-18 | PLSE | 0.109% | 33.9% | 112 |
| FTK@2005-07-27 | FTK | -0.109% | -33.8% | 561 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.02561 | 76.3% | -1.9550% | -60.7% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.02278 | 46.6% | 1.0606% | 33.0% |  |
| 2018-10-05 | CUTR@2004-03-31 | CUTR | -0.02423 | -26.1% | 0.6313% | 19.6% |  |
| 2013-10-28 | BTH@2004-01-02 | BTH | 0.02753 | 21.5% | 0.5911% | 18.4% |  |
| 2017-11-02 | NWL@2004-01-02 | NWL | -0.02193 | -26.8% | 0.5879% | 18.3% |  |
| 2019-08-07 | BECN@2004-09-23 | BECN | 0.02720 | -21.1% | -0.5739% | -17.8% |  |
| 2016-01-11 | TMSTw@2014-06-19 | TMST | 0.01362 | -41.2% | -0.5603% | -17.4% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | -0.01096 | -48.6% | 0.5325% | 16.5% |  |
| 2012-08-07 | DCO@2004-01-02 | DCO | 0.01868 | 28.4% | 0.5311% | 16.5% |  |
| 2015-08-27 | FCX@2004-01-02 | FCX | 0.01790 | 28.7% | 0.5130% | 15.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.40 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **44,144**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
