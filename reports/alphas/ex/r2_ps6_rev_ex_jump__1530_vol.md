# r2_ps6_rev_ex_jump__1530_vol

__1530 sized by volatility (scale='vol').

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.15 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.04 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.50 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 13.4% |
| cost-model cost a year | 3.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 1.00% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 0.80 |
| residual Sharpe after momentum and reversal | 0.87 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.83 |
| rank IC x 100 | 0.34 | 0.48 |
| IC t-stat | 2.32 | 2.56 |
| P&L t-stat, gross, unsmoothed | 3.04 | 2.45 |
| Sharpe, gross, best-net half-life | 0.72 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.08 |
| best-net half-life | 20 | 20 |
| style R² | 0.58 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **0.87** | 0.02 | 0.68 | 0.71 |
| unsmoothed (h0) | 1.11 | 0.87 | 0.02 | 0.68 | 0.71 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | 0.02 | -0.13 | 0.07 | 0.21 | -0.39 | -0.57 | -0.14 | -0.27 | 0.17 | 0.28 | 0.21 | 0.08 | -0.09 | 0.58 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.50 | 1.11 | -4.52% | 7.62% | 60.5% |
| 2 | -0.41 | 1.06 | -1.24% | 4.24% | 33.6% |
| 5 | -0.10 | 0.97 | -0.31% | 3.03% | 24.1% |
| 10 | 0.07 | 0.90 | 0.21% | 2.28% | 18.1% |
| 20 | 0.09 | 0.72 | 0.28% | 1.69% | 13.4% |
| 40 | -0.01 | 0.46 | -0.03% | 1.26% | 10.0% |
| 60 | -0.09 | 0.31 | -0.30% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.03 | 0.05 | 0.02 | -0.03 | -0.09 | -0.09 | -0.07 | -0.04 | 0.05 | 0.11 | 0.08 | 0.05 | 0.00 | -0.05 | -0.06 | -0.06 | -0.15 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 2.83 | -3.15 | 2.83 | -3.15 | 1.97 | 0.91 |
| 2013 | 0.72 | 4.26 | -2.79 | 4.26 | -2.79 | 1.69 | 0.31 |
| 2014 | 0.23 | 0.42 | -4.32 | 0.42 | -4.32 | -0.49 | -1.39 |
| 2015 | 0.60 | 1.81 | -2.31 | 1.81 | -2.31 | -0.66 | -1.41 |
| 2016 | 0.18 | 1.25 | -2.63 | 1.25 | -2.63 | 1.32 | 0.35 |
| 2017 | 0.75 | 1.67 | -3.30 | 1.67 | -3.30 | 1.40 | 0.30 |
| 2018 | 0.07 | 0.12 | -4.58 | 0.12 | -4.58 | -0.14 | -1.06 |
| 2019 | -0.42 | -0.73 | -4.93 | -0.73 | -4.93 | 2.16 | 1.25 |
| 2020 | 1.03 | 2.21 | 1.12 | 2.21 | 1.12 | 0.87 | 0.60 |
| 2021 | 0.04 | 0.12 | -2.08 | 0.12 | -2.08 | 0.97 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 43% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 3.36% against 3.34%).
- Against the market: long side 1.67% a year (Sharpe 1.04), short side 1.68% (Sharpe 0.80; positive = its names lagged the market); long share 50%. Raw: long 9.52%, short -6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.55% | 1.34 | 0.32 |
| mid | 29% | 0.96% | 0.80 | 0.33 |
| high | 25% | 0.83% | 0.68 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SBNY@2004-03-23 | SBNY | 0.025% | 0.8% | 2517 |
| GCO@2004-01-02 | GCO | 0.024% | 0.7% | 2517 |
| AMG@2004-01-02 | AMG | 0.023% | 0.7% | 2517 |
| RS@2004-01-02 | RS | 0.022% | 0.7% | 2517 |
| CEY@2004-01-02 | FIS | 0.022% | 0.7% | 2517 |
| IMMU@2004-01-02 |  | -0.020% | -0.6% | 920 |
| UAUA@2006-02-02 | UAL | 0.020% | 0.6% | 2517 |
| TOWN@2007-10-09 | TOWN | 0.020% | 0.6% | 1258 |
| FLT@2010-12-15 | FLT | 0.020% | 0.6% | 2476 |
| HCI@2012-10-25 | HCI | -0.020% | -0.6% | 1782 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00041 | 281.1% | -0.1145% | -0.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00114 | 99.8% | -0.1140% | -0.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00116 | 92.6% | -0.1072% | -0.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00044 | 230.9% | -0.1024% | -0.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00081 | 121.7% | -0.0982% | -0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00072 | 124.5% | 0.0894% | 0.3% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00109 | 71.5% | 0.0776% | 0.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00037 | 193.5% | 0.0720% | 0.2% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00159 | 42.1% | -0.0668% | -0.2% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00073 | 89.7% | -0.0659% | -0.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.22 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **2,550**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
