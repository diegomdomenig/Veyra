# r2_ps6_rev_ex_jump__1530_vol

__1530 sized by volatility (scale='vol').

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.14 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.99 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.53 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 13.4% |
| cost-model cost a year | 3.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 0.99% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 0.79 |
| residual Sharpe after momentum and reversal | 0.81 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.82 |
| rank IC x 100 | 0.33 | 0.46 |
| IC t-stat | 2.24 | 2.46 |
| P&L t-stat, gross, unsmoothed | 2.99 | 2.39 |
| Sharpe, gross, best-net half-life | 0.72 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.08 |
| best-net half-life | 20 | 20 |
| style R² | 0.58 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **0.81** | 0.02 | 0.68 | 0.71 |
| unsmoothed (h0) | 1.11 | 0.81 | 0.02 | 0.68 | 0.71 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | 0.02 | -0.13 | 0.08 | 0.23 | -0.37 | -0.57 | -0.12 | -0.29 | 0.19 | 0.28 | 0.22 | 0.20 | -0.07 | 0.58 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.53 | 1.11 | -4.55% | 7.61% | 60.4% |
| 2 | -0.41 | 1.06 | -1.26% | 4.24% | 33.6% |
| 5 | -0.10 | 0.98 | -0.30% | 3.03% | 24.0% |
| 10 | 0.08 | 0.91 | 0.23% | 2.28% | 18.1% |
| 20 | 0.09 | 0.72 | 0.28% | 1.69% | 13.4% |
| 40 | -0.01 | 0.47 | -0.02% | 1.26% | 10.0% |
| 60 | -0.08 | 0.33 | -0.26% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.02 | 0.04 | 0.01 | -0.03 | -0.08 | -0.09 | -0.05 | -0.03 | 0.06 | 0.13 | 0.08 | 0.05 | 0.01 | -0.04 | -0.05 | -0.06 | -0.14 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 2.64 | -3.29 | 2.64 | -3.29 | 2.19 | 1.11 |
| 2013 | 0.71 | 4.29 | -2.70 | 4.29 | -2.70 | 1.63 | 0.25 |
| 2014 | 0.20 | 0.34 | -4.39 | 0.34 | -4.39 | -0.45 | -1.34 |
| 2015 | 0.61 | 1.84 | -2.29 | 1.84 | -2.29 | -0.74 | -1.48 |
| 2016 | 0.11 | 1.05 | -2.83 | 1.05 | -2.83 | 1.32 | 0.35 |
| 2017 | 0.72 | 1.69 | -3.30 | 1.69 | -3.30 | 1.43 | 0.32 |
| 2018 | 0.06 | 0.06 | -4.67 | 0.06 | -4.67 | -0.01 | -0.94 |
| 2019 | -0.41 | -0.66 | -4.83 | -0.66 | -4.83 | 2.16 | 1.24 |
| 2020 | 1.06 | 2.28 | 1.18 | 2.28 | 1.18 | 0.87 | 0.60 |
| 2021 | 0.02 | 0.10 | -2.13 | 0.10 | -2.13 | 0.86 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 3.32% against 3.31%).
- Against the market: long side 1.68% a year (Sharpe 1.05), short side 1.63% (Sharpe 0.79; positive = its names lagged the market); long share 51%. Raw: long 9.56%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.44% | 1.29 | 0.31 |
| mid | 30% | 0.98% | 0.79 | 0.33 |
| high | 27% | 0.89% | 0.72 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GCO@2004-01-02 | GCO | 0.028% | 0.8% | 2517 |
| SBNY@2004-03-23 | SBNY | 0.025% | 0.8% | 2517 |
| AMG@2004-01-02 | AMG | 0.023% | 0.7% | 2517 |
| CEY@2004-01-02 | FIS | 0.022% | 0.7% | 2517 |
| RS@2004-01-02 | RS | 0.022% | 0.7% | 2517 |
| UAUA@2006-02-02 | UAL | 0.021% | 0.6% | 2517 |
| HCI@2012-10-25 | HCI | -0.021% | -0.6% | 1721 |
| IMMU@2004-01-02 |  | -0.020% | -0.6% | 920 |
| LGF@2004-01-02 | LGF.A | -0.020% | -0.6% | 2496 |
| ASBC@2004-01-02 | ASB | 0.020% | 0.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00116 | 99.8% | -0.1156% | -0.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00124 | 92.6% | -0.1144% | -0.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00039 | 281.1% | -0.1109% | -0.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00045 | 230.9% | -0.1046% | -0.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00083 | 121.7% | -0.1012% | -0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00073 | 124.5% | 0.0913% | 0.3% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00111 | 71.5% | 0.0797% | 0.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00038 | 193.5% | 0.0728% | 0.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00071 | 95.1% | -0.0671% | -0.2% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00158 | 42.1% | -0.0666% | -0.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.23 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **8,654**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
