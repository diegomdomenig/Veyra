# r2_fs42_bb_price_anchor__vs

The main score sized by inverse volatility.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 87% / 12% / 29% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.80 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 7.2% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / -0.58% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.36 | 0.40 |
| residual Sharpe after momentum and reversal | 0.31 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.40 |
| rank IC x 100 | -0.05 | -0.08 |
| IC t-stat | -0.80 | -1.23 |
| P&L t-stat, gross, unsmoothed | 1.09 | 1.30 |
| Sharpe, gross, best-net half-life | 0.32 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.11 |
| best-net half-life | 2 | 5 |
| style R² | 0.40 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.36 | **0.31** | -0.36 | 0.34 | 0.38 |
| unsmoothed (h0) | 0.36 | 0.31 | -0.36 | 0.34 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.24 | -0.06 | -0.11 | 0.07 | 0.14 | -0.49 | -0.28 | -0.16 | -0.20 | 0.22 | 0.26 | 0.23 | 0.22 | -0.11 | 0.40 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.36 | -0.75% | 1.71% | 13.6% |
| 2 | -0.06 | 0.32 | -0.17% | 0.90% | 7.2% |
| 5 | -0.07 | 0.24 | -0.22% | 0.69% | 5.5% |
| 10 | -0.14 | 0.14 | -0.42% | 0.58% | 4.6% |
| 20 | -0.23 | 0.03 | -0.66% | 0.49% | 3.9% |
| 40 | -0.30 | -0.05 | -0.83% | 0.43% | 3.4% |
| 60 | -0.34 | -0.11 | -0.96% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.03 | -0.06 | -0.08 | -0.11 | -0.11 | -0.11 | -0.11 | -0.13 | -0.11 | -0.11 | -0.11 | -0.11 | -0.09 | -0.11 | -0.09 | -0.09 | -0.08 | -0.10 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 1.70 | 0.88 | 1.70 | 0.88 | 1.84 | 1.34 |
| 2013 | -0.14 | -0.41 | -1.33 | -0.41 | -1.33 | -0.64 | -1.21 |
| 2014 | 0.11 | -0.24 | -1.14 | -0.24 | -1.14 | -0.52 | -1.08 |
| 2015 | -0.35 | -0.74 | -1.37 | -0.74 | -1.37 | -0.94 | -1.33 |
| 2016 | -0.05 | -0.03 | -0.83 | -0.03 | -0.83 | -0.21 | -0.69 |
| 2017 | -0.04 | 0.13 | -0.63 | 0.13 | -0.63 | 0.16 | -0.32 |
| 2018 | -0.30 | -1.30 | -1.90 | -1.30 | -1.90 | -1.29 | -1.66 |
| 2019 | 0.15 | 1.58 | 0.85 | 1.58 | 0.85 | 1.84 | 1.41 |
| 2020 | 0.12 | 1.34 | 1.01 | 1.34 | 1.01 | 1.29 | 1.07 |
| 2021 | -0.03 | 0.47 | -0.10 | 0.47 | -0.10 | 0.54 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.36

- Top 1% of name-days: 87% of the gross P&L (12% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.20% against 1.21%).
- Against the market: long side 1.66% a year (Sharpe 0.62), short side -0.47% (Sharpe -0.15; positive = its names lagged the market); long share 139%. Raw: long 9.55%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.25% | -0.20 | 0.20 |
| mid | 30% | 0.36% | 0.22 | 0.31 |
| high | 91% | 1.10% | 0.42 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLEX@2004-01-02 | FLEX | 0.206% | 17.0% | 1940 |
| QCOM@2004-01-02 | QCOM | 0.153% | 12.6% | 1493 |
| EBAY@2004-01-02 | EBAY | 0.130% | 10.8% | 1365 |
| VRTS@2009-01-02 | VRTS | -0.127% | -10.5% | 1526 |
| CDN@2004-01-02 | CDNS | -0.111% | -9.2% | 1630 |
| CERN@2004-01-02 | CERN | 0.107% | 8.9% | 1120 |
| ADS@2004-01-02 | ADS | -0.101% | -8.3% | 1585 |
| HTI@2004-11-01 | HALO | -0.096% | -8.0% | 401 |
| HII@2011-03-31 | HII | 0.095% | 7.9% | 1691 |
| CFR@2004-01-02 | CFR | 0.091% | 7.5% | 1405 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01320 | 51.9% | 0.6845% | 5.7% |  |
| 2015-02-11 | PIR@2004-01-02 | PIR | 0.02224 | -24.3% | -0.5413% | -4.5% |  |
| 2020-03-24 | YUM@2004-01-02 | YUM | 0.02210 | 23.2% | 0.5138% | 4.3% |  |
| 2020-10-12 | DDS@2004-01-02 | DDS | 0.01664 | 27.0% | 0.4497% | 3.7% |  |
| 2020-03-19 | MTG@2004-01-02 | MTG | 0.01698 | 25.2% | 0.4282% | 3.5% |  |
| 2020-03-18 | NTGR@2004-01-02 | NTGR | 0.03300 | -12.8% | -0.4226% | -3.5% |  |
| 2019-04-16 | QCOM@2004-01-02 | QCOM | 0.01669 | 23.2% | 0.3873% | 3.2% |  |
| 2021-02-09 | SYMC@2004-01-02 | NLOK | -0.05298 | 7.2% | -0.3801% | -3.1% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.00807 | 46.9% | -0.3785% | -3.1% |  |
| 2017-03-01 | PANW@2012-07-20 | PANW | 0.01567 | -24.2% | -0.3784% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.07 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **20,820**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
