# r2_xs51_insider_vs_short__sell_build

Doubt test: Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; among names with IABS >= 2 only, score -build (do abnormal sellers with shorts building do worse than other abnormal sellers?); position inputs where at least half the universe has u (2018 on), flow inputs before.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.07 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.18 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 13% / -72% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -1.16% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.20% / -0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.17 | 0.08 |
| residual Sharpe after momentum and reversal | 0.07 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.10 |
| rank IC x 100 | 0.04 | 0.02 |
| IC t-stat | 1.07 | 0.41 |
| P&L t-stat, gross, unsmoothed | 0.53 | 0.26 |
| Sharpe, gross, best-net half-life | -0.15 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.17 | **0.07** | 0.01 | 0.13 | 0.01 |
| unsmoothed (h0) | 0.17 | 0.07 | 0.01 | 0.13 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | -0.05 | 0.03 | -0.07 | 0.01 | 0.02 | -0.14 | 0.05 | 0.04 | -0.03 | 0.02 | 0.00 | 0.01 | 0.03 | 0.04 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 0.17 | -3.04% | 3.44% | 27.3% |
| 2 | -0.61 | 0.05 | -2.25% | 2.17% | 17.2% |
| 5 | -0.58 | -0.04 | -2.01% | 1.63% | 12.9% |
| 10 | -0.56 | -0.08 | -1.75% | 1.25% | 9.9% |
| 20 | -0.52 | -0.11 | -1.46% | 0.91% | 7.2% |
| 40 | -0.50 | -0.13 | -1.24% | 0.66% | 5.2% |
| 60 | -0.49 | -0.15 | -1.16% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.02 | 0.02 | -0.01 | -0.03 | -0.05 | -0.02 | -0.03 | -0.01 | -0.01 | -0.04 | 0.01 | -0.03 | -0.02 | 0.04 | 0.03 | 0.06 | 0.00 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.15 | -1.35 | -0.15 | -1.35 | 0.35 | -0.01 |
| 2013 | 0.14 | -0.13 | -1.70 | -0.13 | -1.70 | -1.60 | -2.10 |
| 2014 | 0.23 | 0.78 | -0.43 | 0.78 | -0.43 | -1.97 | -2.40 |
| 2015 | -0.00 | 0.77 | -0.40 | 0.77 | -0.40 | 0.98 | 0.56 |
| 2016 | 0.02 | 1.14 | 0.12 | 1.14 | 0.12 | 0.22 | -0.12 |
| 2017 | 0.22 | 2.19 | 1.05 | 2.19 | 1.05 | 0.71 | 0.32 |
| 2018 | -0.01 | 0.44 | -0.73 | 0.44 | -0.73 | -1.20 | -1.63 |
| 2019 | 0.23 | 0.97 | -0.02 | 0.97 | -0.02 | 1.78 | 1.37 |
| 2020 | -0.24 | -1.34 | -1.87 | -1.34 | -1.87 | -0.67 | -0.92 |
| 2021 | -0.07 | -1.11 | -1.95 | -1.11 | -1.95 | -0.38 | -0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.17

- Top 1% of name-days: -54% of the gross P&L (13% of the absolute contributions); top 10 names: -72%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.68% against 0.65%).
- Against the market: long side 0.04% a year (Sharpe 0.01), short side 0.62% (Sharpe 0.16; positive = its names lagged the market); long share 6%. Raw: long 7.92%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.52% | 0.22 | 0.29 |
| mid | -58% | -0.38% | -0.13 | 0.34 |
| high | 79% | 0.52% | 0.22 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTGT@2007-05-17 | TTGT | -0.268% | -41.1% | 324 |
| RUBI@2014-04-02 | MGNI | -0.232% | -35.5% | 281 |
| KEM@2010-06-22 | KEM | 0.184% | 28.1% | 257 |
| Z@2011-07-20 | Z | -0.177% | -27.1% | 901 |
| AMTD@2004-01-02 | AMTD | 0.153% | 23.5% | 299 |
| PEGA@2004-01-02 | PEGA | 0.152% | 23.3% | 304 |
| AKBA@2014-03-20 | AKBA | -0.148% | -22.7% | 63 |
| NOI@2004-01-02 | NOV | -0.133% | -20.4% | 57 |
| PRTS@2007-02-09 | PRTS | -0.128% | -19.6% | 164 |
| SMTC@2004-01-02 | SMTC | 0.125% | 19.2% | 512 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-02-12 | AXL@2004-01-02 | AXL | 0.06161 | 22.5% | 1.3842% | 21.2% |  |
| 2020-05-05 | AKBA@2014-03-20 | AKBA | -0.03595 | 38.0% | -1.3658% | -20.9% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.01906 | 58.7% | 1.1180% | 17.1% |  |
| 2012-08-27 | KNXA@2005-06-24 | KNXA | -0.02509 | 41.4% | -1.0381% | -15.9% |  |
| 2020-03-17 | FATE@2013-10-01 | FATE | -0.03464 | 28.5% | -0.9862% | -15.1% |  |
| 2012-07-02 | LQDT@2006-02-23 | LQDT | 0.03750 | -24.9% | -0.9334% | -14.3% |  |
| 2020-03-19 | AKBA@2014-03-20 | AKBA | 0.02665 | 34.9% | 0.9294% | 14.2% |  |
| 2020-02-27 | NTNX@2016-09-30 | NTNX | -0.03214 | -28.6% | 0.9191% | 14.1% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | 0.01505 | 59.0% | 0.8871% | 13.6% |  |
| 2019-01-03 | ATRA@2014-10-16 | ATRA | -0.04492 | -19.5% | 0.8740% | 13.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.01 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **66,341**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
