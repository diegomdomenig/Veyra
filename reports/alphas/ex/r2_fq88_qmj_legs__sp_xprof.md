# r2_fq88_qmj_legs__sp_xprof

SAFE + PAY at equal PROF, rank residual.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.16** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.15 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 11% / 106% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.58 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.45 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / -0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.16 | -0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.16 | -0.23 |
| residual Sharpe after momentum and reversal | 0.11 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.15 | -0.15 |
| rank IC x 100 | 0.05 | 0.31 |
| IC t-stat | 0.58 | 2.34 |
| P&L t-stat, gross, unsmoothed | -0.45 | -0.67 |
| Sharpe, gross, best-net half-life | -0.16 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.42 |
| best-net half-life | 10 | 10 |
| style R² | 0.57 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.16 | **0.11** | -0.21 | -0.03 | 0.29 |
| unsmoothed (h0) | -0.16 | 0.11 | -0.21 | -0.03 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.07 | -0.26 | -0.03 | 0.08 | -0.27 | -0.48 | 0.12 | -0.34 | 0.01 | 0.43 | 0.32 | 0.38 | 0.00 | -0.41 | 0.57 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.16 | -0.92% | 0.39% | 3.1% |
| 2 | -0.48 | -0.16 | -0.85% | 0.31% | 2.4% |
| 5 | -0.46 | -0.17 | -0.83% | 0.28% | 2.3% |
| 10 | -0.46 | -0.16 | -0.81% | 0.27% | 2.1% |
| 20 | -0.47 | -0.18 | -0.83% | 0.26% | 2.1% |
| 40 | -0.49 | -0.20 | -0.85% | 0.25% | 2.0% |
| 60 | -0.49 | -0.20 | -0.84% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 | 0.06 | 0.06 | 0.07 | 0.07 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | -1.37 | -1.94 | -1.37 | -1.94 | -1.44 | -1.91 |
| 2013 | -0.33 | -3.20 | -3.80 | -3.20 | -3.80 | -3.26 | -3.75 |
| 2014 | 0.24 | 0.54 | 0.02 | 0.54 | 0.02 | 0.48 | 0.06 |
| 2015 | -0.07 | -0.09 | -0.47 | -0.09 | -0.47 | -0.03 | -0.34 |
| 2016 | 0.53 | 1.53 | 1.22 | 1.53 | 1.22 | 1.47 | 1.22 |
| 2017 | -0.31 | -1.38 | -1.79 | -1.38 | -1.79 | -1.40 | -1.73 |
| 2018 | 0.19 | 0.52 | 0.09 | 0.52 | 0.09 | 0.58 | 0.23 |
| 2019 | -0.11 | 0.18 | -0.24 | 0.18 | -0.24 | 0.31 | -0.03 |
| 2020 | -0.36 | -0.74 | -0.97 | -0.74 | -0.97 | -0.77 | -0.95 |
| 2021 | 0.57 | 1.11 | 0.73 | 1.11 | 0.73 | 1.05 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.16

- Top 1% of name-days: -30% of the gross P&L (11% of the absolute contributions); top 10 names: 106%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.25% against -0.28%).
- Against the market: long side 0.23% a year (Sharpe 0.22), short side -0.50% (Sharpe -0.38; positive = its names lagged the market); long share -82%. Raw: long 8.11%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -248% | 0.69% | 0.72 | 0.32 |
| mid | 229% | -0.63% | -0.61 | 0.33 |
| high | 119% | -0.33% | -0.40 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.065% | 23.5% | 2478 |
| DXCM@2005-04-14 | DXCM | -0.062% | 22.5% | 2479 |
| DPZ@2004-07-13 | DPZ | -0.055% | 19.8% | 2477 |
| HEES@2006-01-31 | HEES | 0.049% | -17.8% | 2307 |
| UBNT@2011-10-14 | UI | -0.043% | 15.6% | 2307 |
| AMBA@2012-10-10 | AMBA | 0.042% | -15.2% | 2078 |
| ENPH@2012-03-30 | ENPH | -0.041% | 14.7% | 989 |
| PODD@2007-05-15 | PODD | -0.040% | 14.5% | 2477 |
| REGN@2004-01-02 | REGN | -0.039% | 14.1% | 2516 |
| AMD@2004-01-02 | AMD | -0.039% | 14.0% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00064 | 281.1% | -0.1787% | 6.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00127 | 114.4% | -0.1453% | 5.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00095 | 146.0% | -0.1394% | 5.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1307% | -4.7% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00146 | 86.9% | 0.1264% | -4.6% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00158 | 75.0% | 0.1184% | -4.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00095 | 124.5% | 0.1184% | -4.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00134 | 87.0% | 0.1166% | -4.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00050 | 230.9% | -0.1157% | 4.2% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | 0.00172 | -64.9% | -0.1116% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.01 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **86,277**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
