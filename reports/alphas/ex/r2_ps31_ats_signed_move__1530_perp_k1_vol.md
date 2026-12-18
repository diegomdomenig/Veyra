# r2_ps31_ats_signed_move__1530_perp_k1_vol

__1530_perp_k1 sized by volatility (scale='vol').

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.45** |
| Sharpe, gross, unsmoothed | 1.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.37 / 1.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.44 / 1.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 2.17 |
| IC t-stat (Newey-West, 10 lags) | 6.26 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 6.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | -16.74 |
| Sharpe, net, traded one session later | -1.96 |
| Sharpe, net of the cost model ($100M) | -4.28 |
| annual return, net of 5 bps | -2.18% |
| daily turnover | 17.6% |
| cost-model cost a year | 5.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.45 | 1.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.45 | 1.39 |
| residual Sharpe after momentum and reversal | 1.37 | 1.34 |
| Sharpe, gross, returns clipped at ±30% | 1.44 | 1.37 |
| rank IC x 100 | 0.33 | 0.33 |
| IC t-stat | 6.26 | 5.86 |
| P&L t-stat, gross, unsmoothed | 4.36 | 4.33 |
| Sharpe, gross, best-net half-life | 0.24 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.82 | -1.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.45 | **1.37** | 0.01 | 0.02 | 0.01 |
| unsmoothed (h0) | 1.45 | 1.37 | 0.01 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.12 | 0.23 | 0.03 | -0.08 | 0.30 | 0.06 | -0.30 | 0.14 | -0.02 | -0.12 | -0.03 | -0.13 | -0.04 | 0.21 | 0.24 | -2.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -16.74 | 1.45 | -15.52% | 16.62% | 131.9% |
| 2 | -8.87 | 1.15 | -9.06% | 9.99% | 79.3% |
| 5 | -5.81 | 0.90 | -6.10% | 6.80% | 54.0% |
| 10 | -4.08 | 0.75 | -4.39% | 4.94% | 39.2% |
| 20 | -2.90 | 0.55 | -3.22% | 3.58% | 28.4% |
| 40 | -2.14 | 0.35 | -2.47% | 2.63% | 20.8% |
| 60 | -1.82 | 0.24 | -2.18% | 2.22% | 17.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.02 | -0.02 | 0.02 | -0.01 | 0.04 | 0.02 | -0.02 | -0.00 | -0.00 | -0.07 | -0.01 | 0.09 | 0.03 | -0.01 | -0.04 | -0.01 | 0.07 | 0.05 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.65 | -20.79 | 1.65 | -20.79 | 0.00 | -2.78 |
| 2013 | 0.43 | 0.84 | -22.44 | 0.84 | -22.44 | 0.30 | -2.58 |
| 2014 | 0.48 | 1.76 | -20.41 | 1.76 | -20.41 | -1.45 | -3.42 |
| 2015 | 0.16 | 0.32 | -18.44 | 0.32 | -18.44 | -0.75 | -2.72 |
| 2016 | 0.03 | 1.47 | -16.36 | 1.47 | -16.36 | 1.12 | -1.32 |
| 2017 | 0.43 | 2.35 | -23.19 | 2.35 | -23.19 | 0.29 | -2.63 |
| 2018 | 0.70 | 3.85 | -15.93 | 3.85 | -15.93 | -0.21 | -2.75 |
| 2019 | 0.19 | 0.97 | -20.51 | 0.97 | -20.51 | 0.46 | -2.09 |
| 2020 | 0.18 | 0.49 | -10.25 | 0.49 | -10.25 | 1.69 | 0.46 |
| 2021 | 0.42 | 2.25 | -14.82 | 2.25 | -14.82 | 0.19 | -1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.45

- Top 1% of name-days: 12% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.44 (return a year 1.31% against 1.35%).
- Against the market: long side 0.70% a year (Sharpe 0.58), short side 0.64% (Sharpe 0.52; positive = its names lagged the market); long share 52%. Raw: long 8.59%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.77% | 1.25 | 0.32 |
| mid | 41% | 0.55% | 0.90 | 0.33 |
| high | 2% | 0.03% | 0.05 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UIS@2004-01-02 | UIS | 0.025% | 1.9% | 2517 |
| SAH@2004-01-02 | SAH | 0.023% | 1.7% | 2517 |
| WSO@2004-01-02 | WSO | 0.023% | 1.7% | 2517 |
| RHI@2004-01-02 | RHI | 0.022% | 1.6% | 2517 |
| CWT@2004-01-02 | CWT | 0.022% | 1.6% | 2517 |
| AMHC@2004-01-02 | TVTY | -0.020% | -1.5% | 2517 |
| HIBB@2004-01-02 | HIBB | 0.020% | 1.5% | 2517 |
| CLB@2004-01-02 | CLB | -0.019% | -1.4% | 2517 |
| ANK@2004-01-02 | ATNI | -0.019% | -1.4% | 2290 |
| AIMT@2015-08-06 |  | -0.018% | -1.4% | 895 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00094 | 171.6% | -0.1608% | -1.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00125 | 92.6% | 0.1162% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00071 | 130.0% | 0.0918% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00090 | 99.8% | 0.0902% | 0.7% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00101 | 80.4% | -0.0811% | -0.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00123 | 62.9% | -0.0776% | -0.6% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00092 | 82.0% | 0.0752% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00058 | 124.5% | 0.0724% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00030 | 230.9% | -0.0704% | -0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00047 | 146.0% | 0.0680% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.31 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **31,012**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
