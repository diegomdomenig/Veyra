# r2_fc82_early_reporter_nowcast__ctrl_pret_mkt

Control: the KNN peers' mean 21-session log return through the previous close, on the main's book; neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.11 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.24 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 18% / 41% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 67% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.85.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.27 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.27 |
| residual Sharpe after momentum and reversal | 0.11 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.29 |
| rank IC x 100 | 0.03 | 0.06 |
| IC t-stat | 0.36 | 0.58 |
| P&L t-stat, gross, unsmoothed | 0.72 | 0.86 |
| Sharpe, gross, best-net half-life | 0.28 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.28 | **0.11** | 0.25 | -0.04 | 0.24 |
| unsmoothed (h0) | 0.22 | 0.23 | 0.04 | -0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.10 | 0.08 | -0.07 | 0.02 | 0.39 | 0.07 | 0.18 | 0.14 | -0.23 | -0.16 | -0.19 | -0.08 | 0.17 | 0.21 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.22 | -3.44% | 4.66% | 37.0% |
| 2 | -0.55 | -0.02 | -2.99% | 2.68% | 21.3% |
| 5 | -0.56 | -0.05 | -2.32% | 1.93% | 15.3% |
| 10 | -0.47 | 0.00 | -1.64% | 1.41% | 11.2% |
| 20 | -0.18 | 0.13 | -0.56% | 0.69% | 5.5% |
| 40 | -0.03 | 0.24 | -0.08% | 0.53% | 4.2% |
| 60 | 0.03 | 0.28 | 0.09% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.01 | -0.08 | -0.05 | -0.02 | -0.06 | -0.04 | -0.00 | -0.02 | -0.02 | 0.02 | 0.03 | -0.01 | -0.02 | -0.01 | 0.04 | 0.06 | 0.10 | 0.04 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | -0.84 | -1.18 | -0.26 | -1.14 | -0.84 | -1.18 |
| 2013 | -0.09 | -0.39 | -0.74 | -0.79 | -1.96 | -0.39 | -0.74 |
| 2014 | -0.07 | -0.73 | -1.08 | -0.74 | -1.70 | -0.73 | -1.08 |
| 2015 | -0.34 | -2.43 | -2.75 | -0.66 | -1.54 | -2.43 | -2.75 |
| 2016 | -0.19 | 0.64 | 0.35 | -0.04 | -0.87 | 0.64 | 0.35 |
| 2017 | 0.60 | 1.04 | 0.83 | 1.45 | 0.71 | 1.04 | 0.83 |
| 2018 | 0.02 | 1.69 | 1.45 | 1.84 | 1.02 | 1.69 | 1.45 |
| 2019 | 0.05 | 0.33 | 0.10 | -1.05 | -1.75 | 0.33 | 0.10 |
| 2020 | 0.33 | 0.85 | 0.68 | -0.56 | -1.14 | 0.85 | 0.68 |
| 2021 | 0.14 | 0.74 | 0.51 | 2.13 | 1.56 | 0.74 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.28

- Top 1% of name-days: 49% of the gross P&L (18% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.68% against 0.82%).
- Against the market: long side 0.87% a year (Sharpe 0.45), short side -0.05% (Sharpe -0.03; positive = its names lagged the market); long share 106%. Raw: long 8.73%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | -0.28% | -0.23 | 0.33 |
| mid | 26% | 0.21% | 0.16 | 0.33 |
| high | 108% | 0.88% | 0.56 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.183% | 22.4% | 2285 |
| AMC@2013-12-18 | AMC | 0.144% | 17.6% | 1405 |
| SIG@2004-11-16 | SIG | -0.081% | -9.9% | 2517 |
| YELL@2004-01-02 | YRCW | 0.079% | 9.6% | 1373 |
| STRP@2013-08-01 |  | -0.075% | -9.2% | 399 |
| COUP@2016-10-06 | COUP | 0.075% | 9.2% | 861 |
| JOYG@2004-01-02 |  | 0.069% | 8.5% | 1340 |
| VRM@2020-06-09 | VRM | -0.064% | -7.8% | 114 |
| SVU@2004-01-02 |  | 0.061% | 7.5% | 1152 |
| ZONA@2004-01-02 | RPRX | -0.059% | -7.2% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00790 | 76.3% | -0.6028% | -7.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00347 | 168.1% | 0.5833% | 7.2% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.01033 | 43.1% | -0.4449% | -5.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00406 | 95.2% | 0.3869% | 4.8% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.01386 | 26.4% | 0.3661% | 4.5% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | 0.01569 | 23.1% | 0.3624% | 4.5% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00669 | 52.7% | 0.3528% | 4.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00240 | 134.8% | 0.3230% | 4.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00333 | 95.9% | -0.3196% | -3.9% |  |
| 2020-11-09 | NLS@2004-01-02 | NLS | 0.01486 | -21.4% | -0.3175% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: 63% of the gross P&L (24% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 1.13% against 1.39%).
- Against the market: long side 2.04% a year (Sharpe 0.41), short side -0.68% (Sharpe -0.15; positive = its names lagged the market); long share 150%. Raw: long 5.77%, short -4.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.38% | -0.10 | 0.22 |
| mid | 112% | 1.56% | 0.48 | 0.21 |
| high | 15% | 0.20% | 0.06 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.623% | 44.8% | 346 |
| MOV@2004-01-02 | MOV | -0.576% | -41.4% | 929 |
| PLAY@2014-10-10 | PLAY | -0.279% | -20.1% | 613 |
| BWS@2004-01-02 | CAL | -0.275% | -19.8% | 896 |
| SMAR@2018-04-27 | SMAR | -0.253% | -18.2% | 230 |
| BLI@2004-01-02 | BIG | 0.239% | 17.2% | 891 |
| NAV@2004-01-02 |  | 0.228% | 16.4% | 1082 |
| PVH@2004-01-02 | PVH | -0.220% | -15.8% | 1086 |
| ZUMZ@2005-05-06 | ZUMZ | -0.219% | -15.7% | 479 |
| GME@2004-01-02 | GME | 0.211% | 15.2% | 881 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.03295 | 124.5% | 4.1015% | 29.6% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.03021 | 76.6% | -2.3136% | -16.7% |  |
| 2018-06-12 | LE@2014-04-07 | LE | 0.08065 | 27.2% | 2.1964% | 15.8% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.03083 | 69.1% | 2.1308% | 15.4% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.03256 | -57.2% | -1.8616% | -13.4% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | 0.05031 | -34.4% | -1.7280% | -12.5% |  |
| 2019-09-05 | LE@2014-04-07 | LE | 0.04852 | 35.2% | 1.7060% | 12.3% |  |
| 2019-06-13 | RRGB@2004-01-02 | RRGB | 0.04936 | 31.5% | 1.5547% | 11.2% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.02503 | 62.1% | 1.5547% | 11.2% |  |
| 2020-06-10 | LAKE@2004-01-02 | LAKE | -0.07571 | 20.4% | -1.5454% | -11.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.15 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **90,533**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
