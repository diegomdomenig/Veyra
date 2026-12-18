# r2_pr20_semibeta_spread__mm_xall

Minus βM⁻ net of βN, βP and βM⁺ (cross-sectional OLS): the hedge's own part.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 168% / 13% / -4% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.18% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.19 |
| residual Sharpe after momentum and reversal | 0.74 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.22 |
| rank IC x 100 | -0.01 | -0.02 |
| IC t-stat | -0.16 | -0.20 |
| P&L t-stat, gross, unsmoothed | 1.04 | 0.62 |
| Sharpe, gross, best-net half-life | 0.24 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.15 |
| best-net half-life | 2 | 40 |
| style R² | 0.59 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.74** | -0.36 | 0.08 | 0.55 |
| unsmoothed (h0) | 0.33 | 0.74 | -0.36 | 0.08 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.15 | -0.27 | 0.02 | 0.01 | -0.06 | -0.70 | -0.03 | -0.13 | -0.15 | 0.27 | 0.29 | 0.27 | 0.27 | -0.21 | 0.59 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.33 | -0.29% | 0.77% | 6.1% |
| 2 | -0.09 | 0.24 | -0.19% | 0.48% | 3.8% |
| 5 | -0.10 | 0.19 | -0.22% | 0.40% | 3.1% |
| 10 | -0.11 | 0.16 | -0.24% | 0.35% | 2.8% |
| 20 | -0.11 | 0.15 | -0.25% | 0.32% | 2.6% |
| 40 | -0.15 | 0.11 | -0.32% | 0.31% | 2.4% |
| 60 | -0.20 | 0.05 | -0.44% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.02 | -0.02 | -0.03 | -0.03 | -0.02 | -0.02 | -0.02 | -0.03 | -0.03 | -0.02 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.02 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.57 | 0.08 | 0.57 | 0.08 | 0.51 | 0.15 |
| 2013 | 0.08 | -0.38 | -1.08 | -0.38 | -1.08 | -0.34 | -0.83 |
| 2014 | 0.03 | 0.05 | -0.56 | 0.05 | -0.56 | 0.05 | -0.37 |
| 2015 | -0.36 | -0.05 | -0.55 | -0.05 | -0.55 | -0.05 | -0.40 |
| 2016 | 0.17 | 1.43 | 0.87 | 1.43 | 0.87 | 1.43 | 1.04 |
| 2017 | -0.15 | -0.47 | -1.06 | -0.47 | -1.06 | -0.26 | -0.67 |
| 2018 | -0.10 | 0.63 | -0.06 | 0.63 | -0.06 | 0.57 | 0.10 |
| 2019 | 0.21 | 0.85 | 0.36 | 0.85 | 0.36 | 0.83 | 0.47 |
| 2020 | -0.10 | 1.06 | 0.81 | 1.06 | 0.81 | 0.57 | 0.39 |
| 2021 | -0.17 | -1.00 | -1.51 | -1.00 | -1.51 | -0.98 | -1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: 168% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.76% against 0.73%).
- Against the market: long side 0.43% a year (Sharpe 0.31), short side 0.28% (Sharpe 0.18; positive = its names lagged the market); long share 61%. Raw: long 8.30%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.57% | 0.58 | 0.35 |
| mid | 38% | 0.28% | 0.28 | 0.34 |
| high | -16% | -0.12% | -0.12 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.064% | -8.7% | 2285 |
| NUS@2004-01-02 | NUS | 0.046% | 6.3% | 2517 |
| RH@2012-11-02 | RH | -0.043% | -5.9% | 2055 |
| TSLA@2010-06-29 | TSLA | -0.040% | -5.4% | 2517 |
| MAXR@2017-10-10 | MAXR | -0.039% | -5.3% | 756 |
| TPX@2004-01-02 | TPX | 0.038% | 5.2% | 2517 |
| SABR@2014-04-17 | SABR | 0.037% | 5.1% | 1701 |
| FLR@2004-01-02 | FLR | 0.036% | 5.0% | 2517 |
| BE@2018-07-25 | BE | 0.036% | 4.9% | 547 |
| RRC@2004-01-02 | RRC | -0.036% | -4.9% | 2330 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00116 | 295.4% | 0.3424% | 4.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00071 | 281.1% | -0.2006% | -2.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00097 | 168.1% | -0.1623% | -2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00098 | 145.0% | -0.1419% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1401% | -1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00104 | 134.8% | -0.1401% | -1.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00117 | 109.7% | -0.1282% | -1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00088 | 146.0% | 0.1280% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00064 | 193.5% | -0.1239% | -1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00102 | 121.7% | -0.1237% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.02 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **5,028**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
