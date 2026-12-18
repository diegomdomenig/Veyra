# r2_ps14_liq_matched_horizon_rev__wz3_sq

-Z_3 to t-1 times slow**2 (no gate).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 10% / 7% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.39 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.71 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.75 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 18.3% |
| cost-model cost a year | 5.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 0.84% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.79 |
| residual Sharpe after momentum and reversal | 0.74 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.81 |
| rank IC x 100 | 0.18 | 0.30 |
| IC t-stat | 1.39 | 1.77 |
| P&L t-stat, gross, unsmoothed | 2.71 | 2.32 |
| Sharpe, gross, best-net half-life | 0.66 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.06 |
| best-net half-life | 20 | 40 |
| style R² | 0.60 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **0.74** | -0.01 | 0.54 | 0.71 |
| unsmoothed (h0) | 1.05 | 0.74 | -0.01 | 0.54 | 0.71 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.35 | -0.02 | -0.11 | 0.08 | 0.22 | -0.45 | -0.50 | -0.16 | -0.30 | 0.23 | 0.32 | 0.26 | 0.24 | -0.11 | 0.60 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.75 | 1.05 | -6.66% | 8.96% | 71.1% |
| 2 | -1.22 | 0.94 | -3.47% | 5.88% | 46.7% |
| 5 | -0.64 | 0.87 | -1.91% | 4.24% | 33.6% |
| 10 | -0.30 | 0.82 | -0.91% | 3.16% | 25.1% |
| 20 | -0.14 | 0.66 | -0.45% | 2.31% | 18.3% |
| 40 | -0.15 | 0.40 | -0.54% | 1.69% | 13.4% |
| 60 | -0.21 | 0.25 | -0.75% | 1.42% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.09 | -0.01 | -0.07 | -0.02 | 0.06 | -0.09 | -0.12 | -0.08 | 0.09 | 0.23 | 0.12 | -0.04 | -0.07 | -0.02 | 0.10 | 0.04 | 0.09 | -0.11 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | 4.12 | -3.57 | 4.12 | -3.57 | 1.94 | 0.73 |
| 2013 | 0.26 | 2.65 | -6.77 | 2.65 | -6.77 | 0.86 | -0.70 |
| 2014 | 0.10 | -0.32 | -6.69 | -0.32 | -6.69 | -0.24 | -1.32 |
| 2015 | 0.34 | 1.27 | -4.40 | 1.27 | -4.40 | -1.30 | -2.15 |
| 2016 | -0.31 | 0.18 | -5.41 | 0.18 | -5.41 | 1.26 | 0.08 |
| 2017 | 0.29 | 1.39 | -5.15 | 1.39 | -5.15 | 0.67 | -0.53 |
| 2018 | 0.34 | 1.14 | -4.68 | 1.14 | -4.68 | -0.16 | -1.20 |
| 2019 | -0.41 | -0.72 | -6.37 | -0.72 | -6.37 | 2.51 | 1.40 |
| 2020 | 0.59 | 2.09 | 0.45 | 2.09 | 0.45 | 0.76 | 0.40 |
| 2021 | -0.18 | 0.56 | -2.61 | 0.56 | -2.61 | 1.46 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 34% of the gross P&L (10% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.55% against 2.55%).
- Against the market: long side 1.28% a year (Sharpe 0.90), short side 1.28% (Sharpe 0.70; positive = its names lagged the market); long share 50%. Raw: long 9.15%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.90% | 0.84 | 0.37 |
| mid | 39% | 1.00% | 0.97 | 0.32 |
| high | 26% | 0.66% | 0.66 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| USM@2004-01-02 | USM | 0.028% | 1.1% | 2517 |
| AMG@2004-01-02 | AMG | 0.023% | 0.9% | 2517 |
| SBCF@2004-01-02 | SBCF | 0.023% | 0.9% | 1196 |
| COKE@2004-01-02 | COKE | -0.022% | -0.9% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.022% | 0.9% | 2390 |
| UHS@2004-01-02 | UHS | 0.021% | 0.8% | 2517 |
| TDS@2004-01-02 | TDS | 0.021% | 0.8% | 2517 |
| QSII@2004-01-02 | NXGN | 0.021% | 0.8% | 2517 |
| WYNw@2006-07-19 | TNL | 0.020% | 0.8% | 2516 |
| KAMNA@2004-01-02 | KAMN | 0.020% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00055 | 230.9% | -0.1271% | -0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00103 | 92.6% | 0.0951% | 0.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00052 | 172.2% | 0.0900% | 0.4% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00087 | 80.4% | -0.0697% | -0.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00068 | 99.8% | 0.0680% | 0.3% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00083 | 82.0% | 0.0677% | 0.3% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00094 | 71.5% | 0.0673% | 0.3% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00097 | 65.8% | 0.0640% | 0.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00051 | 121.7% | 0.0626% | 0.2% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00099 | 62.4% | 0.0617% | 0.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.25 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **12,196**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
