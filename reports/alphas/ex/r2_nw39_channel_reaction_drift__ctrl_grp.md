# r2_nw39_channel_reaction_drift__ctrl_grp

Control: the composite's events (the eight signed groups) with every sign +1 (plain continuation of the same events).

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 17% / -41% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.80 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.04% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.30 |
| residual Sharpe after momentum and reversal | 0.52 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.31 |
| rank IC x 100 | 0.08 | 0.08 |
| IC t-stat | 1.81 | 1.72 |
| P&L t-stat, gross, unsmoothed | 0.69 | 0.92 |
| Sharpe, gross, best-net half-life | 0.04 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.52** | 0.04 | -0.55 | 0.12 |
| unsmoothed (h0) | 0.23 | 0.52 | 0.04 | -0.55 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.13 | 0.10 | 0.06 | -0.07 | 0.03 | 0.41 | 0.10 | 0.14 | 0.12 | -0.18 | -0.16 | -0.15 | -0.11 | 0.15 | 0.21 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.23 | -4.75% | 5.87% | 46.6% |
| 2 | -0.57 | 0.19 | -2.65% | 3.29% | 26.1% |
| 5 | -0.64 | 0.00 | -2.40% | 2.16% | 17.1% |
| 10 | -0.66 | -0.12 | -2.08% | 1.45% | 11.5% |
| 20 | -0.54 | -0.10 | -1.48% | 0.96% | 7.6% |
| 40 | -0.35 | 0.02 | -0.88% | 0.68% | 5.4% |
| 60 | -0.29 | 0.04 | -0.73% | 0.59% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.10 | 0.10 | 0.03 | 0.06 | 0.06 | 0.04 | 0.02 | -0.06 | -0.05 | 0.00 | 0.02 | -0.04 | -0.01 | -0.00 | 0.04 | 0.04 | 0.02 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | -0.47 | -1.75 | -0.47 | -1.75 | 0.46 | 0.05 |
| 2013 | 0.11 | 0.52 | -1.02 | 0.52 | -1.02 | 0.82 | 0.38 |
| 2014 | -0.01 | -0.23 | -1.92 | -0.23 | -1.92 | -0.81 | -1.18 |
| 2015 | 0.26 | -0.10 | -1.33 | -0.10 | -1.33 | -0.83 | -1.20 |
| 2016 | 0.13 | -0.00 | -1.08 | -0.00 | -1.08 | -0.85 | -1.28 |
| 2017 | 0.03 | 1.91 | 0.70 | 1.91 | 0.70 | 2.04 | 1.69 |
| 2018 | 0.09 | -0.71 | -1.76 | -0.71 | -1.76 | 0.91 | 0.58 |
| 2019 | 0.08 | 0.35 | -0.54 | 0.35 | -0.54 | 0.40 | 0.06 |
| 2020 | 0.17 | -0.20 | -0.89 | -0.20 | -0.89 | -1.02 | -1.29 |
| 2021 | -0.04 | 1.16 | 0.37 | 1.16 | 0.37 | -0.12 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: -38% of the gross P&L (17% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 1.24% against 1.37%).
- Against the market: long side -0.31% a year (Sharpe -0.06), short side 1.66% (Sharpe 0.33; positive = its names lagged the market); long share -23%. Raw: long 7.57%, short -6.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | 1.59% | 0.53 | 0.21 |
| mid | 62% | 0.85% | 0.22 | 0.29 |
| high | -79% | -1.08% | -0.31 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.582% | 42.5% | 106 |
| OMER@2009-10-08 | OMER | -0.276% | -20.1% | 424 |
| PCG@2004-01-02 | PCG | -0.270% | -19.7% | 567 |
| TSLA@2010-06-29 | TSLA | 0.211% | 15.4% | 2074 |
| MMR@2004-01-02 | MMR | -0.209% | -15.2% | 46 |
| NVAX@2004-01-02 | NVAX | -0.208% | -15.2% | 391 |
| VVUS@2004-01-02 | VVUS | -0.200% | -14.6% | 238 |
| BA@2004-01-02 | BA | -0.192% | -14.0% | 2009 |
| ITEK@2015-02-18 | RCKT | 0.183% | 13.3% | 121 |
| TLRY@2018-07-19 | TLRY | -0.180% | -13.1% | 87 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.04830 | 57.0% | 2.7529% | 20.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.02753 | 87.0% | -2.3946% | -17.5% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02956 | 73.9% | 2.1830% | 16.0% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.03366 | -61.9% | 2.0854% | 15.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02564 | 77.5% | -1.9880% | -14.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.02618 | 74.6% | -1.9527% | -14.3% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.01921 | 83.4% | 1.6023% | 11.7% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | -0.03114 | -49.6% | 1.5454% | 11.3% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.02643 | 57.0% | -1.5060% | -11.0% |  |
| 2019-11-18 | I@2013-04-18 | I | -0.03734 | -40.1% | 1.4980% | 10.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.11 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **75,560**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
