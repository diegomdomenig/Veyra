# r2_al62_tech_peer_momentum__l2_1530_xown_strict

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 2 sessions ending at 15:30 of t (row t-1 plus the partial day), all peers, residual on own; patents matched by exact name only (catalogue D7).

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 12% / -11% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.57 |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -2.25 |
| annual return, net of 5 bps | -1.61% |
| daily turnover | 14.2% |
| cost-model cost a year | 8.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.93% / -1.47% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.83 |
| residual Sharpe after momentum and reversal | 0.72 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.81 |
| rank IC x 100 | 0.18 | 0.22 |
| IC t-stat | 1.34 | 1.53 |
| P&L t-stat, gross, unsmoothed | 2.33 | 2.87 |
| Sharpe, gross, best-net half-life | 0.12 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **0.72** | -0.02 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.69 | 0.72 | -0.02 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | 0.08 | -0.03 | 0.02 | -0.00 | 0.09 | -0.01 | 0.07 | -0.03 | -0.08 | -0.07 | -0.09 | -0.09 | 0.07 | 0.02 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.57 | 0.69 | -10.45% | 12.21% | 96.9% |
| 2 | -1.84 | 0.59 | -5.64% | 7.20% | 57.2% |
| 5 | -1.29 | 0.41 | -3.93% | 4.94% | 39.2% |
| 10 | -0.94 | 0.32 | -2.91% | 3.64% | 28.9% |
| 20 | -0.71 | 0.21 | -2.28% | 2.69% | 21.4% |
| 40 | -0.50 | 0.17 | -1.73% | 2.05% | 16.2% |
| 60 | -0.45 | 0.12 | -1.61% | 1.79% | 14.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | -0.03 | -0.07 | 0.16 | 0.20 | 0.04 | -0.01 | -0.02 | -0.07 | -0.07 | -0.06 | 0.05 | -0.16 | -0.23 | 0.01 | -0.11 | 0.02 | 0.03 | -0.13 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | 1.23 | -3.46 | 1.23 | -3.46 | -0.31 | -0.69 |
| 2013 | 0.82 | 3.18 | -2.08 | 3.18 | -2.08 | 0.97 | 0.27 |
| 2014 | 0.39 | 1.74 | -3.19 | 1.74 | -3.19 | -0.08 | -0.93 |
| 2015 | -0.53 | -0.34 | -4.78 | -0.34 | -4.78 | 0.71 | 0.16 |
| 2016 | -0.10 | -0.14 | -4.41 | -0.14 | -4.41 | -1.32 | -2.04 |
| 2017 | 0.19 | -0.20 | -4.44 | -0.20 | -4.44 | -0.81 | -1.55 |
| 2018 | 0.08 | 0.46 | -3.70 | 0.46 | -3.70 | 0.44 | -0.18 |
| 2019 | 0.34 | 1.04 | -3.17 | 1.04 | -3.17 | -0.51 | -1.19 |
| 2020 | -0.06 | 0.55 | -2.72 | 0.55 | -2.72 | 0.70 | 0.27 |
| 2021 | 0.03 | 0.11 | -3.95 | 0.11 | -3.95 | 1.25 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: 36% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.91% against 2.01%).
- Against the market: long side 2.59% a year (Sharpe 0.81), short side -0.58% (Sharpe -0.18; positive = its names lagged the market); long share 129%. Raw: long 10.47%, short -8.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.15% | 0.66 | 0.32 |
| mid | 2% | 0.05% | 0.03 | 0.34 |
| high | 40% | 0.81% | 0.62 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLT@2004-01-02 | POLY | -0.125% | -6.2% | 2517 |
| FARO@2004-01-02 | FARO | 0.121% | 6.0% | 2517 |
| GB@2004-01-02 | ITGR | -0.119% | -5.9% | 2517 |
| SGMO@2004-01-02 | SGMO | 0.112% | 5.6% | 1890 |
| TROX@2012-06-18 | TROX | -0.107% | -5.3% | 1277 |
| AVAV@2007-01-23 | AVAV | -0.105% | -5.2% | 2474 |
| OSTK@2004-01-02 | OSTK | -0.102% | -5.1% | 1654 |
| PTLA@2013-05-22 |  | -0.101% | -5.0% | 1427 |
| ISIS@2004-01-02 | IONS | 0.098% | 4.9% | 2517 |
| PANL@2004-01-02 | OLED | 0.097% | 4.8% | 2035 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.01032 | 58.5% | 0.6032% | 3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00319 | 168.1% | -0.5363% | -2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00262 | 193.5% | 0.5072% | 2.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00297 | 170.8% | 0.5064% | 2.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00638 | 76.3% | 0.4867% | 2.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00346 | 130.0% | -0.4493% | -2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00204 | 199.7% | -0.4071% | -2.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00389 | 103.9% | 0.4041% | 2.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00325 | 121.7% | 0.3957% | 2.0% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00516 | 74.6% | -0.3846% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.10 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **57,472**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
