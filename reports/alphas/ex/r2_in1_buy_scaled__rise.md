# r2_in1_buy_scaled__rise

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases after a rise (log return over the 21 sessions before the known session >= 0; the mirror of __dip); size LB, decayed over 40 sessions.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.35 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.36 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 796% / 30% / 3% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.86 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0027 / -0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / -0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.62 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.23 | 0.55 |
| residual Sharpe after momentum and reversal | 0.35 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.71 |
| rank IC x 100 | -0.13 | -0.02 |
| IC t-stat | -0.86 | -0.17 |
| P&L t-stat, gross, unsmoothed | 0.65 | 1.63 |
| Sharpe, gross, best-net half-life | 0.20 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | 0.25 |
| best-net half-life | 40 | 40 |
| style R² | 0.07 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.26 | **0.35** | -0.04 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.23 | 0.34 | -0.04 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.07 | -0.08 | -0.09 | 0.07 | -0.03 | -0.07 | -0.03 | -0.12 | -0.01 | 0.13 | 0.12 | 0.10 | 0.17 | -0.07 | 0.07 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.23 | -0.90% | 1.14% | 9.0% |
| 2 | -0.27 | 0.24 | -0.57% | 0.81% | 6.5% |
| 5 | -0.20 | 0.26 | -0.39% | 0.67% | 5.3% |
| 10 | -0.20 | 0.24 | -0.36% | 0.55% | 4.4% |
| 20 | -0.21 | 0.19 | -0.36% | 0.45% | 3.5% |
| 40 | -0.18 | 0.20 | -0.29% | 0.36% | 2.9% |
| 60 | -0.19 | 0.17 | -0.30% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.11 | -0.10 | -0.08 | -0.06 | -0.09 | -0.12 | -0.17 | -0.18 | -0.21 | -0.15 | -0.14 | -0.14 | -0.11 | -0.14 | -0.15 | -0.21 | -0.22 | -0.25 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.04 | 0.38 | -0.07 | 0.20 | -0.47 | 0.60 | 0.31 |
| 2013 | 0.23 | 1.75 | 1.22 | 1.67 | 0.94 | 1.51 | 1.10 |
| 2014 | -0.08 | -2.45 | -3.01 | -2.87 | -3.65 | -1.36 | -1.79 |
| 2015 | -0.65 | 0.85 | 0.36 | -0.34 | -1.03 | 1.36 | 0.90 |
| 2016 | -0.35 | 1.74 | 1.24 | 1.79 | 1.12 | 0.52 | 0.08 |
| 2017 | 0.55 | -0.37 | -0.87 | -0.34 | -1.04 | -0.43 | -0.85 |
| 2018 | 0.18 | 0.88 | 0.40 | 1.00 | 0.28 | 0.52 | 0.13 |
| 2019 | 0.52 | 0.17 | -0.32 | 0.43 | -0.23 | 1.31 | 0.95 |
| 2020 | 0.03 | -0.46 | -0.82 | -0.38 | -0.86 | -0.93 | -1.27 |
| 2021 | -0.69 | 0.39 | -0.05 | 1.25 | 0.61 | -0.71 | -1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.26

- Top 1% of name-days: 796% of the gross P&L (30% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.69% against 0.52%).
- Against the market: long side 1.11% a year (Sharpe 0.46), short side -0.60% (Sharpe -0.43; positive = its names lagged the market); long share 217%. Raw: long 8.98%, short -8.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.09% | -0.06 | 0.33 |
| mid | 141% | 0.74% | 0.51 | 0.32 |
| high | -24% | -0.13% | -0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REXX@2007-07-25 | REXX | -0.118% | -22.6% | 839 |
| MDCO@2004-01-02 |  | 0.107% | 20.4% | 2034 |
| EQT@2004-01-02 | EQT | 0.094% | 17.9% | 2517 |
| NGM@2019-04-04 | NGM | 0.083% | 15.8% | 442 |
| CIT@2009-12-10 | CIT | -0.076% | -14.6% | 2517 |
| MDP@2004-01-02 |  | -0.073% | -13.9% | 2517 |
| AAWW@2006-05-31 | AAWW | 0.072% | 13.7% | 2517 |
| INSY@2013-05-02 | INSY | -0.069% | -13.2% | 1176 |
| CLF@2004-01-02 | CLF | -0.069% | -13.2% | 2223 |
| WGO@2004-01-02 | WGO | 0.066% | 12.6% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00483 | 199.7% | 0.9642% | 18.4% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00985 | 59.1% | 0.5824% | 11.1% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00899 | -64.0% | -0.5757% | -11.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00573 | -81.2% | -0.4654% | -8.9% | yes |
| 2020-03-16 | PFGC@2015-10-01 | PFGC | 0.00980 | -42.6% | -0.4170% | -8.0% |  |
| 2021-10-28 | LC@2014-12-11 | LC | 0.01195 | 33.0% | 0.3951% | 7.6% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00687 | 55.7% | 0.3827% | 7.3% |  |
| 2020-02-26 | CVM@2004-01-02 | CVM | 0.01118 | -33.8% | -0.3774% | -7.2% |  |
| 2020-03-24 | SAVE@2011-05-26 | SAVE | 0.00935 | 37.6% | 0.3519% | 6.7% |  |
| 2020-04-06 | PATK@2004-01-02 | PATK | 0.01030 | 30.9% | 0.3183% | 6.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: 914% of the gross P&L (33% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.64% against 0.49%).
- Against the market: long side 0.91% a year (Sharpe 0.35), short side -0.44% (Sharpe -0.30; positive = its names lagged the market); long share 194%. Raw: long 8.80%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.05% | 0.03 | 0.33 |
| mid | 69% | 0.34% | 0.21 | 0.32 |
| high | 22% | 0.11% | 0.09 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EQT@2004-01-02 | EQT | 0.137% | 28.1% | 2517 |
| REXX@2007-07-25 | REXX | -0.119% | -24.3% | 839 |
| X@2004-01-02 | X | -0.096% | -19.7% | 2517 |
| MDP@2004-01-02 |  | -0.094% | -19.2% | 2517 |
| MDCO@2004-01-02 |  | 0.093% | 19.1% | 2034 |
| VRX@2004-01-02 | BHC | 0.085% | 17.5% | 2517 |
| AXK@2004-01-02 | AXDX | 0.084% | 17.3% | 1302 |
| SAVE@2011-05-26 | SAVE | -0.083% | -17.1% | 2412 |
| MELI@2007-08-10 | MELI | 0.082% | 16.7% | 2517 |
| AKS@2004-01-02 | AKS | -0.079% | -16.3% | 881 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00490 | 199.7% | 0.9782% | 20.1% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.01070 | 55.7% | 0.5957% | 12.2% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00948 | 59.1% | 0.5601% | 11.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00587 | -81.2% | -0.4765% | -9.8% | yes |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00729 | -64.0% | -0.4667% | -9.6% |  |
| 2021-10-28 | LC@2014-12-11 | LC | 0.01388 | 33.0% | 0.4587% | 9.4% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.01313 | -34.4% | -0.4519% | -9.3% |  |
| 2020-03-13 | AVYA@2018-01-17 | AVYA | 0.01061 | 39.2% | 0.4159% | 8.5% |  |
| 2020-03-16 | PFGC@2015-10-01 | PFGC | 0.00975 | -42.6% | -0.4150% | -8.5% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.01042 | 37.3% | 0.3890% | 8.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.03 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **14,184**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
