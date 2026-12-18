# r2_nw2_news_day_continuation__1530_news_z3_h5

[1530] as __1530_news_z2_h5 with |z1530[t]| >= 3.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.15 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -74% / 14% / 129% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.21 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.49 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -1.35 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 10.0% |
| cost-model cost a year | 8.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.49% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.34 |
| residual Sharpe after momentum and reversal | 0.33 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.37 |
| rank IC x 100 | 0.02 | 0.01 |
| IC t-stat | 0.21 | 0.17 |
| P&L t-stat, gross, unsmoothed | 0.49 | 1.11 |
| Sharpe, gross, best-net half-life | 0.15 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.10 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **0.33** | -0.00 | -0.50 | 0.04 |
| unsmoothed (h0) | 0.16 | 0.33 | -0.00 | -0.50 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.17 | -0.05 | 0.03 | 0.01 | -0.10 | 0.02 | 0.26 | -0.04 | 0.10 | -0.02 | -0.07 | -0.03 | -0.04 | -0.08 | 0.10 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.16 | -4.37% | 5.67% | 45.0% |
| 2 | -0.30 | 0.12 | -2.33% | 3.09% | 24.5% |
| 5 | -0.19 | 0.12 | -1.28% | 1.88% | 15.0% |
| 10 | -0.11 | 0.15 | -0.64% | 1.27% | 10.0% |
| 20 | -0.21 | 0.00 | -1.00% | 0.78% | 6.2% |
| 40 | -0.41 | -0.18 | -1.40% | 0.54% | 4.3% |
| 60 | -0.41 | -0.16 | -1.16% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.05 | -0.08 | -0.13 | -0.05 | -0.01 | -0.01 | -0.09 | -0.04 | 0.10 | -0.07 | -0.04 | -0.04 | -0.01 | 0.04 | 0.04 | -0.04 | -0.14 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.55 | -0.27 | 0.55 | -0.27 | 0.40 | 0.21 |
| 2013 | 0.29 | 1.82 | 0.86 | 1.82 | 0.86 | 0.81 | 0.30 |
| 2014 | 0.24 | 1.41 | 0.41 | 1.41 | 0.41 | -1.03 | -1.41 |
| 2015 | -0.28 | -1.30 | -1.94 | -1.30 | -1.94 | 0.21 | -0.15 |
| 2016 | -0.31 | 0.06 | -0.73 | 0.06 | -0.73 | 0.16 | -0.15 |
| 2017 | -0.11 | 0.67 | -0.07 | 0.67 | -0.07 | 0.84 | 0.59 |
| 2018 | -0.14 | -1.30 | -1.95 | -1.30 | -1.95 | -1.16 | -1.54 |
| 2019 | 0.02 | 1.45 | 1.06 | 1.45 | 1.06 | 2.15 | 1.94 |
| 2020 | 0.05 | 0.08 | -0.23 | 0.08 | -0.23 | -1.06 | -1.20 |
| 2021 | 0.17 | -0.46 | -0.83 | -0.46 | -0.83 | 0.03 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: -74% of the gross P&L (14% of the absolute contributions); top 10 names: 129%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 1.26% against 1.40%).
- Against the market: long side 0.86% a year (Sharpe 0.13), short side 0.52% (Sharpe 0.08; positive = its names lagged the market); long share 62%. Raw: long 4.56%, short -3.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.35% | 0.07 | 0.11 |
| mid | 164% | 2.31% | 0.41 | 0.15 |
| high | -89% | -1.25% | -0.25 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.605% | 43.0% | 11 |
| RVNC@2014-02-06 | RVNC | -0.543% | -38.6% | 32 |
| ITCI@2014-01-31 | ITCI | 0.466% | 33.1% | 25 |
| ICPT@2012-10-11 | ICPT | 0.450% | 32.1% | 41 |
| NKTR@2004-01-02 | NKTR | 0.448% | 31.9% | 57 |
| RDUS@2014-06-06 | RDUS | 0.413% | 29.4% | 29 |
| HTI@2004-11-01 | HALO | 0.406% | 28.9% | 84 |
| MNTA@2004-06-22 | MNTA | -0.398% | -28.3% | 47 |
| ALLK@2018-07-19 | ALLK | -0.366% | -26.1% | 8 |
| DATA@2013-05-17 | DATA | 0.335% | 23.9% | 2 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-18 | RVNC@2014-02-06 | RVNC | 0.14054 | -39.2% | -5.5078% | -39.3% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.09195 | 57.0% | 5.2408% | 37.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.07084 | 67.9% | 4.8078% | 34.3% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.06748 | 52.9% | -3.5702% | -25.4% |  |
| 2015-09-17 | ITCI@2014-01-31 | ITCI | 0.17331 | 20.1% | 3.4918% | 24.9% |  |
| 2019-06-10 | DATA@2013-05-17 | DATA | 0.09788 | 33.7% | 3.2989% | 23.5% |  |
| 2016-11-09 | ISIS@2004-01-02 | IONS | 0.14356 | 22.0% | 3.1578% | 22.5% |  |
| 2021-12-23 | ALLK@2018-07-19 | ALLK | -0.13823 | 22.2% | -3.0717% | -21.9% |  |
| 2018-06-19 | PTCT@2013-06-20 | PTCT | 0.09969 | -30.6% | -3.0480% | -21.7% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.07683 | 37.5% | -2.8843% | -20.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.10 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **25,440**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
