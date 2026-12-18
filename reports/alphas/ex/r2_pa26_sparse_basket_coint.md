# r2_pa26_sparse_basket_coint

Minus the z-score (spread / its 252-session sd, clipped at 4, stopped above 4) of logp against a basket of at most 5 of its 30 most return-correlated names (positive lasso selection, NNLS refit, frozen 21 sessions), only where the spread's ADF t <= -3 and half-life is 2-25; bars to t-1.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 13% / 5% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.60 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.38 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.47 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.33% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.84 |
| residual Sharpe after momentum and reversal | 0.81 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.90 |
| rank IC x 100 | -0.06 | -0.11 |
| IC t-stat | -0.60 | -1.04 |
| P&L t-stat, gross, unsmoothed | 2.38 | 2.26 |
| Sharpe, gross, best-net half-life | 0.41 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.57 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.81** | -0.13 | 0.26 | 0.42 |
| unsmoothed (h0) | 0.93 | 0.81 | -0.13 | 0.26 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.21 | -0.07 | -0.05 | 0.05 | 0.13 | -0.66 | -0.07 | -0.20 | -0.34 | 0.25 | 0.27 | 0.19 | 0.19 | -0.17 | 0.57 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.47 | 0.93 | -2.54% | 3.91% | 31.0% |
| 2 | -0.48 | 0.76 | -0.86% | 1.97% | 15.7% |
| 5 | -0.22 | 0.71 | -0.38% | 1.37% | 10.9% |
| 10 | -0.15 | 0.54 | -0.26% | 0.98% | 7.8% |
| 20 | -0.08 | 0.41 | -0.16% | 0.72% | 5.7% |
| 40 | -0.29 | 0.08 | -0.64% | 0.55% | 4.4% |
| 60 | -0.30 | 0.02 | -0.69% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.08 | -0.10 | -0.15 | -0.14 | -0.12 | -0.11 | -0.16 | -0.17 | -0.14 | -0.13 | -0.15 | -0.14 | -0.17 | -0.15 | -0.15 | -0.18 | -0.20 | -0.21 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 3.03 | 0.30 | 3.03 | 0.30 | 2.13 | 1.62 |
| 2013 | -0.11 | 0.76 | -3.55 | 0.76 | -3.55 | 0.36 | -0.40 |
| 2014 | -0.05 | -0.06 | -3.37 | -0.06 | -3.37 | 0.87 | 0.20 |
| 2015 | -0.52 | -1.20 | -4.72 | -1.20 | -4.72 | -1.03 | -1.65 |
| 2016 | 0.16 | 1.68 | -1.32 | 1.68 | -1.32 | 1.47 | 0.87 |
| 2017 | -0.06 | -0.25 | -3.85 | -0.25 | -3.85 | -0.38 | -1.07 |
| 2018 | -0.32 | -0.58 | -4.12 | -0.58 | -4.12 | -1.51 | -2.09 |
| 2019 | -0.11 | -0.40 | -3.19 | -0.40 | -3.19 | -0.11 | -0.64 |
| 2020 | 0.01 | 2.03 | 0.72 | 2.03 | 0.72 | 1.01 | 0.71 |
| 2021 | -0.08 | 2.26 | 0.35 | 2.26 | 0.35 | 0.51 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 90% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.71% against 1.61%).
- Against the market: long side 0.97% a year (Sharpe 0.93), short side 0.64% (Sharpe 0.58; positive = its names lagged the market); long share 60%. Raw: long 8.85%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.30% | 0.34 | 0.32 |
| mid | 40% | 0.65% | 0.75 | 0.33 |
| high | 41% | 0.66% | 0.74 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.048% | 3.0% | 2123 |
| ICPT@2012-10-11 | ICPT | -0.042% | -2.6% | 1644 |
| ATRO@2004-01-02 | ATRO | 0.040% | 2.5% | 1408 |
| PETQ@2017-07-21 | PETQ | 0.039% | 2.4% | 697 |
| CSTM@2013-05-23 | CSTM | 0.036% | 2.3% | 1399 |
| PRTA@2012-12-21 | PRTA | -0.036% | -2.2% | 1633 |
| ILMN@2004-01-02 | ILMN | -0.034% | -2.1% | 1578 |
| CUB@2004-01-02 |  | 0.033% | 2.0% | 1760 |
| PAMT@2012-03-22 | HEAR | -0.033% | -2.0% | 700 |
| RNT@2004-01-02 | PRG | 0.033% | 2.0% | 1647 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00119 | 281.1% | -0.3357% | -2.1% |  |
| 2020-04-06 | MYGN@2004-01-02 | MYGN | -0.01273 | 25.2% | -0.3202% | -2.0% |  |
| 2020-03-24 | DDS@2004-01-02 | DDS | -0.00982 | 32.3% | -0.3175% | -2.0% |  |
| 2020-03-24 | RNT@2004-01-02 | AAN | 0.00838 | 32.4% | 0.2715% | 1.7% |  |
| 2020-04-06 | ELF@2016-09-22 | ELF | 0.01432 | 15.5% | 0.2216% | 1.4% |  |
| 2020-03-24 | SGMS@2004-01-02 | SGMS | -0.00991 | 22.2% | -0.2202% | -1.4% |  |
| 2020-04-01 | AXGN@2013-08-09 | AXGN | 0.01280 | -16.5% | -0.2117% | -1.3% |  |
| 2020-03-19 | RRR@2016-04-27 | RRR | -0.00382 | 53.7% | -0.2054% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00119 | 171.6% | 0.2040% | 1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00118 | 172.2% | -0.2037% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.04 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **58,088**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
