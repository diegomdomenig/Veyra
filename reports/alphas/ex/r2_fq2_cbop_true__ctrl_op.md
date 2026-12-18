# r2_fq2_cbop_true__ctrl_op

Control: accrual-based operating profitability OP / assets a year earlier (FQ1's form), the same OP without the working-capital correction.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -96% / 13% / 8% |
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 2.42 |
| IC t-stat (Newey-West, 10 lags) | 7.07 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0072 / 7.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.93 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.43% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.17 |
| residual Sharpe after momentum and reversal | 0.67 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.31 |
| rank IC x 100 | 0.72 | 0.95 |
| IC t-stat | 7.07 | 5.71 |
| P&L t-stat, gross, unsmoothed | 1.93 | 0.48 |
| Sharpe, gross, best-net half-life | 0.70 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.02 |
| best-net half-life | 0 | 0 |
| style R² | 0.37 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.67** | 0.07 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.70 | 0.67 | 0.07 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.17 | -0.34 | 0.10 | 0.05 | -0.18 | 0.11 | 0.03 | 0.11 | 0.18 | -0.01 | -0.10 | 0.42 | -0.04 | 0.05 | 0.37 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 0.70 | 0.84% | 0.34% | 2.7% |
| 2 | 0.40 | 0.67 | 0.81% | 0.30% | 2.4% |
| 5 | 0.38 | 0.64 | 0.76% | 0.29% | 2.3% |
| 10 | 0.36 | 0.62 | 0.71% | 0.28% | 2.2% |
| 20 | 0.33 | 0.60 | 0.66% | 0.27% | 2.2% |
| 40 | 0.35 | 0.62 | 0.68% | 0.27% | 2.1% |
| 60 | 0.38 | 0.65 | 0.72% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.71 | 0.71 | 0.70 | 0.69 | 0.69 | 0.69 | 0.69 | 0.69 | 0.67 | 0.67 | 0.67 | 0.66 | 0.66 | 0.66 | 0.66 | 0.66 | 0.66 | 0.66 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | -1.13 | -1.47 | -1.13 | -1.47 | -1.13 | -1.47 |
| 2013 | 0.09 | -0.45 | -0.82 | -0.45 | -0.82 | -0.45 | -0.82 |
| 2014 | 0.84 | 0.29 | -0.03 | 0.29 | -0.03 | 0.29 | -0.03 |
| 2015 | 0.77 | 1.82 | 1.47 | 1.82 | 1.47 | 1.82 | 1.47 |
| 2016 | 0.48 | 0.65 | 0.32 | 0.65 | 0.32 | 0.65 | 0.32 |
| 2017 | 0.98 | 0.36 | 0.03 | 0.36 | 0.03 | 0.36 | 0.03 |
| 2018 | 0.89 | 1.43 | 1.11 | 1.43 | 1.11 | 1.43 | 1.11 |
| 2019 | 0.41 | -0.42 | -0.77 | -0.42 | -0.77 | -0.42 | -0.77 |
| 2020 | 0.48 | 0.09 | -0.17 | 0.09 | -0.17 | 0.09 | -0.17 |
| 2021 | 2.03 | 2.88 | 2.68 | 2.88 | 2.68 | 2.88 | 2.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: -96% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.74% against 1.43%).
- Against the market: long side 0.97% a year (Sharpe 0.54), short side 0.43% (Sharpe 0.20; positive = its names lagged the market); long share 69%. Raw: long 8.85%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.70% | 0.68 | 0.32 |
| mid | 22% | 0.31% | 0.29 | 0.34 |
| high | 29% | 0.41% | 0.42 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.066% | -4.6% | 2285 |
| STMP@2004-01-02 |  | 0.064% | 4.5% | 2424 |
| MED@2004-01-02 | MED | 0.060% | 4.2% | 2465 |
| FLGT@2016-09-29 | FLGT | 0.058% | 4.1% | 442 |
| SGMS@2004-01-02 | SGMS | 0.057% | 4.0% | 2358 |
| TSLA@2010-06-29 | TSLA | -0.054% | -3.8% | 2478 |
| ALNY@2004-05-28 | ALNY | -0.053% | -3.7% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.050% | -3.5% | 2517 |
| TTD@2016-09-21 | TTD | 0.050% | 3.5% | 1070 |
| MANH@2004-01-02 | MANH | 0.050% | 3.5% | 2480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00119 | 295.4% | -0.3527% | -2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00182 | 168.1% | -0.3063% | -2.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00209 | 146.0% | 0.3055% | 2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00216 | 130.4% | 0.2821% | 2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00128 | 170.8% | -0.2192% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00122 | 171.6% | -0.2094% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00103 | 199.7% | 0.2055% | 1.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00189 | 97.6% | -0.1844% | -1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00156 | 114.4% | -0.1784% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00090 | 193.5% | -0.1748% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.91 | 0.53 | 0.75 |

## Trials

Trials in this window, every evaluation counted: **54,014**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
