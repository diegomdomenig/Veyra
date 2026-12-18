# r2_fq29_cash_backing_3y__ctrl_sfcf

Control: free cash flow over 12 quarters / average assets, annualised (the cash half of the main score).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -41% / 12% / 15% |
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 1.92 |
| IC t-stat (Newey-West, 10 lags) | 5.59 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 5.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.90% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.19 |
| residual Sharpe after momentum and reversal | 0.83 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.33 |
| rank IC x 100 | 0.64 | 0.97 |
| IC t-stat | 5.59 | 5.01 |
| P&L t-stat, gross, unsmoothed | 1.74 | 0.54 |
| Sharpe, gross, best-net half-life | 0.63 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.07 |
| best-net half-life | 0 | 0 |
| style R² | 0.51 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.83** | -0.16 | -0.04 | 0.09 |
| unsmoothed (h0) | 0.63 | 0.83 | -0.16 | -0.04 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | -0.49 | 0.09 | 0.05 | -0.25 | -0.31 | 0.08 | -0.28 | 0.17 | 0.26 | 0.17 | 0.58 | 0.21 | -0.32 | 0.51 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.38 | 0.63 | 0.92% | 0.35% | 2.7% |
| 2 | 0.35 | 0.58 | 0.86% | 0.29% | 2.3% |
| 5 | 0.33 | 0.55 | 0.80% | 0.28% | 2.2% |
| 10 | 0.32 | 0.54 | 0.76% | 0.27% | 2.2% |
| 20 | 0.31 | 0.53 | 0.74% | 0.27% | 2.1% |
| 40 | 0.31 | 0.53 | 0.70% | 0.27% | 2.1% |
| 60 | 0.30 | 0.53 | 0.68% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.63 | 0.61 | 0.61 | 0.60 | 0.61 | 0.61 | 0.61 | 0.60 | 0.59 | 0.59 | 0.59 | 0.59 | 0.59 | 0.59 | 0.59 | 0.59 | 0.60 | 0.59 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | -0.31 | -0.68 | -0.31 | -0.68 | -0.31 | -0.68 |
| 2013 | 0.18 | -0.70 | -1.09 | -0.70 | -1.09 | -0.70 | -1.09 |
| 2014 | 0.67 | -0.19 | -0.50 | -0.19 | -0.50 | -0.19 | -0.50 |
| 2015 | 0.62 | 1.36 | 1.08 | 1.36 | 1.08 | 1.36 | 1.08 |
| 2016 | 0.90 | 2.97 | 2.68 | 2.97 | 2.68 | 2.97 | 2.68 |
| 2017 | 0.82 | -0.28 | -0.57 | -0.28 | -0.57 | -0.28 | -0.57 |
| 2018 | 0.96 | 1.49 | 1.20 | 1.49 | 1.20 | 1.49 | 1.20 |
| 2019 | 0.20 | -0.68 | -0.96 | -0.68 | -0.96 | -0.68 | -0.96 |
| 2020 | -0.26 | -0.99 | -1.19 | -0.99 | -1.19 | -0.99 | -1.19 |
| 2021 | 1.81 | 2.82 | 2.65 | 2.82 | 2.65 | 2.82 | 2.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: -41% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.80% against 1.52%).
- Against the market: long side 0.59% a year (Sharpe 0.42), short side 0.90% (Sharpe 0.43; positive = its names lagged the market); long share 39%. Raw: long 8.46%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 1.17% | 1.07 | 0.31 |
| mid | -9% | -0.13% | -0.11 | 0.34 |
| high | 32% | 0.48% | 0.50 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.082% | 5.4% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.082% | -5.4% | 2426 |
| MED@2004-01-02 | MED | 0.062% | 4.1% | 2426 |
| STMP@2004-01-02 |  | 0.062% | 4.1% | 2385 |
| UBNT@2011-10-14 | UI | 0.060% | 4.0% | 2307 |
| AVII@2004-01-02 | SRPT | -0.055% | -3.6% | 2328 |
| DXCM@2005-04-14 | DXCM | -0.054% | -3.6% | 2432 |
| ALGN@2004-01-02 | ALGN | 0.054% | 3.5% | 2517 |
| TWP@2004-01-02 | TREX | 0.050% | 3.3% | 2429 |
| USNA@2004-01-02 | USNA | 0.048% | 3.2% | 2426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00097 | 281.1% | -0.2716% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00139 | 168.1% | -0.2343% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00110 | 199.7% | -0.2206% | -1.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00184 | 108.3% | 0.1991% | 1.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00189 | 97.6% | -0.1844% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00097 | 171.6% | -0.1667% | -1.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00179 | 87.7% | 0.1571% | 1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1529% | -1.0% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00200 | 75.0% | 0.1498% | 1.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00184 | 77.5% | -0.1430% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 0.37 | 0.72 |

## Trials

Trials in this window, every evaluation counted: **37,550**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
