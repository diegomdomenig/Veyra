# r2_fc63_asset_growth_by_funding__cgap

-max(capex_ttm - cfo_ttm, 0) / AX[4] (capex beyond internal funds), every name with cfo_ttm; state of the latest 10-Q; other names neutral; no position with fewer than 30 live names (FC63 e).

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -244% / 15% / -47% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | -0.0063 / -2.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / 0.91% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.21 |
| residual Sharpe after momentum and reversal | 0.59 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.34 |
| rank IC x 100 | 0.26 | 0.58 |
| IC t-stat | 2.30 | 4.49 |
| P&L t-stat, gross, unsmoothed | 1.42 | 0.61 |
| Sharpe, gross, best-net half-life | 0.47 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.08 |
| best-net half-life | 0 | 0 |
| style R² | 0.59 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.59** | -0.17 | -0.00 | 0.07 |
| unsmoothed (h0) | 0.47 | 0.59 | -0.17 | -0.00 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.06 | -0.49 | 0.04 | 0.05 | -0.29 | -0.27 | -0.00 | -0.31 | 0.19 | 0.26 | 0.28 | 0.65 | 0.33 | -0.28 | 0.59 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 0.47 | 0.70% | 0.44% | 3.5% |
| 2 | 0.17 | 0.38 | 0.51% | 0.37% | 3.0% |
| 5 | 0.14 | 0.34 | 0.41% | 0.35% | 2.8% |
| 10 | 0.11 | 0.31 | 0.31% | 0.34% | 2.7% |
| 20 | 0.08 | 0.28 | 0.24% | 0.34% | 2.7% |
| 40 | 0.09 | 0.29 | 0.28% | 0.32% | 2.6% |
| 60 | 0.08 | 0.27 | 0.24% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.23 | 0.21 | 0.20 | 0.20 | 0.20 | 0.21 | 0.20 | 0.19 | 0.18 | 0.18 | 0.17 | 0.15 | 0.15 | 0.15 | 0.15 | 0.14 | 0.14 | 0.13 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 1.23 | 0.75 | 1.23 | 0.75 | 1.23 | 0.75 |
| 2013 | -0.15 | 0.90 | 0.51 | 0.90 | 0.51 | 0.90 | 0.51 |
| 2014 | 0.30 | 0.10 | -0.20 | 0.10 | -0.20 | 0.10 | -0.20 |
| 2015 | 0.12 | 1.51 | 1.25 | 1.51 | 1.25 | 1.51 | 1.25 |
| 2016 | 1.11 | 2.03 | 1.80 | 2.03 | 1.80 | 2.03 | 1.80 |
| 2017 | 0.25 | -0.58 | -0.84 | -0.58 | -0.84 | -0.58 | -0.84 |
| 2018 | 0.46 | 1.01 | 0.72 | 1.01 | 0.72 | 1.01 | 0.72 |
| 2019 | 0.04 | -0.92 | -1.18 | -0.92 | -1.18 | -0.92 | -1.18 |
| 2020 | -0.48 | -1.54 | -1.70 | -1.54 | -1.70 | -1.54 | -1.70 |
| 2021 | 1.04 | 2.35 | 2.18 | 2.35 | 2.18 | 2.35 | 2.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: -244% of the gross P&L (15% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.73% against 1.39%).
- Against the market: long side 0.46% a year (Sharpe 0.34), short side 0.91% (Sharpe 0.31; positive = its names lagged the market); long share 33%. Raw: long 8.33%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 99% | 1.38% | 0.90 | 0.37 |
| mid | -1% | -0.01% | -0.01 | 0.35 |
| high | 2% | 0.02% | 0.02 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.092% | -6.6% | 2517 |
| AVII@2004-01-02 | SRPT | -0.088% | -6.3% | 2328 |
| EXAS@2004-01-02 | EXAS | -0.078% | -5.6% | 2412 |
| PODD@2007-05-15 | PODD | -0.064% | -4.6% | 2414 |
| W@2014-10-02 | W | -0.062% | -4.5% | 1543 |
| STRP@2013-08-01 |  | -0.062% | -4.4% | 565 |
| NKTR@2004-01-02 | NKTR | -0.057% | -4.1% | 2476 |
| TSLA@2010-06-29 | TSLA | -0.053% | -3.8% | 2420 |
| RUN@2015-08-05 | RUN | -0.053% | -3.8% | 1300 |
| NBIX@2004-01-02 | NBIX | -0.052% | -3.7% | 2392 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00162 | 281.1% | -0.4568% | -3.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00213 | 168.1% | -0.3583% | -2.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00099 | 295.4% | -0.2923% | -2.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00146 | 199.7% | -0.2908% | -2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00163 | 151.2% | -0.2467% | -1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00138 | 170.8% | -0.2349% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 230.9% | -0.2218% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00129 | 171.6% | -0.2211% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00109 | 193.5% | -0.2105% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00186 | 112.4% | -0.2096% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.18 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **87,565**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
