# r2_nw19_news_day_momentum__hi_share

Main among names with 40% or more news days, gated.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.91 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.92 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 23% / 98% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.69 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 2.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.81 |
| Sharpe, net, traded one session later | 0.81 |
| Sharpe, net of the cost model ($100M) | 0.80 |
| annual return, net of 5 bps | 7.39% |
| daily turnover | 6.5% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.73% / 3.74% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.45 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.65 | 0.44 |
| residual Sharpe after momentum and reversal | 0.91 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.44 |
| rank IC x 100 | 0.07 | 0.04 |
| IC t-stat | 1.69 | 1.07 |
| P&L t-stat, gross, unsmoothed | 1.95 | 1.34 |
| Sharpe, gross, best-net half-life | 0.93 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.81 | 0.37 |
| best-net half-life | 5 | 2 |
| style R² | 0.05 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.93 | **0.91** | 0.36 | -0.11 | 0.03 |
| unsmoothed (h0) | 0.65 | 0.61 | 0.22 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | 0.06 | 0.03 | -0.02 | 0.04 | 0.16 | 0.03 | 0.02 | 0.05 | -0.10 | -0.07 | -0.13 | -0.07 | 0.07 | 0.05 | 0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 0.65 | 2.91% | 1.74% | 13.8% |
| 2 | 0.71 | 0.86 | 6.66% | 1.10% | 8.7% |
| 5 | 0.81 | 0.93 | 7.39% | 0.83% | 6.5% |
| 10 | 0.79 | 0.89 | 6.94% | 0.70% | 5.6% |
| 20 | 0.72 | 0.82 | 5.97% | 0.61% | 4.9% |
| 40 | 0.67 | 0.77 | 5.12% | 0.55% | 4.4% |
| 60 | 0.62 | 0.73 | 4.53% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.07 | 0.03 | 0.03 | 0.06 | 0.04 | 0.01 | 0.02 | 0.04 | 0.02 | 0.01 | 0.07 | 0.07 | 0.08 | 0.06 | 0.06 | 0.08 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.19 | -0.40 | -0.22 | -0.62 | -0.19 | -0.40 |
| 2013 | -0.11 | -2.35 | -2.51 | -1.71 | -2.07 | -2.35 | -2.51 |
| 2014 | -0.05 | 1.52 | 1.37 | 0.78 | 0.49 | 1.52 | 1.37 |
| 2015 | -0.01 | 0.08 | -0.11 | -1.20 | -1.65 | 0.08 | -0.11 |
| 2016 | 0.23 | 1.01 | 0.90 | 1.13 | 0.87 | 1.01 | 0.90 |
| 2017 | -0.05 | -0.43 | -0.59 | 0.10 | -0.28 | -0.43 | -0.59 |
| 2018 | 0.11 | 1.46 | 1.36 | 1.33 | 1.12 | 1.46 | 1.36 |
| 2019 | 0.12 | 0.61 | 0.47 | -1.41 | -1.60 | 0.61 | 0.47 |
| 2020 | 0.32 | 3.15 | 3.07 | 3.27 | 3.14 | 3.15 | 3.07 |
| 2021 | 0.12 | 1.49 | 1.38 | 1.16 | 0.96 | 1.49 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.93

- Top 1% of name-days: 73% of the gross P&L (23% of the absolute contributions); top 10 names: 98%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 8.38% against 8.46%).
- Against the market: long side 4.73% a year (Sharpe 0.58), short side 3.74% (Sharpe 0.50; positive = its names lagged the market); long share 56%. Raw: long 12.61%, short -4.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.19% | -0.59 | 0.00 |
| mid | 0% | 0.02% | 0.09 | 0.00 |
| high | 102% | 8.63% | 0.95 | 1.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 4.056% | 47.9% | 2052 |
| SNAP@2017-03-02 | SNAP | 1.336% | 15.8% | 967 |
| HPQ@2004-01-02 | HPQ | 1.276% | 15.1% | 1753 |
| F@2004-01-02 | F | -1.167% | -13.8% | 2496 |
| TWTR@2013-11-07 | TWTR | 0.841% | 9.9% | 1803 |
| VRX@2004-01-02 | BHC | 0.725% | 8.6% | 1431 |
| MRNA@2018-12-07 | MRNA | 0.718% | 8.5% | 320 |
| FON@2004-01-02 | S | -0.610% | -7.2% | 608 |
| GE@2004-01-02 | GE | 0.574% | 6.8% | 2517 |
| WPI@2004-01-02 |  | 0.572% | 6.8% | 1438 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-07-27 | TWTR@2013-11-07 | TWTR | 0.24876 | -20.5% | -5.1097% | -6.0% |  |
| 2016-11-01 | VRX@2004-01-02 | VRX | -0.14562 | 33.7% | -4.9140% | -5.8% |  |
| 2020-03-25 | BA@2004-01-02 | BA | -0.16487 | 24.3% | -4.0095% | -4.7% |  |
| 2020-07-06 | TSLA@2010-06-29 | TSLA | 0.25043 | 13.5% | 3.3756% | 4.0% |  |
| 2020-03-16 | BA@2004-01-02 | BA | -0.13397 | -23.8% | 3.1950% | 3.8% |  |
| 2020-04-06 | BA@2004-01-02 | BA | -0.15760 | 19.5% | -3.0692% | -3.6% |  |
| 2020-03-24 | F@2004-01-02 | F | 0.12315 | 23.4% | 2.8868% | 3.4% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.11264 | 25.4% | -2.8650% | -3.4% |  |
| 2020-04-06 | LYFT@2019-03-29 | LYFT | 0.16595 | 17.0% | 2.8136% | 3.3% |  |
| 2020-03-12 | BA@2004-01-02 | BA | -0.15521 | -18.1% | 2.8107% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: 29% of the gross P&L (14% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 4.85% against 4.85%).
- Against the market: long side 2.74% a year (Sharpe 0.41), short side 2.11% (Sharpe 0.32; positive = its names lagged the market); long share 56%. Raw: long 8.78%, short -3.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.20% | -0.69 | 0.00 |
| mid | 0% | 0.01% | 0.05 | 0.00 |
| high | 104% | 5.04% | 0.67 | 0.78 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 1.530% | 31.6% | 1649 |
| SNAP@2017-03-02 | SNAP | 1.323% | 27.3% | 351 |
| HPQ@2004-01-02 | HPQ | 0.957% | 19.7% | 843 |
| MRNA@2018-12-07 | MRNA | 0.849% | 17.5% | 320 |
| TWTR@2013-11-07 | TWTR | 0.775% | 16.0% | 1400 |
| VRX@2004-01-02 | VRX | 0.733% | 15.1% | 522 |
| BAC@2004-01-02 | BAC | -0.710% | -14.6% | 645 |
| F@2004-01-02 | F | 0.707% | 14.6% | 1932 |
| GE@2004-01-02 | GE | 0.684% | 14.1% | 1212 |
| GM@2010-11-18 | GM | -0.652% | -13.5% | 1959 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-07-27 | TWTR@2013-11-07 | TWTR | 0.23984 | -20.5% | -4.9264% | -10.2% |  |
| 2016-11-01 | VRX@2004-01-02 | VRX | -0.13262 | 33.7% | -4.4750% | -9.2% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.11090 | 25.4% | -2.8205% | -5.8% |  |
| 2020-12-01 | ZM@2019-04-18 | ZM | -0.17693 | -15.1% | 2.6650% | 5.5% |  |
| 2020-11-30 | MRNA@2018-12-07 | MRNA | 0.12935 | 20.2% | 2.6179% | 5.4% |  |
| 2018-05-02 | SNAP@2017-03-02 | SNAP | -0.11219 | -21.9% | 2.4614% | 5.1% |  |
| 2020-08-12 | TSLA@2010-06-29 | TSLA | 0.18550 | 13.1% | 2.4344% | 5.0% |  |
| 2018-10-25 | TWTR@2013-11-07 | TWTR | 0.13996 | 15.5% | 2.1649% | 4.5% |  |
| 2020-11-27 | MRNA@2018-12-07 | MRNA | 0.13144 | 16.3% | 2.1490% | 4.4% |  |
| 2013-09-20 | RIMM@2004-01-02 | BBRY | 0.11986 | -17.1% | -2.0451% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.15 | 0.06 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **70,772**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
