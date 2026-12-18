# r2_ps14_liq_matched_horizon_rev__kstar

-Z_k with a per-stock lookback k = round(2 * 5**slow), 2 for the fastest names to 10 for the slowest, to t-1.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.21 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 12% / -6% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.56 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.92 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 13.7% |
| cost-model cost a year | 4.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.76% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.62 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.77 | 0.62 |
| residual Sharpe after momentum and reversal | 0.21 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.65 |
| rank IC x 100 | 0.08 | 0.18 |
| IC t-stat | 0.56 | 0.99 |
| P&L t-stat, gross, unsmoothed | 1.92 | 1.72 |
| Sharpe, gross, best-net half-life | 0.56 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.03 |
| best-net half-life | 20 | 20 |
| style R² | 0.61 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.78 | **0.21** | -0.05 | 0.82 | 0.87 |
| unsmoothed (h0) | 0.77 | 0.13 | -0.01 | 0.80 | 0.84 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.36 | -0.00 | -0.11 | 0.07 | 0.24 | -0.46 | -0.49 | -0.15 | -0.32 | 0.23 | 0.32 | 0.24 | 0.24 | -0.10 | 0.61 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.79 | 0.77 | -5.82% | 8.06% | 64.0% |
| 2 | -0.63 | 0.78 | -2.09% | 4.42% | 35.1% |
| 5 | -0.23 | 0.78 | -0.76% | 3.11% | 24.7% |
| 10 | -0.00 | 0.75 | -0.01% | 2.33% | 18.5% |
| 20 | 0.02 | 0.56 | 0.07% | 1.73% | 13.7% |
| 40 | -0.10 | 0.30 | -0.37% | 1.30% | 10.3% |
| 60 | -0.18 | 0.15 | -0.76% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.04 | -0.02 | -0.14 | -0.05 | -0.01 | -0.05 | -0.05 | -0.00 | 0.11 | 0.15 | 0.07 | -0.07 | -0.09 | -0.03 | -0.02 | -0.01 | 0.01 | -0.03 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.20 | -1.72 | 2.44 | -3.12 | 1.87 | 1.07 |
| 2013 | 0.19 | 1.67 | -1.80 | 1.82 | -4.53 | 0.26 | -0.77 |
| 2014 | -0.22 | -0.07 | -2.16 | -0.84 | -4.89 | -0.53 | -1.22 |
| 2015 | 0.08 | 0.02 | -1.93 | 0.48 | -3.27 | -1.16 | -1.72 |
| 2016 | -0.39 | -0.39 | -2.52 | -0.23 | -4.20 | 1.30 | 0.51 |
| 2017 | 0.28 | 1.24 | -1.29 | 0.66 | -4.09 | 0.64 | -0.19 |
| 2018 | 0.32 | 1.33 | -1.16 | 1.54 | -2.86 | -0.11 | -0.86 |
| 2019 | -0.57 | 0.27 | -1.79 | -0.54 | -4.37 | 2.25 | 1.48 |
| 2020 | 0.81 | 1.76 | 1.15 | 2.14 | 1.05 | 0.81 | 0.55 |
| 2021 | -0.05 | 0.85 | -0.32 | 0.10 | -2.01 | 1.05 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.78

- Top 1% of name-days: 72% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.63% against 2.58%).
- Against the market: long side 1.39% a year (Sharpe 0.82), short side 1.19% (Sharpe 0.67; positive = its names lagged the market); long share 54%. Raw: long 9.27%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.34% | 0.29 | 0.35 |
| mid | 44% | 1.13% | 0.87 | 0.33 |
| high | 43% | 1.10% | 0.77 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.035% | -1.4% | 2285 |
| AMC@2013-12-18 | AMC | -0.026% | -1.0% | 1491 |
| PLNT@2015-08-06 | PLNT | 0.026% | 1.0% | 1342 |
| AVII@2004-01-02 | SRPT | -0.026% | -1.0% | 2328 |
| INSM@2004-01-02 | INSM | 0.025% | 1.0% | 2055 |
| UNFI@2004-01-02 | UNFI | -0.023% | -0.9% | 2517 |
| CWEI@2004-01-02 |  | -0.023% | -0.9% | 1340 |
| WOR@2004-01-02 | WOR | -0.023% | -0.9% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.022% | -0.9% | 2014 |
| IPOA@2017-09-29 | SPCE | -0.022% | -0.9% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2320% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00083 | 199.7% | -0.1668% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1548% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00101 | 140.1% | 0.1412% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00080 | 171.6% | 0.1366% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1342% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00128 | 95.2% | -0.1219% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 130.4% | 0.1080% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00036 | 295.4% | 0.1077% | 0.4% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00142 | 71.6% | -0.1019% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: 44% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.55% against 2.49%).
- Against the market: long side 1.29% a year (Sharpe 0.74), short side 1.20% (Sharpe 0.75; positive = its names lagged the market); long share 52%. Raw: long 9.17%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.53% | 0.46 | 0.34 |
| mid | 45% | 1.12% | 0.84 | 0.34 |
| high | 33% | 0.83% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.073% | -2.9% | 2285 |
| AVII@2004-01-02 | SRPT | -0.039% | -1.6% | 2327 |
| SLCA@2012-02-01 | SLCA | 0.030% | 1.2% | 1740 |
| OSTK@2004-01-02 | OSTK | -0.029% | -1.1% | 2180 |
| AMC@2013-12-18 | AMC | -0.027% | -1.1% | 1491 |
| LCI@2004-01-02 | LCI | 0.027% | 1.1% | 1639 |
| HOLI@2008-08-01 | HOLI | 0.026% | 1.1% | 2390 |
| XONE@2013-02-07 |  | -0.026% | -1.0% | 1185 |
| CAKE@2004-01-02 | CAKE | 0.025% | 1.0% | 2517 |
| SPPI@2004-01-02 | SPPI | 0.025% | 1.0% | 1592 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00070 | 281.1% | -0.1963% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00060 | 295.4% | 0.1761% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00097 | 171.6% | 0.1662% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00121 | 134.8% | -0.1638% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1479% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00075 | 193.5% | 0.1451% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00148 | 95.2% | -0.1407% | -0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00067 | 199.7% | -0.1345% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 130.4% | 0.1098% | 0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00105 | 103.9% | -0.1091% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.10 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **5,392**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
