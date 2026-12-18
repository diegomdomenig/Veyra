# r2_fq29_cash_backing_3y__ratio_q8

__ratio over 8 quarters (at least 6).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.43 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.67% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 61% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.87 |
| residual Sharpe after momentum and reversal | 0.64 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.90 |
| rank IC x 100 | 0.17 | 0.22 |
| IC t-stat | 2.43 | 2.67 |
| P&L t-stat, gross, unsmoothed | 2.29 | 2.91 |
| Sharpe, gross, best-net half-life | 0.68 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.52 |
| best-net half-life | 40 | 10 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.64** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.68 | 0.64 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.05 | -0.05 | 0.04 | -0.05 | 0.02 | -0.07 | -0.09 | 0.07 | -0.07 | -0.08 | -0.01 | -0.00 | -0.05 | 0.05 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.68 | 0.33% | 0.33% | 2.6% |
| 2 | 0.25 | 0.65 | 0.33% | 0.30% | 2.4% |
| 5 | 0.25 | 0.65 | 0.33% | 0.28% | 2.3% |
| 10 | 0.28 | 0.67 | 0.37% | 0.28% | 2.2% |
| 20 | 0.27 | 0.66 | 0.37% | 0.27% | 2.1% |
| 40 | 0.30 | 0.68 | 0.40% | 0.26% | 2.1% |
| 60 | 0.28 | 0.66 | 0.37% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.16 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.14 | 0.15 | 0.15 | 0.14 | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.14 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 1.15 | 0.68 | 1.15 | 0.68 | 1.39 | 0.97 |
| 2013 | 0.34 | 1.91 | 1.35 | 1.91 | 1.35 | 1.51 | 1.06 |
| 2014 | 0.61 | 1.35 | 0.89 | 1.35 | 0.89 | 0.85 | 0.45 |
| 2015 | 0.16 | 1.22 | 0.71 | 1.22 | 0.71 | 1.48 | 1.02 |
| 2016 | 0.12 | 0.55 | 0.10 | 0.55 | 0.10 | 0.69 | 0.32 |
| 2017 | 0.07 | 0.65 | 0.14 | 0.65 | 0.14 | 0.46 | 0.02 |
| 2018 | 0.47 | 1.77 | 1.34 | 1.77 | 1.34 | 1.49 | 1.11 |
| 2019 | 0.12 | 0.29 | -0.14 | 0.29 | -0.14 | 0.16 | -0.21 |
| 2020 | -0.51 | -1.46 | -1.89 | -1.46 | -1.89 | -0.78 | -1.15 |
| 2021 | -0.03 | 0.68 | 0.35 | 0.68 | 0.35 | 0.51 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 23% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 0.94% against 0.91%).
- Against the market: long side 0.10% a year (Sharpe 0.07), short side 0.82% (Sharpe 0.61; positive = its names lagged the market); long share 11%. Raw: long 7.97%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.28% | 0.35 | 0.32 |
| mid | 41% | 0.38% | 0.48 | 0.33 |
| high | 28% | 0.26% | 0.36 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.056% | -6.1% | 1471 |
| DDS@2004-01-02 | DDS | 0.054% | 5.9% | 2517 |
| UNT@2004-01-02 | UNT | 0.053% | 5.8% | 1237 |
| ADPT@2014-06-25 | ADPT | 0.052% | 5.7% | 420 |
| NFLX@2004-01-02 | NFLX | -0.048% | -5.3% | 2517 |
| FTAI@2015-05-15 | FTAI | -0.048% | -5.2% | 400 |
| FTNT@2009-11-18 | FTNT | 0.047% | 5.2% | 2429 |
| LTHM@2018-10-11 | LTHM | -0.045% | -4.9% | 530 |
| CWT@2004-01-02 | CWT | 0.045% | 4.9% | 2517 |
| SCST@2004-01-02 | SAIA | -0.044% | -4.9% | 2431 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00192 | 146.0% | -0.2808% | -3.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00152 | 124.5% | 0.1890% | 2.1% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00189 | 86.9% | -0.1640% | -1.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00219 | -64.1% | 0.1405% | 1.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00212 | 62.9% | -0.1332% | -1.5% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.00227 | -57.2% | 0.1299% | 1.4% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | -0.00246 | 50.8% | -0.1248% | -1.4% |  |
| 2020-12-09 | MTSC@2004-01-02 | MTSC | -0.00239 | 51.8% | -0.1240% | -1.4% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00180 | -68.0% | 0.1223% | 1.3% |  |
| 2015-05-15 | NYLD@2013-07-17 | NYLD | 0.00244 | -48.8% | -0.1191% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.12 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **37,900**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
