# r2_nw78_same_article_laggard__wide

Wide sets: articles with 2-5 tickers (at least two universe companies; not LIST, analyst or m&a) in the close-to-close window of k; leader = the co-tagged name with the largest |z| that session; a name with |z_lead - z_own| >= 1 and |z_lead| >= 1 above its own |z| scores (z_lead - z_own) / 2, decayed over rows k+1 .. k+3.

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 160% / 24% / 83% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0036 / 0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.26 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.21 | 0.08 |
| residual Sharpe after momentum and reversal | 0.54 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.27 |
| rank IC x 100 | 0.05 | 0.02 |
| IC t-stat | 0.28 | 0.15 |
| P&L t-stat, gross, unsmoothed | 0.63 | 0.24 |
| Sharpe, gross, best-net half-life | 0.48 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.54** | -0.04 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.21 | 0.16 | -0.05 | 0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | 0.02 | -0.09 | 0.14 | -0.00 | -0.07 | 0.07 | 0.01 | -0.08 | 0.01 | 0.05 | -0.03 | -0.02 | -0.01 | 0.05 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.42 | 0.21 | -9.41% | 9.96% | 79.0% |
| 2 | -1.34 | 0.43 | -4.20% | 5.30% | 42.1% |
| 5 | -0.91 | 0.42 | -2.30% | 3.13% | 24.8% |
| 10 | -0.60 | 0.42 | -1.32% | 1.98% | 15.7% |
| 20 | -0.36 | 0.41 | -0.71% | 1.26% | 10.0% |
| 40 | -0.15 | 0.44 | -0.28% | 0.85% | 6.8% |
| 60 | -0.04 | 0.48 | -0.07% | 0.71% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.22 | 0.13 | -0.21 | -0.15 | -0.36 | -0.08 | -0.20 | 0.05 | -0.12 | -0.32 | -0.29 | -0.10 | -0.11 | 0.13 | 0.12 | 0.08 | 0.34 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 1.57 | 0.88 | 0.33 | -2.71 | 1.57 | 0.88 |
| 2013 | -0.19 | 1.11 | 0.42 | 0.15 | -3.38 | 1.11 | 0.42 |
| 2014 | 0.21 | 0.63 | -0.31 | 0.16 | -3.75 | 0.63 | -0.31 |
| 2015 | -0.34 | 1.42 | 0.83 | -0.10 | -2.80 | 1.42 | 0.83 |
| 2016 | -0.62 | -0.53 | -1.07 | 0.07 | -2.58 | -0.53 | -1.07 |
| 2017 | 0.31 | 0.50 | -0.08 | -0.37 | -3.61 | 0.50 | -0.08 |
| 2018 | 0.64 | 0.25 | -0.28 | 0.01 | -2.52 | 0.25 | -0.28 |
| 2019 | -0.20 | -0.26 | -0.77 | 0.92 | -1.48 | -0.26 | -0.77 |
| 2020 | 1.19 | 0.61 | 0.23 | 0.57 | -1.45 | 0.61 | 0.23 |
| 2021 | -0.31 | 0.41 | -0.01 | 0.10 | -1.86 | 0.41 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: 160% of the gross P&L (24% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.67% against 0.89%).
- Against the market: long side 0.82% a year (Sharpe 0.45), short side 0.09% (Sharpe 0.05; positive = its names lagged the market); long share 91%. Raw: long 8.66%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 107% | 0.95% | 0.84 | 0.18 |
| mid | -31% | -0.28% | -0.27 | 0.24 |
| high | 25% | 0.22% | 0.14 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.317% | 35.7% | 985 |
| LYFT@2019-03-29 | LYFT | 0.227% | 25.5% | 442 |
| GEB@2004-01-02 | INO | -0.215% | -24.2% | 1305 |
| AMZN@2004-01-02 | AMZN | 0.153% | 17.3% | 2517 |
| AAPL@2004-01-02 | AAPL | 0.118% | 13.3% | 2517 |
| CLF@2004-01-02 | CLF | 0.117% | 13.1% | 2223 |
| FD@2004-01-02 | M | -0.103% | -11.5% | 2496 |
| GOOGL@2014-04-03 | GOOGL | 0.100% | 11.3% | 1534 |
| NFLX@2004-01-02 | NFLX | 0.099% | 11.2% | 2517 |
| PCG@2004-01-02 | PCG | -0.079% | -8.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | LYFT@2019-03-29 | LYFT | 0.05219 | 17.0% | 0.8849% | 10.0% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.01921 | 37.5% | 0.7201% | 8.1% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.01569 | 41.0% | -0.6430% | -7.2% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00982 | 62.5% | 0.6140% | 6.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00821 | 68.6% | 0.5630% | 6.3% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00699 | 72.7% | 0.5078% | 5.7% |  |
| 2020-06-25 | GEB@2004-01-02 | INO | -0.01553 | 30.9% | -0.4802% | -5.4% |  |
| 2021-02-04 | AMC@2013-12-18 | AMC | -0.02216 | -21.0% | 0.4645% | 5.2% |  |
| 2019-10-24 | TWTR@2013-11-07 | TWTR | 0.02186 | -20.8% | -0.4549% | -5.1% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.01119 | 39.4% | 0.4409% | 5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 16% of the gross P&L (49% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.52% against 0.80%).
- Against the market: long side 0.38% a year (Sharpe 0.11), short side 0.39% (Sharpe 0.12; positive = its names lagged the market); long share 49%. Raw: long 8.26%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.06% | -0.04 | 0.19 |
| mid | 29% | 0.23% | 0.12 | 0.22 |
| high | 79% | 0.63% | 0.18 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.557% | 69.5% | 2285 |
| TSLA@2010-06-29 | TSLA | -0.347% | -43.3% | 2517 |
| PCG@2004-01-02 | PCG | 0.265% | 33.1% | 2517 |
| BA@2004-01-02 | BA | -0.231% | -28.8% | 2517 |
| MGG@2004-01-02 | MGM | 0.183% | 22.9% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.181% | -22.6% | 2517 |
| GM@2010-11-18 | GM | -0.181% | -22.6% | 2517 |
| FD@2004-01-02 | M | -0.180% | -22.4% | 2496 |
| KSS@2004-01-02 | KSS | 0.171% | 21.3% | 2517 |
| TCB@2004-01-02 |  | -0.153% | -19.1% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.01471 | 134.8% | 1.9839% | 24.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.02037 | 92.7% | 1.8884% | 23.6% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | -0.04722 | 37.3% | -1.7628% | -22.0% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.04094 | 39.4% | 1.6136% | 20.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.01613 | 92.6% | -1.4937% | -18.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.01993 | 68.6% | 1.3673% | 17.1% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.02452 | -48.7% | -1.1942% | -14.9% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.02390 | -47.8% | 1.1416% | 14.3% |  |
| 2017-09-01 | HPEw@2015-10-19 | HPE | -0.05075 | -20.8% | 1.0537% | 13.2% |  |
| 2020-05-26 | UAUA@2006-02-02 | UAL | 0.05817 | 16.3% | 0.9481% | 11.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.01 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **86,711**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
