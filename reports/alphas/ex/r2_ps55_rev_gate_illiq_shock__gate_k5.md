# r2_ps55_rev_gate_illiq_shock__gate_k5

The gate term alone with k = 5.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.09 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 3.64 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 3.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.96 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -1.55 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 10.0% |
| cost-model cost a year | 3.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.89 |
| residual Sharpe after momentum and reversal | 1.09 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.86 |
| rank IC x 100 | 0.17 | 0.16 |
| IC t-stat | 3.64 | 3.21 |
| P&L t-stat, gross, unsmoothed | 3.22 | 3.01 |
| Sharpe, gross, best-net half-life | 0.63 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **1.09** | -0.00 | -0.05 | 0.03 |
| unsmoothed (h0) | 0.94 | 1.09 | -0.00 | -0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.12 | 0.17 | -0.04 | -0.01 | -0.04 | 0.41 | 0.12 | 0.07 | 0.19 | -0.14 | -0.15 | -0.15 | -0.13 | 0.08 | 0.24 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.96 | 0.94 | -8.64% | 9.41% | 74.7% |
| 2 | -4.06 | 0.74 | -4.72% | 5.33% | 42.3% |
| 5 | -2.72 | 0.56 | -3.26% | 3.68% | 29.2% |
| 10 | -1.87 | 0.47 | -2.37% | 2.71% | 21.5% |
| 20 | -1.11 | 0.50 | -1.54% | 1.98% | 15.7% |
| 40 | -0.50 | 0.60 | -0.78% | 1.48% | 11.7% |
| 60 | -0.26 | 0.63 | -0.45% | 1.27% | 10.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.12 | 0.12 | 0.02 | -0.03 | -0.03 | -0.07 | -0.07 | -0.08 | -0.08 | -0.05 | -0.00 | -0.01 | -0.02 | 0.03 | 0.05 | 0.07 | 0.07 | 0.08 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 1.22 | -8.75 | 1.22 | -8.75 | 0.23 | -0.60 |
| 2013 | 0.42 | 2.11 | -9.19 | 2.11 | -9.19 | 0.47 | -0.81 |
| 2014 | 0.07 | 0.15 | -10.39 | 0.15 | -10.39 | 1.39 | 0.65 |
| 2015 | -0.13 | -0.39 | -9.79 | -0.39 | -9.79 | 0.22 | -0.78 |
| 2016 | 0.36 | 1.24 | -7.64 | 1.24 | -7.64 | 1.20 | 0.12 |
| 2017 | 0.10 | 0.50 | -11.93 | 0.50 | -11.93 | 0.50 | -0.57 |
| 2018 | 0.19 | 1.98 | -7.84 | 1.98 | -7.84 | 2.05 | 1.06 |
| 2019 | 0.20 | 1.73 | -7.67 | 1.73 | -7.67 | -0.71 | -1.75 |
| 2020 | 0.08 | 0.61 | -5.52 | 0.61 | -5.52 | 0.07 | -0.65 |
| 2021 | 0.11 | 0.74 | -6.32 | 0.74 | -6.32 | 0.96 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 0.95% against 1.01%).
- Against the market: long side 0.67% a year (Sharpe 1.02), short side 0.34% (Sharpe 0.55; positive = its names lagged the market); long share 66%. Raw: long 8.55%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.30% | 0.44 | 0.34 |
| mid | 38% | 0.38% | 0.56 | 0.33 |
| high | 32% | 0.33% | 0.55 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | -0.032% | -3.1% | 2517 |
| AVII@2004-01-02 | SRPT | 0.028% | 2.7% | 2323 |
| SNTA@2007-02-06 | MDGL | 0.028% | 2.7% | 1319 |
| VVI@2004-01-02 | VVI | 0.027% | 2.6% | 2517 |
| OLG@2004-01-02 | BRS | -0.025% | -2.5% | 1742 |
| AVAN@2008-04-07 | CLDX | 0.025% | 2.5% | 921 |
| MGNX@2013-10-10 | MGNX | -0.025% | -2.4% | 1742 |
| NBR@2004-01-02 | NBR | 0.024% | 2.4% | 2078 |
| SGMS@2004-01-02 | SGMS | 0.024% | 2.4% | 2517 |
| SM@2004-01-02 | SM | -0.023% | -2.3% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00096 | 281.1% | 0.2695% | 2.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00079 | 199.7% | 0.1585% | 1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00051 | 295.4% | -0.1521% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1512% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1407% | -1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00110 | 124.5% | 0.1370% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1310% | 1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00091 | 140.1% | -0.1272% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00063 | 168.1% | 0.1058% | 1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00100 | 99.8% | -0.1001% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.14 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **56,674**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
