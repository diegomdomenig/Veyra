# r2_nw78_same_article_laggard__wide_1530

[1530] as __wide on articles known by 15:30 of t with z1530[t] at row t, then the full-day z[t] of the same roles over t+1 .. t+2.

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.32 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 212% / 24% / 79% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.32 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | 0.14 |
| residual Sharpe after momentum and reversal | 0.35 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.14 |
| rank IC x 100 | 0.06 | 0.28 |
| IC t-stat | 0.32 | 1.82 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.48 |
| Sharpe, gross, best-net half-life | 0.37 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.35** | -0.03 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.12 | 0.09 | -0.02 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | 0.01 | -0.06 | 0.12 | 0.04 | -0.03 | -0.01 | 0.00 | -0.10 | -0.02 | 0.03 | -0.04 | -0.03 | 0.04 | 0.03 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.56 | 0.12 | -9.80% | 10.00% | 79.3% |
| 2 | -1.75 | 0.07 | -5.33% | 5.30% | 42.1% |
| 5 | -1.17 | 0.16 | -2.98% | 3.13% | 24.8% |
| 10 | -0.80 | 0.19 | -1.80% | 1.98% | 15.8% |
| 20 | -0.47 | 0.26 | -0.98% | 1.27% | 10.1% |
| 40 | -0.22 | 0.32 | -0.45% | 0.86% | 6.8% |
| 60 | -0.09 | 0.37 | -0.18% | 0.71% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.02 | 0.08 | 0.10 | -0.08 | -0.30 | -0.09 | -0.19 | 0.07 | -0.18 | 0.07 | -0.01 | -0.23 | -0.20 | -0.09 | -0.08 | 0.11 | 0.04 | 0.00 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.47 | 1.09 | 0.43 | 0.28 | -2.80 | 1.09 | 0.43 |
| 2013 | 0.01 | 0.93 | 0.25 | 0.51 | -3.59 | 0.93 | 0.25 |
| 2014 | 0.19 | 0.47 | -0.48 | 0.88 | -3.09 | 0.47 | -0.48 |
| 2015 | 0.48 | 0.78 | 0.23 | -1.19 | -4.10 | 0.78 | 0.23 |
| 2016 | 0.40 | -0.41 | -0.94 | 0.15 | -2.64 | -0.41 | -0.94 |
| 2017 | -0.48 | 0.21 | -0.40 | 0.49 | -2.67 | 0.21 | -0.40 |
| 2018 | -0.58 | -0.35 | -0.87 | -0.70 | -3.02 | -0.35 | -0.87 |
| 2019 | 0.08 | -0.35 | -0.85 | 1.45 | -1.24 | -0.35 | -0.85 |
| 2020 | 1.35 | 0.03 | -0.32 | 0.29 | -1.72 | 0.03 | -0.32 |
| 2021 | -0.46 | 1.43 | 1.14 | -0.40 | -2.34 | 1.43 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: 212% of the gross P&L (24% of the absolute contributions); top 10 names: 79%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.61% against 0.78%).
- Against the market: long side 0.72% a year (Sharpe 0.38), short side 0.07% (Sharpe 0.04; positive = its names lagged the market); long share 91%. Raw: long 8.56%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.71% | 0.70 | 0.18 |
| mid | -46% | -0.36% | -0.34 | 0.24 |
| high | 55% | 0.43% | 0.23 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GEB@2004-01-02 | INO | -0.301% | -38.7% | 1305 |
| LYFT@2019-03-29 | LYFT | 0.246% | 31.6% | 442 |
| NVAX@2004-01-02 | NVAX | 0.243% | 31.3% | 985 |
| AMZN@2004-01-02 | AMZN | 0.147% | 18.9% | 2517 |
| GOOGL@2014-04-03 | GOOGL | 0.138% | 17.7% | 1534 |
| TSLA@2010-06-29 | TSLA | 0.132% | 17.0% | 2517 |
| ZM@2019-04-18 | ZM | -0.132% | -17.0% | 442 |
| UBER@2019-05-10 | UBER | 0.128% | 16.4% | 421 |
| AMC@2013-12-18 | AMC | 0.127% | 16.3% | 1491 |
| NEO@2012-12-10 | NEO | -0.116% | -15.0% | 775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.03379 | -41.2% | 1.3923% | 17.9% |  |
| 2020-04-06 | LYFT@2019-03-29 | LYFT | 0.08103 | 17.0% | 1.3738% | 17.7% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.03054 | 37.5% | 1.1446% | 14.7% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.04574 | -21.1% | 0.9630% | 12.4% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.01835 | 41.0% | -0.7521% | -9.7% |  |
| 2020-04-24 | GEB@2004-01-02 | INO | -0.02798 | 21.3% | -0.5954% | -7.7% |  |
| 2020-04-22 | GEB@2004-01-02 | INO | -0.03192 | 18.3% | -0.5835% | -7.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00829 | 68.6% | 0.5685% | 7.3% |  |
| 2020-06-25 | GEB@2004-01-02 | INO | -0.01817 | 30.9% | -0.5618% | -7.2% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00725 | 72.7% | 0.5268% | 6.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: 150% of the gross P&L (49% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.18% against 0.44%).
- Against the market: long side -0.81% a year (Sharpe -0.23), short side 1.25% (Sharpe 0.39; positive = its names lagged the market); long share -186%. Raw: long 7.06%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.11% | -0.06 | 0.19 |
| mid | -3% | -0.01% | -0.01 | 0.22 |
| high | 128% | 0.57% | 0.16 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.293% | 66.1% | 2517 |
| NCLH@2013-01-18 | NCLH | -0.257% | -58.1% | 2014 |
| AMD@2004-01-02 | AMD | -0.251% | -56.6% | 1532 |
| KMRT@2004-01-02 | SHLD | 0.226% | 51.0% | 1490 |
| AMC@2013-12-18 | AMC | 0.206% | 46.4% | 1491 |
| FD@2004-01-02 | M | -0.193% | -43.6% | 2496 |
| GME@2004-01-02 | GME | 0.177% | 39.9% | 2285 |
| DALw@2007-04-26 | DAL | -0.172% | -38.8% | 2517 |
| PCG@2004-01-02 | PCG | 0.170% | 38.3% | 2517 |
| LVS@2004-12-15 | LVS | 0.168% | 37.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.01878 | 95.2% | 1.7887% | 40.4% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.02650 | -48.0% | 1.2720% | 28.7% |  |
| 2019-11-18 | I@2013-04-18 | I | -0.02960 | -40.1% | 1.1876% | 26.8% |  |
| 2017-12-11 | ONCE@2015-01-30 | ONCE | -0.03182 | -35.0% | 1.1128% | 25.1% |  |
| 2012-12-18 | ARB@2004-01-02 | ARB | 0.04487 | 23.6% | 1.0604% | 24.0% |  |
| 2018-12-26 | SGMS@2004-01-02 | SGMS | 0.09371 | 10.7% | 1.0053% | 22.7% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.02908 | -32.6% | 0.9491% | 21.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.01554 | -60.0% | 0.9325% | 21.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01320 | 67.9% | -0.8962% | -20.3% |  |
| 2020-03-12 | NCLH@2013-01-18 | NCLH | 0.02492 | -35.8% | -0.8919% | -20.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.18 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **86,795**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
