# r2_fc31_cfo_resid_10q__h5

r = SUR(cfo_q / assets[1]) minus its cross-sectional OLS fit on SUR(net_income_q / assets[1]), each session over names whose 10-Q became usable in the last 63 sessions; DECAY(r, 5) from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names (FC31 b).

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.94** |
| Sharpe, gross, unsmoothed | 1.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.91 / 1.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.98 / 1.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 23% / 14% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 4.19 |
| IC t-stat (Newey-West, 10 lags) | 7.71 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0228 / 8.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.74 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -6.68 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 35.5% |
| cost-model cost a year | 30.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.32% / 2.00% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.94 | 1.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.94 | 1.83 |
| residual Sharpe after momentum and reversal | 1.91 | 1.86 |
| Sharpe, gross, returns clipped at ±30% | 1.98 | 1.91 |
| rank IC x 100 | 0.58 | 0.60 |
| IC t-stat | 7.71 | 7.71 |
| P&L t-stat, gross, unsmoothed | 5.74 | 5.12 |
| Sharpe, gross, best-net half-life | 1.94 | 1.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.31 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.94 | **1.91** | 0.04 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.94 | 1.91 | 0.04 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.10 | 0.03 | -0.01 | -0.03 | -0.04 | 0.05 | -0.02 | -0.02 | 0.06 | -0.04 | -0.05 | -0.05 | -0.04 | 0.08 | 0.03 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 1.94 | 0.74% | 4.47% | 35.5% |
| 2 | 0.26 | 1.46 | 0.61% | 2.68% | 21.3% |
| 5 | -0.22 | 1.11 | -0.33% | 1.77% | 14.1% |
| 10 | -0.47 | 0.75 | -0.62% | 1.40% | 11.1% |
| 20 | -0.00 | 0.68 | -0.00% | 0.64% | 5.1% |
| 40 | 0.06 | 0.57 | 0.09% | 0.47% | 3.7% |
| 60 | 0.08 | 0.54 | 0.11% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.36 | 0.25 | 0.23 | 0.17 | 0.16 | 0.21 | 0.17 | 0.14 | 0.18 | 0.14 | 0.08 | 0.10 | 0.01 | 0.01 | -0.03 | 0.04 | 0.11 | 0.02 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 1.84 | -0.48 | 1.84 | -0.48 | 1.84 | -0.48 |
| 2013 | 0.62 | 3.07 | 0.43 | 3.07 | 0.43 | 3.07 | 0.43 |
| 2014 | 0.48 | 2.05 | -0.18 | 2.05 | -0.18 | 2.05 | -0.18 |
| 2015 | 0.60 | 2.74 | 0.70 | 2.74 | 0.70 | 2.74 | 0.70 |
| 2016 | 0.75 | 3.39 | 1.44 | 3.39 | 1.44 | 3.39 | 1.44 |
| 2017 | 1.26 | 3.17 | 1.08 | 3.17 | 1.08 | 3.17 | 1.08 |
| 2018 | 0.86 | 2.55 | 0.88 | 2.55 | 0.88 | 2.55 | 0.88 |
| 2019 | 0.50 | 1.42 | -0.41 | 1.42 | -0.41 | 1.42 | -0.41 |
| 2020 | 0.30 | 1.40 | 0.43 | 1.40 | 0.43 | 1.40 | 0.43 |
| 2021 | -0.11 | 0.39 | -1.18 | 0.39 | -1.18 | 0.39 | -1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.94

- Top 1% of name-days: 37% of the gross P&L (23% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.98 (return a year 5.37% against 5.32%).
- Against the market: long side 3.32% a year (Sharpe 1.45), short side 2.00% (Sharpe 0.87; positive = its names lagged the market); long share 62%. Raw: long 4.33%, short 1.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 3.09% | 1.58 | 0.13 |
| mid | 27% | 1.41% | 0.77 | 0.13 |
| high | 15% | 0.82% | 0.55 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZIXI@2004-01-02 | ZIXI | 0.187% | 3.5% | 10 |
| CTRN@2005-05-18 | CTRN | 0.181% | 3.4% | 87 |
| KMRT@2004-01-02 | SHLD | 0.169% | 3.2% | 40 |
| DOMO@2018-06-29 | DOMO | 0.162% | 3.0% | 14 |
| LORL@2005-12-08 | LORL | 0.157% | 3.0% | 153 |
| FRAN@2011-07-22 | FRAN | -0.154% | -2.9% | 68 |
| DDS@2004-01-02 | DDS | 0.151% | 2.8% | 117 |
| JWN@2004-01-02 | JWN | 0.143% | 2.7% | 119 |
| LE@2014-04-07 | LE | -0.140% | -2.6% | 79 |
| CMN@2004-01-02 |  | -0.125% | -2.3% | 84 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.04804 | -32.2% | 1.5486% | 2.9% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02980 | 46.8% | -1.3957% | -2.6% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.04216 | -29.9% | -1.2599% | -2.4% |  |
| 2020-03-18 | LORL@2005-12-08 | LORL | -0.04734 | -26.2% | 1.2404% | 2.3% |  |
| 2020-03-19 | HDS@2013-06-27 | HDS | -0.05184 | 23.6% | -1.2246% | -2.3% |  |
| 2020-03-18 | TRMR@2013-06-27 | TLRA | -0.04811 | -20.7% | 0.9954% | 1.9% |  |
| 2020-03-16 | LORL@2005-12-08 | LORL | -0.06238 | -15.5% | 0.9676% | 1.8% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | 0.04570 | 20.8% | 0.9522% | 1.8% |  |
| 2020-03-18 | STML@2013-01-29 | STML | 0.04585 | -19.6% | -0.8975% | -1.7% |  |
| 2020-03-19 | STML@2013-01-29 | STML | 0.03923 | 22.9% | 0.8974% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.93 | 0.47 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **73,327**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
