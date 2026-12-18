# r2_nw2_news_day_continuation__id_hold63

zi[k] (open -> close part of the news-day move) on HARDF, non-earnings days with |z[k]| >= 0.5, held flat over k+1 .. k+63 (the slow drift).

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 14% / 1% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 3.09 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 3.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.27 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.28 |
| residual Sharpe after momentum and reversal | 0.55 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.31 |
| rank IC x 100 | 0.14 | 0.13 |
| IC t-stat | 3.09 | 2.79 |
| P&L t-stat, gross, unsmoothed | 1.27 | 0.90 |
| Sharpe, gross, best-net half-life | 0.31 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.27 |
| best-net half-life | 20 | 60 |
| style R² | 0.11 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.55** | 0.07 | -0.12 | 0.08 |
| unsmoothed (h0) | 0.41 | 0.55 | 0.07 | -0.12 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.11 | -0.03 | 0.04 | -0.02 | -0.08 | 0.29 | 0.08 | 0.10 | 0.13 | -0.11 | -0.11 | -0.08 | -0.05 | 0.04 | 0.11 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.41 | -0.59% | 1.14% | 9.0% |
| 2 | -0.23 | 0.35 | -0.43% | 0.84% | 6.6% |
| 5 | -0.22 | 0.31 | -0.39% | 0.71% | 5.6% |
| 10 | -0.17 | 0.32 | -0.30% | 0.61% | 4.9% |
| 20 | -0.14 | 0.31 | -0.23% | 0.51% | 4.1% |
| 40 | -0.16 | 0.26 | -0.25% | 0.42% | 3.4% |
| 60 | -0.15 | 0.25 | -0.24% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.11 | 0.09 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 | 0.10 | 0.09 | 0.09 | 0.08 | 0.08 | 0.09 | 0.09 | 0.09 | 0.11 | 0.09 | 0.10 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.52 | -1.33 | -0.52 | -1.33 | 0.58 | 0.13 |
| 2013 | 0.09 | -0.34 | -1.32 | -0.34 | -1.32 | -1.13 | -1.76 |
| 2014 | -0.02 | 0.15 | -0.61 | 0.15 | -0.61 | 0.32 | -0.15 |
| 2015 | 0.08 | -1.39 | -2.21 | -1.39 | -2.21 | -1.05 | -1.56 |
| 2016 | 0.08 | 0.16 | -0.56 | 0.16 | -0.56 | -0.45 | -0.93 |
| 2017 | 0.14 | 1.12 | 0.36 | 1.12 | 0.36 | 0.44 | -0.03 |
| 2018 | 0.24 | 1.08 | 0.33 | 1.08 | 0.33 | 1.36 | 0.88 |
| 2019 | 0.19 | 1.32 | 0.66 | 1.32 | 0.66 | 1.88 | 1.46 |
| 2020 | 0.30 | 0.58 | 0.09 | 0.58 | 0.09 | 0.13 | -0.22 |
| 2021 | 0.20 | 1.38 | 0.63 | 1.38 | 0.63 | 0.55 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: 35% of the gross P&L (14% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.81% against 0.80%).
- Against the market: long side 0.39% a year (Sharpe 0.23), short side 0.42% (Sharpe 0.24; positive = its names lagged the market); long share 48%. Raw: long 8.26%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.57% | 0.48 | 0.27 |
| mid | 25% | 0.20% | 0.15 | 0.33 |
| high | 4% | 0.03% | 0.03 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.073% | 9.1% | 495 |
| ICPT@2012-10-11 | ICPT | -0.069% | -8.6% | 1424 |
| CLVS@2011-11-16 | CLVS | 0.066% | 8.3% | 1479 |
| GES@2004-01-02 | GES | -0.066% | -8.2% | 830 |
| MXL@2010-03-24 | MXL | 0.064% | 8.0% | 912 |
| ICHR@2016-12-09 | ICHR | -0.064% | -7.9% | 475 |
| LCI@2004-01-02 | LCI | 0.062% | 7.7% | 1448 |
| PUMP@2017-03-17 | PUMP | -0.061% | -7.6% | 151 |
| CARA@2014-01-31 | CARA | 0.059% | 7.4% | 777 |
| ITCI@2014-01-31 | ITCI | -0.059% | -7.4% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00420 | 199.7% | 0.8381% | 10.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00256 | 295.4% | -0.7564% | -9.4% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00540 | -86.4% | -0.4665% | -5.8% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00391 | 103.9% | 0.4062% | 5.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00144 | 281.1% | -0.4035% | -5.0% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00568 | 61.9% | 0.3518% | 4.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00463 | -75.9% | 0.3512% | 4.4% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | -0.00532 | -64.7% | 0.3442% | 4.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00273 | 124.5% | -0.3402% | -4.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00437 | 77.5% | -0.3386% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.15 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **24,992**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
