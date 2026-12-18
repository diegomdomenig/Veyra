# r2_nw2_news_day_continuation__1530_hard_z2_h5

[1530] a non-LIST CORP article known by 15:30 of t (not earnings, any number of tickers up to 5), |z1530[t]| >= 2, H = 5.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 157% / 14% / 155% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.16 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0068 / -1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 4.5% |
| cost-model cost a year | 2.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.38% / 0.35% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.34.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.18 | 0.53 |
| residual Sharpe after momentum and reversal | 0.34 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.57 |
| rank IC x 100 | -0.09 | 0.05 |
| IC t-stat | -1.16 | 0.69 |
| P&L t-stat, gross, unsmoothed | 0.59 | 1.72 |
| Sharpe, gross, best-net half-life | -0.01 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | 0.05 |
| best-net half-life | 40 | 2 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.18 | **0.34** | -0.01 | -0.44 | 0.04 |
| unsmoothed (h0) | 0.18 | 0.34 | -0.01 | -0.44 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.15 | -0.08 | 0.07 | -0.02 | -0.11 | 0.10 | 0.14 | 0.03 | 0.09 | -0.04 | -0.09 | -0.05 | -0.05 | 0.01 | 0.07 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.18 | -3.75% | 5.17% | 41.0% |
| 2 | -0.30 | 0.11 | -2.24% | 2.93% | 23.3% |
| 5 | -0.46 | -0.15 | -2.98% | 1.82% | 14.4% |
| 10 | -0.46 | -0.22 | -2.77% | 1.22% | 9.7% |
| 20 | -0.49 | -0.30 | -2.58% | 0.76% | 6.0% |
| 40 | -0.22 | -0.01 | -0.84% | 0.56% | 4.5% |
| 60 | -0.24 | -0.02 | -0.78% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | 0.04 | 0.05 | -0.04 | -0.04 | -0.08 | -0.04 | -0.07 | -0.01 | -0.07 | -0.01 | -0.07 | -0.03 | -0.00 | -0.05 | -0.05 | -0.00 | -0.03 | -0.15 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -1.01 | -1.82 | -1.01 | -1.82 | 0.26 | 0.04 |
| 2013 | 0.05 | 0.89 | 0.04 | 0.89 | 0.04 | -0.29 | -0.61 |
| 2014 | -0.28 | -1.71 | -2.73 | -1.71 | -2.73 | -0.73 | -0.95 |
| 2015 | -0.23 | 0.57 | -0.13 | 0.57 | -0.13 | 0.64 | 0.35 |
| 2016 | -0.06 | -0.49 | -1.14 | -0.49 | -1.14 | -2.00 | -2.26 |
| 2017 | 0.27 | 1.98 | 1.33 | 1.98 | 1.33 | 0.55 | 0.30 |
| 2018 | -0.24 | -0.87 | -1.51 | -0.87 | -1.51 | 0.75 | 0.49 |
| 2019 | -0.60 | 0.41 | -0.03 | 0.41 | -0.03 | 0.65 | 0.47 |
| 2020 | 0.30 | 1.64 | 1.37 | 1.64 | 1.37 | -0.41 | -0.59 |
| 2021 | -0.01 | 0.38 | -0.05 | 0.38 | -0.05 | 0.33 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.18

- Top 1% of name-days: 157% of the gross P&L (14% of the absolute contributions); top 10 names: 155%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 1.57% against 1.52%).
- Against the market: long side -1.19% a year (Sharpe -0.20), short side 2.69% (Sharpe 0.41; positive = its names lagged the market); long share -80%. Raw: long 1.11%, short 0.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 1.31% | 0.30 | 0.09 |
| mid | 66% | 1.00% | 0.18 | 0.13 |
| high | -53% | -0.80% | -0.17 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDUS@2014-06-06 | RDUS | 0.468% | 30.8% | 30 |
| ACOR@2006-02-10 | ACOR | 0.455% | 30.0% | 42 |
| ALNY@2004-05-28 | ALNY | 0.423% | 27.9% | 76 |
| VRX@2004-01-02 | BHC | 0.341% | 22.5% | 97 |
| SGEN@2004-01-02 | SGEN | 0.341% | 22.5% | 50 |
| ALEC@2019-02-07 | ALEC | 0.339% | 22.4% | 4 |
| ALLO@2018-10-11 | ALLO | -0.330% | -21.7% | 11 |
| AMRS@2010-09-28 | AMRS | 0.319% | 21.0% | 4 |
| RVNC@2014-02-06 | RVNC | -0.311% | -20.5% | 27 |
| ITCI@2014-01-31 | ITCI | 0.309% | 20.3% | 25 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-06 | ALEC@2019-02-07 | ALEC | 0.30323 | 12.0% | 3.6429% | 24.0% |  |
| 2018-11-15 | PCG@2004-01-02 | PCG | -0.10426 | -30.7% | 3.1984% | 21.1% |  |
| 2021-11-09 | AMRS@2010-09-28 | AMRS | -0.07836 | -38.7% | 3.0307% | 20.0% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.07709 | 37.5% | -2.8943% | -19.1% |  |
| 2015-09-17 | ITCI@2014-01-31 | ITCI | 0.13162 | 20.1% | 2.6519% | 17.5% |  |
| 2021-10-13 | ALLO@2018-10-11 | ALLO | -0.13423 | 18.7% | -2.5087% | -16.6% |  |
| 2016-11-09 | ISIS@2004-01-02 | IONS | 0.11018 | 22.0% | 2.4235% | 16.0% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.11504 | -21.1% | 2.4219% | 16.0% |  |
| 2019-06-07 | LJPC@2004-01-02 | LJPC | 0.09093 | 25.6% | 2.3266% | 15.4% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | -0.04788 | -48.5% | 2.3216% | 15.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | -0.05 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **25,692**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
