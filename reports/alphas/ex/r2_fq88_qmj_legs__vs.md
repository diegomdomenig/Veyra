# r2_fq88_qmj_legs__vs

The total sized by inverse volatility.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -64% / 11% / 18% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 1.91 |
| IC t-stat (Newey-West, 10 lags) | 5.29 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 5.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.08 |
| residual Sharpe after momentum and reversal | 0.80 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.16 |
| rank IC x 100 | 0.60 | 0.95 |
| IC t-stat | 5.29 | 4.63 |
| P&L t-stat, gross, unsmoothed | 1.54 | 0.22 |
| Sharpe, gross, best-net half-life | 0.59 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | -0.08 |
| best-net half-life | 0 | 0 |
| style R² | 0.46 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.80** | -0.10 | -0.06 | 0.07 |
| unsmoothed (h0) | 0.59 | 0.80 | -0.10 | -0.06 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | -0.39 | 0.03 | 0.09 | -0.32 | -0.24 | 0.14 | -0.22 | 0.14 | 0.27 | 0.10 | 0.49 | -0.03 | -0.29 | 0.46 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.59 | 0.43% | 0.43% | 3.4% |
| 2 | 0.19 | 0.52 | 0.37% | 0.36% | 2.9% |
| 5 | 0.16 | 0.48 | 0.31% | 0.34% | 2.7% |
| 10 | 0.16 | 0.46 | 0.30% | 0.33% | 2.6% |
| 20 | 0.15 | 0.45 | 0.28% | 0.32% | 2.5% |
| 40 | 0.15 | 0.45 | 0.27% | 0.31% | 2.5% |
| 60 | 0.16 | 0.46 | 0.28% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.57 | 0.55 | 0.54 | 0.54 | 0.53 | 0.53 | 0.52 | 0.51 | 0.50 | 0.50 | 0.50 | 0.49 | 0.49 | 0.49 | 0.50 | 0.50 | 0.50 | 0.49 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | -1.69 | -2.22 | -1.69 | -2.22 | -1.69 | -2.22 |
| 2013 | 0.11 | -1.89 | -2.48 | -1.89 | -2.48 | -1.89 | -2.48 |
| 2014 | 0.86 | 0.70 | 0.20 | 0.70 | 0.20 | 0.70 | 0.20 |
| 2015 | 0.56 | 0.41 | -0.01 | 0.41 | -0.01 | 0.41 | -0.01 |
| 2016 | 0.91 | 2.79 | 2.42 | 2.79 | 2.42 | 2.79 | 2.42 |
| 2017 | 0.58 | -0.03 | -0.51 | -0.03 | -0.51 | -0.03 | -0.51 |
| 2018 | 1.12 | 2.52 | 2.11 | 2.52 | 2.11 | 2.52 | 2.11 |
| 2019 | -0.20 | -1.16 | -1.60 | -1.16 | -1.60 | -1.16 | -1.60 |
| 2020 | -0.21 | -0.42 | -0.66 | -0.42 | -0.66 | -0.42 | -0.66 |
| 2021 | 1.75 | 3.07 | 2.79 | 3.07 | 2.79 | 3.07 | 2.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: -64% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.22% against 1.11%).
- Against the market: long side 0.93% a year (Sharpe 0.54), short side 0.18% (Sharpe 0.11; positive = its names lagged the market); long share 83%. Raw: long 8.81%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | 1.08% | 1.18 | 0.29 |
| mid | -7% | -0.08% | -0.08 | 0.33 |
| high | 10% | 0.11% | 0.13 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.062% | -5.6% | 2478 |
| MED@2004-01-02 | MED | 0.060% | 5.4% | 2465 |
| EXPO@2004-01-02 | EXPO | 0.053% | 4.8% | 2357 |
| IDXX@2004-01-02 | IDXX | 0.053% | 4.8% | 2517 |
| TWP@2004-01-02 | TREX | 0.051% | 4.6% | 2471 |
| BSX@2004-01-02 | BSX | -0.048% | -4.3% | 2517 |
| RRR@2004-01-02 | CHE | 0.047% | 4.2% | 2517 |
| MANH@2004-01-02 | MANH | 0.045% | 4.0% | 2480 |
| DHR@2004-01-02 | DHR | -0.044% | -4.0% | 2517 |
| USNA@2004-01-02 | USNA | 0.044% | 4.0% | 2466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00083 | 171.6% | -0.1431% | -1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00049 | 281.1% | -0.1371% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00095 | 114.4% | -0.1087% | -1.0% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00192 | -50.5% | 0.0967% | 0.9% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00163 | 58.5% | 0.0954% | 0.9% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00115 | 80.4% | -0.0928% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00039 | 230.9% | -0.0911% | -0.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00137 | 66.2% | 0.0908% | 0.8% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00142 | 57.4% | 0.0815% | 0.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00165 | -48.4% | 0.0799% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 0.48 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **86,613**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
