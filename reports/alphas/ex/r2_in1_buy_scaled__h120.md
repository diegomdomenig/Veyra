# r2_in1_buy_scaled__h120

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; size LB, decayed over 120 sessions (variant a).

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 339% / 13% / 63% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 2.13 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.25 | 0.43 |
| residual Sharpe after momentum and reversal | 0.49 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.45 |
| rank IC x 100 | 0.18 | -0.03 |
| IC t-stat | 2.13 | -0.40 |
| P&L t-stat, gross, unsmoothed | 0.71 | 1.28 |
| Sharpe, gross, best-net half-life | 0.19 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | 0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.42 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.25 | **0.49** | -0.17 | 0.02 | 0.31 |
| unsmoothed (h0) | 0.25 | 0.49 | -0.17 | 0.02 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.18 | -0.17 | -0.14 | 0.07 | -0.03 | -0.48 | -0.06 | -0.31 | -0.09 | 0.33 | 0.35 | 0.29 | 0.38 | -0.23 | 0.42 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.25 | -0.33% | 0.43% | 3.5% |
| 2 | -0.23 | 0.21 | -0.32% | 0.37% | 2.9% |
| 5 | -0.21 | 0.20 | -0.30% | 0.34% | 2.7% |
| 10 | -0.19 | 0.20 | -0.28% | 0.33% | 2.6% |
| 20 | -0.18 | 0.20 | -0.27% | 0.31% | 2.5% |
| 40 | -0.17 | 0.19 | -0.26% | 0.29% | 2.3% |
| 60 | -0.19 | 0.16 | -0.29% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.16 | 0.15 | 0.16 | 0.17 | 0.18 | 0.17 | 0.16 | 0.15 | 0.16 | 0.16 | 0.16 | 0.16 | 0.17 | 0.16 | 0.15 | 0.15 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.30 | -0.36 | 0.30 | -0.36 | 0.13 | -0.36 |
| 2013 | 0.44 | 2.08 | 1.42 | 2.08 | 1.42 | 2.65 | 2.11 |
| 2014 | 0.02 | -1.56 | -2.14 | -1.56 | -2.14 | -0.35 | -0.83 |
| 2015 | -0.12 | -0.31 | -0.76 | -0.31 | -0.76 | -0.85 | -1.19 |
| 2016 | -0.11 | 1.68 | 1.14 | 1.68 | 1.14 | 1.88 | 1.49 |
| 2017 | 0.63 | 1.01 | 0.42 | 1.01 | 0.42 | 0.70 | 0.25 |
| 2018 | 0.05 | -0.40 | -0.95 | -0.40 | -0.95 | -0.38 | -0.78 |
| 2019 | 0.80 | 1.61 | 1.22 | 1.61 | 1.22 | 1.41 | 1.13 |
| 2020 | 0.11 | -1.02 | -1.39 | -1.02 | -1.39 | -1.21 | -1.48 |
| 2021 | -0.22 | 0.11 | -0.35 | 0.11 | -0.35 | -0.35 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.25

- Top 1% of name-days: 339% of the gross P&L (13% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.46% against 0.35%).
- Against the market: long side 0.37% a year (Sharpe 0.23), short side -0.04% (Sharpe -0.05; positive = its names lagged the market); long share 113%. Raw: long 8.26%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 0.33% | 0.39 | 0.36 |
| mid | 64% | 0.22% | 0.29 | 0.33 |
| high | -56% | -0.20% | -0.31 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.053% | 15.1% | 1762 |
| AVII@2004-01-02 | SRPT | 0.040% | 11.3% | 2328 |
| UPWK@2018-10-03 | UPWK | 0.036% | 10.4% | 568 |
| BLNK@2018-02-14 | BLNK | 0.036% | 10.2% | 336 |
| GME@2004-01-02 | GME | -0.036% | -10.2% | 2285 |
| CWEI@2004-01-02 |  | 0.033% | 9.4% | 1340 |
| TDW@2004-01-02 | TDW | -0.033% | -9.4% | 1465 |
| ENPH@2012-03-30 | ENPH | 0.031% | 8.8% | 989 |
| BZH@2004-01-02 | BZH | 0.031% | 8.7% | 2307 |
| ACXM@2004-01-02 | RAMP | 0.030% | 8.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00125 | 193.5% | 0.2420% | 6.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00114 | 199.7% | 0.2275% | 6.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00165 | 95.1% | 0.1567% | 4.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1514% | 4.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00134 | 112.2% | 0.1506% | 4.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1504% | -4.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00145 | 96.0% | 0.1391% | 4.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00156 | 87.7% | 0.1370% | 3.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00112 | 119.6% | 0.1341% | 3.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00129 | 98.0% | 0.1262% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.21 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **13,288**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
