# r2_fc31_cfo_resid_10q__ctrl_e_h5

Control on the __h5 book: e = SUR(net_income_q / A1) alone, DECAY 5.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 23% / 39% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 2.32 |
| IC t-stat (Newey-West, 10 lags) | 4.25 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0097 / 3.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.96 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.61 | 0.57 |
| residual Sharpe after momentum and reversal | 0.60 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.61 |
| rank IC x 100 | 0.36 | 0.37 |
| IC t-stat | 4.25 | 4.54 |
| P&L t-stat, gross, unsmoothed | 1.87 | 1.74 |
| Sharpe, gross, best-net half-life | 0.02 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.60** | 0.14 | -0.06 | 0.05 |
| unsmoothed (h0) | 0.61 | 0.60 | 0.14 | -0.06 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.18 | 0.12 | 0.02 | -0.04 | 0.02 | 0.63 | -0.06 | 0.34 | 0.13 | -0.29 | -0.30 | -0.13 | -0.20 | 0.40 | 0.52 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | 0.61 | -2.79% | 4.45% | 35.3% |
| 2 | -0.93 | 0.19 | -2.34% | 2.68% | 21.2% |
| 5 | -0.91 | 0.16 | -1.66% | 1.77% | 14.0% |
| 10 | -0.78 | 0.14 | -1.36% | 1.39% | 11.1% |
| 20 | -0.44 | 0.02 | -0.82% | 0.61% | 4.8% |
| 40 | -0.32 | 0.02 | -0.64% | 0.44% | 3.5% |
| 60 | -0.30 | 0.02 | -0.61% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.29 | 0.26 | 0.21 | 0.25 | 0.24 | 0.23 | 0.19 | 0.26 | 0.15 | 0.18 | 0.12 | 0.22 | 0.10 | 0.09 | 0.07 | 0.16 | 0.11 | 0.09 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.32 | -0.79 | -2.45 | -0.79 | -2.45 | 0.58 | 0.17 |
| 2013 | 0.11 | -0.34 | -2.88 | -0.34 | -2.88 | 0.09 | -0.44 |
| 2014 | 0.26 | -1.08 | -3.57 | -1.08 | -3.57 | 1.35 | 0.81 |
| 2015 | 0.91 | 2.15 | -0.14 | 2.15 | -0.14 | 1.57 | 1.24 |
| 2016 | 0.30 | 0.01 | -1.79 | 0.01 | -1.79 | -2.73 | -3.04 |
| 2017 | 0.97 | 2.01 | 0.04 | 2.01 | 0.04 | 0.25 | -0.07 |
| 2018 | 0.24 | -0.19 | -2.06 | -0.19 | -2.06 | -0.12 | -0.49 |
| 2019 | 0.37 | 1.01 | -0.52 | 1.01 | -0.52 | -1.26 | -1.60 |
| 2020 | 0.38 | 1.37 | 0.50 | 1.37 | 0.50 | 0.39 | 0.18 |
| 2021 | 0.03 | 0.44 | -1.05 | 0.44 | -1.05 | 0.60 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: 24% of the gross P&L (23% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.72% against 1.77%).
- Against the market: long side 2.08% a year (Sharpe 0.93), short side -0.32% (Sharpe -0.13; positive = its names lagged the market); long share 118%. Raw: long 3.09%, short -1.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 1.45% | 0.81 | 0.13 |
| mid | 34% | 0.61% | 0.35 | 0.14 |
| high | -16% | -0.29% | -0.19 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | 0.238% | 13.5% | 16 |
| TGI@2004-01-02 | TGI | 0.221% | 12.5% | 161 |
| TDSC@2004-01-02 | DDD | -0.167% | -9.5% | 164 |
| LTD@2004-01-02 | LB | -0.154% | -8.7% | 114 |
| AVM@2004-01-02 |  | 0.146% | 8.3% | 159 |
| ITEK@2015-02-18 | RCKT | -0.146% | -8.3% | 40 |
| ZIXI@2004-01-02 | ZIXI | 0.141% | 8.0% | 10 |
| HOME@2016-08-04 | HOME | 0.138% | 7.8% | 34 |
| CHUY@2012-07-24 | CHUY | 0.135% | 7.6% | 133 |
| CMN@2004-01-02 |  | 0.130% | 7.4% | 84 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.04022 | 46.8% | 1.8836% | 10.7% |  |
| 2020-03-19 | RDNT@2007-02-14 | RDNT | -0.04698 | 33.4% | -1.5685% | -8.9% |  |
| 2020-03-18 | RDNT@2007-02-14 | RDNT | -0.04462 | -32.8% | 1.4647% | 8.3% |  |
| 2020-03-17 | UNFI@2004-01-02 | UNFI | 0.03240 | 35.5% | 1.1486% | 6.5% |  |
| 2020-03-16 | REGI@2012-01-19 | REGI | 0.03712 | -26.6% | -0.9872% | -5.6% |  |
| 2020-03-16 | COHU@2004-01-02 | COHU | 0.04916 | -19.7% | -0.9666% | -5.5% |  |
| 2020-06-15 | SPWH@2014-04-17 | SPWH | 0.07505 | 12.5% | 0.9407% | 5.3% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.01516 | 58.4% | -0.8854% | -5.0% |  |
| 2020-03-19 | STML@2013-01-29 | STML | 0.03791 | 22.9% | 0.8672% | 4.9% |  |
| 2020-03-16 | UNFI@2004-01-02 | UNFI | 0.02954 | 29.2% | 0.8624% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.38 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **74,853**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
