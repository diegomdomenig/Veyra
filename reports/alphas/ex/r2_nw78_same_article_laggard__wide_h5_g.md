# r2_nw78_same_article_laggard__wide_h5_g

Post-hoc: __wide_h5 gated (live names only, at least 10), neutralised to market and styles.

Family NW, catalogue idea NW78; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.38 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.47 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 48% / -20% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.82.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.30 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.16 | 0.16 |
| residual Sharpe after momentum and reversal | 0.38 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.39 |
| rank IC x 100 | 0.01 | -0.03 |
| IC t-stat | 0.17 | -0.57 |
| P&L t-stat, gross, unsmoothed | 0.51 | 0.47 |
| Sharpe, gross, best-net half-life | 0.30 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.43 | **0.38** | 0.05 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.16 | 0.10 | 0.03 | 0.12 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.08 | -0.00 | -0.01 | 0.09 | 0.12 | 0.01 | 0.07 | -0.04 | -0.07 | -0.03 | -0.08 | -0.01 | 0.07 | 0.03 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 0.16 | -8.47% | 9.42% | 74.7% |
| 2 | -0.47 | 0.43 | -2.52% | 4.58% | 36.3% |
| 5 | -0.30 | 0.43 | -1.20% | 2.70% | 21.5% |
| 10 | -0.19 | 0.41 | -0.60% | 1.70% | 13.5% |
| 20 | -0.12 | 0.37 | -0.32% | 1.06% | 8.4% |
| 40 | -0.09 | 0.32 | -0.20% | 0.70% | 5.6% |
| 60 | -0.07 | 0.30 | -0.16% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.00 | 0.03 | 0.06 | 0.02 | -0.00 | 0.06 | 0.01 | 0.09 | 0.01 | -0.00 | -0.03 | -0.02 | 0.03 | -0.03 | -0.07 | -0.04 | -0.03 | -0.04 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.30 | -0.60 | 0.52 | -1.03 | 0.99 | 0.50 |
| 2013 | -0.10 | 0.56 | -0.48 | -0.07 | -1.87 | 0.19 | -0.35 |
| 2014 | -0.12 | 0.34 | -1.02 | -2.02 | -4.13 | 0.85 | 0.19 |
| 2015 | 0.02 | 1.71 | 0.77 | -0.47 | -1.99 | 0.83 | 0.38 |
| 2016 | 0.11 | 0.50 | -0.28 | 0.85 | -0.56 | -0.42 | -0.82 |
| 2017 | -0.16 | -0.77 | -1.62 | -0.65 | -2.25 | -0.26 | -0.64 |
| 2018 | 0.04 | 0.67 | 0.05 | 0.72 | -0.43 | 0.87 | 0.47 |
| 2019 | 0.16 | 0.69 | 0.05 | 0.81 | -0.38 | 0.60 | 0.21 |
| 2020 | -0.02 | 0.12 | -0.36 | -0.05 | -0.85 | 0.44 | 0.16 |
| 2021 | 0.10 | 0.55 | -0.11 | 0.81 | -0.39 | -0.25 | -0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.43

- Top 1% of name-days: 53% of the gross P&L (48% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.85% against 1.75%).
- Against the market: long side 0.31% a year (Sharpe 0.08), short side 1.49% (Sharpe 0.40; positive = its names lagged the market); long share 17%. Raw: long 8.13%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.26% | 0.23 | 0.08 |
| mid | 20% | 0.34% | 0.19 | 0.15 |
| high | 65% | 1.15% | 0.32 | 0.77 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BA@2004-01-02 | BA | -0.479% | -27.4% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.277% | -15.8% | 2487 |
| MGG@2004-01-02 | MGM | 0.255% | 14.6% | 2517 |
| FD@2004-01-02 | M | -0.250% | -14.3% | 2490 |
| NVAX@2004-01-02 | NVAX | 0.241% | 13.8% | 827 |
| LYFT@2019-03-29 | LYFT | 0.186% | 10.6% | 441 |
| GME@2004-01-02 | GME | -0.185% | -10.6% | 2180 |
| AMD@2004-01-02 | AMD | -0.177% | -10.1% | 1493 |
| UBER@2019-05-10 | UBER | 0.171% | 9.8% | 416 |
| GMCR@2004-01-02 |  | 0.166% | 9.5% | 1068 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ARMK@2013-12-12 | ARMK | -0.03987 | 41.2% | -1.6424% | -9.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.01499 | 92.6% | -1.3883% | -7.9% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | 0.03658 | -33.4% | -1.2210% | -7.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01081 | 103.9% | -1.1239% | -6.4% |  |
| 2020-03-18 | CCL@2004-01-02 | CCL | -0.03825 | -26.8% | 1.0262% | 5.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.01383 | 68.6% | 0.9492% | 5.4% |  |
| 2020-03-16 | LVS@2004-12-15 | LVS | -0.05324 | -17.6% | 0.9364% | 5.4% |  |
| 2021-01-06 | CHNG@2019-06-27 | CHNG | -0.03099 | 30.0% | -0.9310% | -5.3% |  |
| 2020-03-12 | CCL@2004-01-02 | CCL | -0.02983 | -31.2% | 0.9299% | 5.3% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.01936 | -47.8% | 0.9245% | 5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 48% of the gross P&L (16% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 1.21% against 1.19%).
- Against the market: long side -0.69% a year (Sharpe -0.11), short side 1.79% (Sharpe 0.30; positive = its names lagged the market); long share -62%. Raw: long 6.94%, short -5.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -62% | -0.74% | -0.39 | 0.07 |
| mid | 47% | 0.56% | 0.18 | 0.13 |
| high | 115% | 1.37% | 0.20 | 0.79 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -1.020% | -85.7% | 1035 |
| BA@2004-01-02 | BA | -0.629% | -52.8% | 738 |
| ARMK@2013-12-12 | ARMK | 0.548% | 46.0% | 30 |
| GME@2004-01-02 | GME | 0.504% | 42.3% | 267 |
| MGG@2004-01-02 | MGM | 0.464% | 38.9% | 458 |
| PCG@2004-01-02 | PCG | -0.390% | -32.8% | 121 |
| LCC@2005-09-27 | AAL | 0.381% | 32.0% | 458 |
| TGT@2004-01-02 | TGT | -0.379% | -31.8% | 539 |
| NFLX@2004-01-02 | NFLX | 0.367% | 30.8% | 1051 |
| MWD@2004-01-02 | MS | -0.367% | -30.8% | 332 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | ARMK@2013-12-12 | ARMK | -0.20860 | -28.5% | 5.9452% | 50.0% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.11153 | 41.0% | -4.5706% | -38.4% |  |
| 2021-02-04 | GME@2004-01-02 | GME | 0.06259 | -42.1% | -2.6355% | -22.2% |  |
| 2020-03-12 | NCLH@2013-01-18 | NCLH | 0.06953 | -35.8% | -2.4890% | -20.9% |  |
| 2020-03-12 | CCL@2004-01-02 | CCL | -0.07898 | -31.2% | 2.4619% | 20.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01599 | 134.8% | 2.1566% | 18.1% |  |
| 2020-03-13 | CCL@2004-01-02 | CCL | -0.12297 | 17.4% | -2.1440% | -18.0% |  |
| 2020-03-12 | DALw@2007-04-26 | DAL | 0.10068 | -21.0% | -2.1141% | -17.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.02989 | 68.6% | 2.0510% | 17.2% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.04127 | -47.8% | 1.9710% | 16.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.02 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **86,851**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
