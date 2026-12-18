# r2_ma4_credit_leads_equity__onrev_ctrl

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: control: minus the stock's industry-relative overnight return of t (the overnight reversal that the open form's orthogonalisation can pick up).

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -101% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 4.03 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 4.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.89 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.18 |
| Sharpe, net, traded one session later | -0.86 |
| Sharpe, net of the cost model ($100M) | -2.12 |
| annual return, net of 5 bps | -2.88% |
| daily turnover | 13.4% |
| cost-model cost a year | 5.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.35% / -0.57% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.09 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.32 | 0.03 |
| residual Sharpe after momentum and reversal | 0.31 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.16 |
| rank IC x 100 | 0.41 | 0.44 |
| IC t-stat | 4.03 | 2.84 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.10 |
| Sharpe, gross, best-net half-life | -0.29 | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.89 | -0.75 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.31** | -0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.32 | 0.31 | -0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.14 | -0.15 | -0.01 | 0.03 | -0.05 | -0.66 | -0.11 | -0.33 | -0.21 | 0.30 | 0.33 | 0.25 | 0.25 | -0.28 | 0.54 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.18 | 0.32 | -16.23% | 16.70% | 132.5% |
| 2 | -4.01 | 0.11 | -9.42% | 9.42% | 74.8% |
| 5 | -2.74 | -0.12 | -6.67% | 6.13% | 48.6% |
| 10 | -1.92 | -0.18 | -4.98% | 4.27% | 33.9% |
| 20 | -1.33 | -0.21 | -3.78% | 2.94% | 23.3% |
| 40 | -1.01 | -0.27 | -3.12% | 2.05% | 16.2% |
| 60 | -0.89 | -0.29 | -2.88% | 1.69% | 13.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.08 | 0.01 | 0.10 | -0.16 | -0.13 | -0.20 | -0.07 | -0.09 | 0.01 | -0.16 | -0.11 | 0.14 | 0.06 | -0.30 | -0.13 | -0.16 | 0.03 | -0.00 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -1.21 | -13.30 | -1.21 | -13.30 | -0.05 | -0.72 |
| 2013 | 0.22 | -1.15 | -15.79 | -1.15 | -15.79 | -0.15 | -1.30 |
| 2014 | 0.71 | 0.26 | -11.54 | 0.26 | -11.54 | 0.90 | -0.01 |
| 2015 | 0.85 | 0.70 | -8.33 | 0.70 | -8.33 | -1.18 | -1.70 |
| 2016 | 0.55 | 0.88 | -7.29 | 0.88 | -7.29 | 0.98 | 0.24 |
| 2017 | 0.69 | 1.68 | -8.79 | 1.68 | -8.79 | -0.24 | -1.05 |
| 2018 | 0.20 | 0.20 | -9.74 | 0.20 | -9.74 | 1.53 | 0.55 |
| 2019 | 0.17 | 0.41 | -8.91 | 0.41 | -8.91 | 1.47 | 0.53 |
| 2020 | 0.74 | 0.46 | -3.43 | 0.46 | -3.43 | -1.28 | -1.63 |
| 2021 | 0.14 | 0.25 | -5.25 | 0.25 | -5.25 | -1.76 | -2.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: -101% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.94% against 0.72%).
- Against the market: long side 0.50% a year (Sharpe 0.36), short side 0.22% (Sharpe 0.15; positive = its names lagged the market); long share 69%. Raw: long 8.38%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.05% | 0.05 | 0.34 |
| mid | 46% | 0.33% | 0.28 | 0.33 |
| high | 46% | 0.33% | 0.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.047% | -6.5% | 2244 |
| NVAX@2004-01-02 | NVAX | 0.046% | 6.4% | 985 |
| PCG@2004-01-02 | PCG | -0.040% | -5.5% | 2517 |
| IMMU@2004-01-02 |  | 0.039% | 5.4% | 921 |
| DLPH@2017-12-05 |  | -0.039% | -5.4% | 462 |
| OMER@2009-10-08 | OMER | -0.039% | -5.4% | 1742 |
| CODX@2017-07-12 | CODX | 0.039% | 5.4% | 442 |
| WATT@2014-03-28 | WATT | 0.038% | 5.3% | 669 |
| SKX@2004-01-02 | SKX | -0.036% | -5.0% | 2517 |
| LE@2014-04-07 | LE | 0.033% | 4.6% | 1701 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00213 | 134.8% | -0.2870% | -4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00138 | 193.5% | -0.2675% | -3.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00123 | 199.7% | -0.2460% | -3.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00245 | 95.2% | -0.2337% | -3.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2244% | -3.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00150 | 146.0% | -0.2186% | -3.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00122 | 170.8% | -0.2091% | -2.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00211 | -92.8% | -0.1959% | -2.7% | yes |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00275 | 68.6% | -0.1888% | -2.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00150 | 124.5% | 0.1862% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.34 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **15,626**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
