# r2_nw73_stale_news_fade__h3

As main, decayed over rows k+1 .. k+3.

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.08 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.34 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 26% / -8% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 5.9% |
| cost-model cost a year | 2.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 0.41% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.34 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.22 | 0.13 |
| residual Sharpe after momentum and reversal | 0.08 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.34 |
| rank IC x 100 | 0.03 | 0.07 |
| IC t-stat | 0.66 | 1.11 |
| P&L t-stat, gross, unsmoothed | 0.66 | 0.42 |
| Sharpe, gross, best-net half-life | 0.22 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.35 | **0.08** | -0.12 | 0.32 | 0.26 |
| unsmoothed (h0) | 0.22 | -0.09 | -0.03 | 0.62 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.32 | 0.03 | -0.13 | 0.06 | 0.14 | -0.46 | -0.28 | -0.20 | -0.24 | 0.23 | 0.28 | 0.19 | 0.22 | -0.14 | 0.42 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.14 | 0.22 | -12.76% | 13.79% | 109.5% |
| 2 | -1.52 | 0.05 | -5.83% | 5.79% | 45.9% |
| 5 | -0.91 | 0.24 | -2.72% | 3.19% | 25.3% |
| 10 | -0.51 | 0.35 | -1.30% | 1.95% | 15.5% |
| 20 | -0.31 | 0.32 | -0.72% | 1.23% | 9.8% |
| 40 | -0.25 | 0.24 | -0.57% | 0.86% | 6.8% |
| 60 | -0.22 | 0.22 | -0.50% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.01 | -0.04 | -0.03 | 0.01 | -0.01 | 0.02 | 0.06 | 0.08 | 0.03 | 0.00 | -0.04 | -0.05 | -0.02 | -0.01 | -0.05 | -0.06 | -0.01 | -0.02 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 0.23 | -0.90 | 0.62 | -2.05 | 0.08 | -0.39 |
| 2013 | -0.03 | 0.29 | -0.96 | -0.02 | -3.49 | 0.18 | -0.38 |
| 2014 | 0.09 | 0.56 | -0.49 | -0.78 | -4.01 | 0.45 | -0.11 |
| 2015 | 0.02 | -0.68 | -1.56 | 0.78 | -1.40 | -1.13 | -1.58 |
| 2016 | 0.15 | 1.49 | 0.54 | 1.04 | -1.36 | 2.65 | 2.17 |
| 2017 | 0.05 | -0.92 | -1.88 | -1.37 | -3.87 | -2.14 | -2.64 |
| 2018 | -0.07 | 0.87 | -0.12 | 0.58 | -2.34 | 0.31 | -0.15 |
| 2019 | 0.10 | 0.14 | -0.79 | 0.38 | -2.17 | 0.24 | -0.25 |
| 2020 | 0.35 | 1.03 | 0.54 | 1.59 | -0.08 | 0.77 | 0.48 |
| 2021 | -0.13 | 0.06 | -0.80 | -1.14 | -2.97 | 0.21 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.35

- Top 1% of name-days: 76% of the gross P&L (26% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.83% against 0.90%).
- Against the market: long side 0.14% a year (Sharpe 0.07), short side 0.74% (Sharpe 0.36; positive = its names lagged the market); long share 16%. Raw: long 8.01%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.05% | -0.04 | 0.18 |
| mid | -14% | -0.13% | -0.09 | 0.31 |
| high | 120% | 1.08% | 0.66 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVAX@2004-02-19 | DVAX | -0.094% | -10.5% | 970 |
| WFR@2004-01-02 | SUNE | -0.090% | -10.0% | 650 |
| FOLD@2007-05-31 | FOLD | -0.078% | -8.6% | 1754 |
| MDCO@2004-01-02 |  | -0.073% | -8.1% | 2034 |
| GMCR@2004-01-02 |  | 0.072% | 8.0% | 1068 |
| ROKU@2017-09-28 | ROKU | 0.064% | 7.2% | 818 |
| PCG@2004-01-02 | PCG | 0.063% | 7.0% | 2517 |
| MMR@2004-01-02 |  | 0.062% | 6.9% | 375 |
| MRTX@2013-07-15 | MRTX | -0.060% | -6.7% | 1002 |
| Z@2011-07-20 | Z | 0.060% | 6.6% | 2365 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00866 | 74.6% | 0.6461% | 7.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00609 | 87.0% | 0.5298% | 5.9% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00720 | 71.9% | 0.5182% | 5.8% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00981 | 51.7% | 0.5073% | 5.6% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00556 | -82.8% | 0.4605% | 5.1% | yes |
| 2018-06-05 | TXMD@2013-04-23 | TXMD | 0.03287 | 13.2% | 0.4349% | 4.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00418 | 95.2% | -0.3977% | -4.4% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00627 | 63.2% | 0.3962% | 4.4% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.01729 | -21.1% | -0.3641% | -4.1% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | -0.03189 | 11.2% | -0.3565% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: 116% of the gross P&L (17% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.86% against 1.29%).
- Against the market: long side 0.60% a year (Sharpe 0.13), short side 0.69% (Sharpe 0.15; positive = its names lagged the market); long share 47%. Raw: long 8.32%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.33% | 0.11 | 0.16 |
| mid | 60% | 0.77% | 0.21 | 0.28 |
| high | 14% | 0.19% | 0.05 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HRTX@2014-01-23 | HRTX | 0.322% | 25.0% | 95 |
| VVUS@2004-01-02 | VVUS | 0.284% | 22.1% | 127 |
| TLRY@2018-07-19 | TLRY | 0.264% | 20.6% | 70 |
| GBT@2015-08-12 | GBT | 0.254% | 19.7% | 163 |
| AMC@2013-12-18 | AMC | -0.228% | -17.7% | 208 |
| INSY@2013-05-02 | INSY | -0.222% | -17.3% | 163 |
| RJET@2004-05-27 | RJET | 0.207% | 16.1% | 79 |
| JCP@2004-01-02 | JCP | -0.192% | -14.9% | 366 |
| PBYI@2012-10-19 | PBYI | -0.181% | -14.1% | 173 |
| ICPT@2012-10-11 | ICPT | 0.177% | 13.8% | 256 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.03357 | 77.5% | 2.6032% | 20.3% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.04187 | 52.9% | 2.2150% | 17.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01825 | 92.7% | -1.6923% | -13.2% |  |
| 2012-01-03 | END@2004-06-15 | END | -0.18340 | 9.2% | -1.6884% | -13.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01704 | 95.2% | -1.6223% | -12.6% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | -0.08383 | 18.7% | -1.5636% | -12.2% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.02401 | -61.9% | -1.4875% | -11.6% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.02775 | -49.7% | 1.3786% | 10.7% |  |
| 2021-05-03 | NABI@2004-01-02 | VXRT | -0.05177 | -25.6% | 1.3255% | 10.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01785 | 73.9% | 1.3179% | 10.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.02 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **83,883**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
