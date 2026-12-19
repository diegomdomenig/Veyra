# r2_fc82_early_reporter_nowcast__small

The main in the smaller half by market cap (previous session); while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC82; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 20% / -38% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.38 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.76% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 53% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.49 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | -0.02 |
| residual Sharpe after momentum and reversal | 0.46 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.52 |
| rank IC x 100 | -0.03 | 0.05 |
| IC t-stat | -0.38 | 0.72 |
| P&L t-stat, gross, unsmoothed | -0.73 | -0.05 |
| Sharpe, gross, best-net half-life | 0.59 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.46** | 0.20 | 0.04 | 0.08 |
| unsmoothed (h0) | -0.22 | -0.29 | 0.19 | 0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.09 | 0.21 | 0.01 | -0.03 | 0.14 | 0.23 | -0.04 | 0.25 | 0.01 | -0.26 | -0.23 | -0.21 | -0.21 | 0.33 | 0.22 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | -0.22 | -5.20% | 3.59% | 28.5% |
| 2 | -0.87 | -0.51 | -5.55% | 2.18% | 17.3% |
| 5 | -0.74 | -0.37 | -3.68% | 1.69% | 13.4% |
| 10 | -0.63 | -0.24 | -2.82% | 1.55% | 12.3% |
| 20 | 0.21 | 0.46 | 0.74% | 0.62% | 4.9% |
| 40 | 0.33 | 0.55 | 1.07% | 0.47% | 3.7% |
| 60 | 0.37 | 0.59 | 1.19% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.02 | -0.04 | -0.01 | 0.00 | 0.02 | 0.06 | 0.15 | 0.14 | 0.10 | 0.02 | 0.08 | 0.13 | 0.13 | 0.08 | 0.16 | 0.11 | 0.07 | -0.01 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.58 | 1.36 | 1.09 | 0.50 | 1.58 | 1.36 |
| 2013 | 0.05 | -0.30 | -0.56 | -1.05 | -1.67 | -0.30 | -0.56 |
| 2014 | -0.02 | -0.08 | -0.33 | -0.06 | -0.63 | -0.08 | -0.33 |
| 2015 | 0.08 | -0.09 | -0.28 | 0.32 | -0.31 | -0.09 | -0.28 |
| 2016 | -0.35 | -1.27 | -1.47 | -0.12 | -0.66 | -1.27 | -1.47 |
| 2017 | -0.11 | 2.03 | 1.82 | -0.46 | -1.13 | 2.03 | 1.82 |
| 2018 | 0.22 | 2.03 | 1.76 | 0.30 | -0.19 | 2.03 | 1.76 |
| 2019 | -0.23 | 0.19 | -0.04 | -0.74 | -1.17 | 0.19 | -0.04 |
| 2020 | 0.31 | 1.04 | 0.86 | -0.85 | -1.32 | 1.04 | 0.86 |
| 2021 | -0.31 | 0.75 | 0.55 | -0.15 | -0.82 | 0.75 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: 21% of the gross P&L (20% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.90% against 1.88%).
- Against the market: long side 1.76% a year (Sharpe 0.60), short side 0.14% (Sharpe 0.05; positive = its names lagged the market); long share 93%. Raw: long 9.61%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.09% | 0.47 | 0.57 |
| mid | 51% | 0.95% | 0.48 | 0.38 |
| high | -9% | -0.16% | -0.20 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 |  | -0.236% | -12.6% | 604 |
| SPWRA@2008-09-30 | SPWR | -0.172% | -9.2% | 2330 |
| KFY@2004-01-02 | KFY | -0.172% | -9.2% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.169% | 9.0% | 958 |
| KMRT@2004-01-02 | SHLD | 0.166% | 8.9% | 596 |
| ABM@2004-01-02 | ABM | -0.159% | -8.5% | 2517 |
| ANF@2004-01-02 | ANF | -0.152% | -8.1% | 2042 |
| AGYS@2004-01-02 | AGYS | -0.150% | -8.0% | 424 |
| ZONA@2004-01-02 | RPRX | -0.139% | -7.4% | 673 |
| CONN@2004-01-02 | CONN | 0.135% | 7.2% | 1928 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.01673 | -57.2% | -0.9562% | -5.1% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.01767 | 46.3% | 0.8175% | 4.4% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.01044 | 76.3% | -0.7970% | -4.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00689 | 114.4% | 0.7883% | 4.2% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.01364 | -50.7% | -0.6918% | -3.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00634 | 95.9% | -0.6082% | -3.2% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.01108 | 51.7% | 0.5728% | 3.1% |  |
| 2019-06-05 | GME@2004-01-02 | GME | -0.01535 | -35.5% | 0.5458% | 2.9% |  |
| 2020-07-29 | AGYS@2004-01-02 | AGYS | -0.02579 | 20.4% | -0.5264% | -2.8% |  |
| 2019-12-05 | HOME@2016-08-04 | HOME | 0.01464 | -35.9% | -0.5256% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 52% of the gross P&L (23% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -1.27% against -1.48%).
- Against the market: long side 0.20% a year (Sharpe 0.03), short side -1.68% (Sharpe -0.29; positive = its names lagged the market); long share -13%. Raw: long 5.11%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | -0.51% | -0.11 | 0.31 |
| mid | 49% | -0.73% | -0.15 | 0.19 |
| high | 16% | -0.24% | -0.11 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 | HOME | -1.032% | 69.7% | 185 |
| ANF@2004-01-02 | ANF | -0.759% | 51.2% | 258 |
| METH@2004-01-09 | MEI | -0.535% | 36.1% | 853 |
| AMBA@2012-10-10 | AMBA | 0.473% | -31.9% | 699 |
| SANM@2004-01-02 | SANM | -0.411% | 27.8% | 200 |
| BKS@2004-01-02 | BKS | 0.336% | -22.7% | 467 |
| LE@2014-04-07 | LE | 0.335% | -22.6% | 324 |
| GME@2004-01-02 | GME | 0.320% | -21.6% | 277 |
| DOMO@2018-06-29 | DOMO | -0.313% | 21.1% | 127 |
| OSIS@2004-01-02 | OSIS | -0.312% | 21.1% | 225 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.10192 | -57.2% | -5.8266% | 39.4% |  |
| 2018-01-22 | SANM@2004-01-02 | SANM | 0.16518 | -23.6% | -3.8907% | 26.3% |  |
| 2019-12-06 | GCO@2004-01-02 | GCO | -0.10528 | 32.3% | -3.3970% | 23.0% |  |
| 2019-06-05 | GME@2004-01-02 | GME | -0.08287 | -35.5% | 2.9461% | -19.9% |  |
| 2020-03-13 | CTRN@2005-05-18 | CTRN | 0.09433 | 29.3% | 2.7658% | -18.7% |  |
| 2016-09-02 | PAY@2005-04-29 | PAY | -0.16394 | -16.4% | 2.6833% | -18.1% |  |
| 2021-12-03 | DOMO@2018-06-29 | DOMO | 0.09484 | -25.9% | -2.4587% | 16.6% |  |
| 2020-03-13 | RSC@2004-01-02 | REX | -0.08297 | 26.2% | -2.1696% | 14.7% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.04056 | -50.7% | -2.0568% | 13.9% |  |
| 2014-09-09 | SAI@2006-10-13 | LDOS | -0.16361 | -12.3% | 2.0095% | -13.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.07 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **89,917**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
