# r2_fc33_accruals_at_filing__xec_rk_h10

The rank of -acc_s minus its fit on the ranks of eps_sue and SUR(cfo_q / assets[1]) (as __xc_rk); held 10 sessions; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 23% / 14% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.53 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 67% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.69 |
| residual Sharpe after momentum and reversal | 0.73 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.69 |
| rank IC x 100 | 0.17 | 0.19 |
| IC t-stat | 3.53 | 3.74 |
| P&L t-stat, gross, unsmoothed | 2.44 | 2.12 |
| Sharpe, gross, best-net half-life | 0.31 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.73** | -0.04 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.75 | 0.73 | -0.04 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.09 | -0.13 | 0.01 | -0.01 | -0.06 | -0.10 | -0.05 | -0.16 | 0.01 | 0.06 | 0.08 | 0.07 | 0.07 | -0.13 | 0.07 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 0.75 | -2.24% | 4.14% | 32.8% |
| 2 | -0.51 | 0.67 | -1.09% | 2.33% | 18.5% |
| 5 | -0.66 | 0.43 | -1.07% | 1.56% | 12.4% |
| 10 | -0.70 | 0.32 | -1.02% | 1.24% | 9.9% |
| 20 | -0.42 | 0.23 | -0.57% | 0.63% | 5.0% |
| 40 | -0.18 | 0.33 | -0.26% | 0.48% | 3.8% |
| 60 | -0.15 | 0.31 | -0.23% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.14 | 0.06 | 0.07 | 0.11 | 0.13 | 0.13 | 0.12 | 0.17 | 0.13 | 0.06 | 0.07 | 0.10 | 0.10 | 0.06 | 0.05 | 0.03 | 0.00 | 0.00 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -1.05 | -2.95 | -1.05 | -2.95 | 0.22 | -0.19 |
| 2013 | 0.27 | 2.11 | -0.43 | 2.11 | -0.43 | -0.79 | -1.49 |
| 2014 | 0.09 | 1.00 | -0.85 | 1.00 | -0.85 | -0.98 | -1.45 |
| 2015 | 0.20 | 0.30 | -1.29 | 0.30 | -1.29 | -0.53 | -1.04 |
| 2016 | 0.27 | 1.36 | -0.47 | 1.36 | -0.47 | 1.74 | 1.24 |
| 2017 | 0.41 | 2.08 | 0.46 | 2.08 | 0.46 | 1.19 | 0.74 |
| 2018 | 0.08 | -0.16 | -1.91 | -0.16 | -1.91 | 0.83 | 0.34 |
| 2019 | 0.10 | -0.46 | -2.15 | -0.46 | -2.15 | 2.59 | 2.08 |
| 2020 | 0.19 | 1.72 | 0.71 | 1.72 | 0.71 | -1.74 | -2.12 |
| 2021 | 0.08 | 0.06 | -1.35 | 0.06 | -1.35 | 1.12 | 0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: 54% of the gross P&L (23% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 2.08% against 2.07%).
- Against the market: long side 1.67% a year (Sharpe 0.58), short side 0.41% (Sharpe 0.14; positive = its names lagged the market); long share 80%. Raw: long 6.70%, short -4.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 1.30% | 0.64 | 0.20 |
| mid | 46% | 0.95% | 0.52 | 0.20 |
| high | -9% | -0.18% | -0.10 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MYOV@2016-10-27 | MYOV | 0.192% | 9.3% | 80 |
| FRAN@2011-07-22 | FRAN | -0.155% | -7.5% | 195 |
| BKE@2004-01-02 | BKE | 0.143% | 6.9% | 299 |
| FLXN@2014-02-12 |  | -0.141% | -6.8% | 200 |
| HIBB@2004-01-02 | HIBB | 0.141% | 6.8% | 316 |
| CMTL@2004-01-02 | CMTL | 0.139% | 6.7% | 282 |
| LCI@2004-01-02 | LCI | -0.134% | -6.5% | 250 |
| GME@2004-01-02 | GME | -0.130% | -6.3% | 264 |
| JWN@2004-01-02 | JWN | 0.122% | 5.9% | 365 |
| PDCO@2004-01-02 | PDCO | 0.118% | 5.7% | 240 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-01 | MYOV@2016-10-27 | MYOV | 0.03988 | 38.2% | 1.5235% | 7.4% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.02316 | 38.4% | 0.8888% | 4.3% |  |
| 2020-12-22 | GME@2004-01-02 | GME | -0.03258 | 25.3% | -0.8244% | -4.0% |  |
| 2014-12-08 | LQDT@2006-02-23 | LQDT | -0.02982 | -27.0% | 0.8052% | 3.9% |  |
| 2019-08-30 | LCI@2004-01-02 | LCI | -0.04882 | 16.0% | -0.7806% | -3.8% |  |
| 2017-08-28 | IMMU@2004-01-02 | IMMU | 0.05134 | 14.1% | 0.7221% | 3.5% |  |
| 2020-03-19 | AKBA@2014-03-20 | AKBA | 0.02058 | 34.9% | 0.7178% | 3.5% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.01229 | 58.4% | -0.7174% | -3.5% |  |
| 2021-04-14 | APPY@2007-08-28 | RIOT | -0.04598 | -15.4% | 0.7061% | 3.4% |  |
| 2020-04-06 | JWN@2004-01-02 | JWN | -0.02910 | 24.1% | -0.7025% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.10 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **81,587**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
