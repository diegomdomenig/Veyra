# r2_nw2_news_day_continuation__hardnf

As main on HARD days without a focused CORP article (variant c).

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 112% / 15% / 53% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.50 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0023 / -0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.84 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -1.28% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.11% / 0.71% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.18.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.57 |
| residual Sharpe after momentum and reversal | 0.48 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.56 |
| rank IC x 100 | -0.03 | -0.00 |
| IC t-stat | -0.50 | -0.02 |
| P&L t-stat, gross, unsmoothed | 1.26 | 1.82 |
| Sharpe, gross, best-net half-life | -0.19 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.43 |
| best-net half-life | 60 | 0 |
| style R² | 0.07 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.48** | -0.02 | -0.20 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.48 | -0.02 | -0.20 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.13 | -0.06 | 0.06 | -0.05 | -0.03 | 0.14 | 0.03 | 0.11 | 0.06 | -0.02 | -0.06 | -0.02 | -0.09 | 0.06 | 0.07 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.40 | -6.06% | 8.74% | 69.3% |
| 2 | -0.64 | 0.06 | -4.04% | 4.22% | 33.5% |
| 5 | -0.88 | -0.35 | -4.40% | 2.41% | 19.1% |
| 10 | -0.86 | -0.41 | -3.21% | 1.42% | 11.3% |
| 20 | -0.71 | -0.34 | -2.23% | 0.92% | 7.3% |
| 40 | -0.56 | -0.22 | -1.48% | 0.64% | 5.1% |
| 60 | -0.50 | -0.19 | -1.28% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.01 | 0.02 | 0.03 | -0.03 | -0.04 | -0.07 | -0.06 | 0.05 | -0.06 | 0.07 | -0.02 | -0.02 | 0.04 | 0.05 | -0.01 | 0.01 | -0.01 | -0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.76 | -0.98 | 0.76 | -0.98 | -0.13 | -0.49 |
| 2013 | -0.25 | -1.61 | -3.16 | -1.61 | -3.16 | -1.76 | -2.14 |
| 2014 | -0.17 | 0.39 | -1.15 | 0.39 | -1.15 | -1.49 | -1.95 |
| 2015 | 0.16 | 0.94 | -0.36 | 0.94 | -0.36 | 0.29 | -0.05 |
| 2016 | 0.05 | -0.72 | -2.19 | -0.72 | -2.19 | -0.46 | -0.77 |
| 2017 | -0.32 | 0.31 | -0.91 | 0.31 | -0.91 | 0.63 | 0.23 |
| 2018 | 0.10 | -0.09 | -1.23 | -0.09 | -1.23 | -0.39 | -0.71 |
| 2019 | 0.04 | 0.75 | -0.06 | 0.75 | -0.06 | 0.03 | -0.30 |
| 2020 | 0.33 | 2.41 | 1.69 | 2.41 | 1.69 | 0.34 | 0.05 |
| 2021 | -0.01 | 0.13 | -1.08 | 0.13 | -1.08 | 0.25 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 112% of the gross P&L (15% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 2.70% against 2.86%).
- Against the market: long side 0.09% a year (Sharpe 0.02), short side 2.76% (Sharpe 0.49; positive = its names lagged the market); long share 3%. Raw: long 6.98%, short -4.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -34% | -0.98% | -0.32 | 0.08 |
| mid | -19% | -0.54% | -0.12 | 0.15 |
| high | 153% | 4.38% | 0.76 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRED@2004-01-02 | FRED | 0.419% | 14.6% | 24 |
| ISIS@2004-01-02 | IONS | 0.412% | 14.4% | 167 |
| MRNA@2018-12-07 | MRNA | 0.394% | 13.8% | 180 |
| CTL@2004-01-02 | LUMN | -0.385% | -13.5% | 70 |
| WYNw@2006-07-19 | WYND | -0.383% | -13.4% | 31 |
| MYL@2004-01-02 |  | 0.379% | 13.3% | 314 |
| WPI@2004-01-02 | AGN | 0.373% | 13.0% | 404 |
| AMD@2004-01-02 | AMD | 0.316% | 11.0% | 105 |
| HZNP@2011-07-28 | HZNP | -0.301% | -10.5% | 80 |
| AVII@2004-01-02 | SRPT | 0.296% | 10.3% | 42 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-18 | WYNw@2006-07-19 | WYND | 0.13656 | -30.6% | -4.1721% | -14.6% |  |
| 2019-06-25 | WPI@2004-01-02 | AGN | 0.13807 | 25.4% | 3.5015% | 12.3% |  |
| 2018-01-22 | JUNO@2014-12-19 | JUNO | 0.12709 | 26.8% | 3.4092% | 11.9% |  |
| 2015-09-30 | HZNP@2011-07-28 | HZNP | -0.17053 | 17.9% | -3.0536% | -10.7% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | -0.12976 | -22.8% | 2.9597% | 10.4% |  |
| 2014-06-04 | PL@2004-01-02 | PL | 0.15373 | 18.1% | 2.7855% | 9.7% |  |
| 2016-11-09 | ISIS@2004-01-02 | IONS | 0.12427 | 22.0% | 2.7335% | 9.6% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.04212 | -64.0% | 2.6963% | 9.4% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.11657 | -21.1% | 2.4541% | 8.6% |  |
| 2016-10-31 | CTL@2004-01-02 | CTL | 0.18119 | -12.5% | -2.2716% | -8.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.02 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **23,648**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
